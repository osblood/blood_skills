export PATH := $(HOME)/.local/blood:$(PATH)
OSCHEMA := ../blood_oschema
BLOOD_LIB := ../blood_lib
WALK    := target/notes

.DEFAULT_GOAL := help
.PHONY: help test test-skills test-lessons test-notes test-template test-window test-ui test-e2e install uninstall blood push

help: ## Show this list
	@awk '/^[a-z-]+:.*## / {n = $$1; sub(/:.*/, "", n); d = $$0; sub(/.*## /, "", d); printf "  make %-14s %s\n", n, d}' $(MAKEFILE_LIST)

test: test-skills test-lessons test-notes test-template test-window test-ui test-e2e ## Is what the skills say still true?

test-skills: ## Their form, and whether what they name is there
	@scripts/skills.py check

test-lessons: ## The examples of blood_use
	@mkdir -p target/lessons
	@cp skills/blood_use/examples/lessons.blood target/lessons/
	@printf 'Package { name: "lessons" }\n' > target/lessons/package.blood
	@printf 'Workspace {\n    toolchain: "0.0.29"\n    members: ["."]\n}\n' > target/lessons/workspace.blood
	cd target/lessons && blood --all-errors check && blood test

test-notes: ## The steps of blood_oschema, with the real hero_router
	@mkdir -p $(WALK)/target
	@cp -r skills/blood_oschema/examples/notes/. $(WALK)/
	@$(BLOOD_LIB)/scripts/use.sh $(WALK)
	$(OSCHEMA)/target/bin/oschema gen $(WALK)/services/notes/oschemas notes $(WALK)/notes notes
	cd $(WALK) && blood pkg lock && blood --all-errors check && blood test notes && blood build notes.main -o target/notes
	cd $(WALK) && { target/notes & p=$$!; sleep 1; target/notes try; r=$$?; kill $$p; wait $$p && exit $$r; }

test-template: ## A service from the template of blood_service: checks, unit tests, build
	@rm -rf target/demo
	@skills/blood_service/scripts/new_service.sh $(CURDIR)/target/demo test_blood_demo demo
	@$(MAKE) --no-print-directory -C target/demo check build BLOOD_LIB=$(abspath $(BLOOD_LIB)) OSCHEMA_REPO=$(abspath $(BLOOD_LIB)/../blood_oschema)

test-e2e: ## The containers of blood_e2e: made in an empty repo, run, taken away. Needs hero_reflex and Podman
	@rm -rf target/blood_e2edemo
	@mkdir -p target/blood_e2edemo
	@skills/blood_e2e/scripts/new_e2e.sh target/blood_e2edemo
	cd target/blood_e2edemo && lab test --hflow --scenario one_box .

test-window: ## A window from blood_ui_debug: made, built and used. Needs `make mcp` in blood_lib
	@rm -rf target/window/greeter target/window/lib target/window/workspace.blood target/window/package.lock target/window/Makefile target/window/hlab.toml
	@$(BLOOD_LIB)/scripts/new_window.sh target/window greeter
	@$(MAKE) --no-print-directory -C target/window BLOOD_LIB=$(abspath $(BLOOD_LIB))
	skills/blood_ui_debug/examples/greeter_test.py target/window/target/greeter
	target/window/target/greeter --start --debug test_greeter_skill && target/window/target/greeter --stop --debug test_greeter_skill

test-ui: ## The example of blood_ui_testing: harness, pictures and the live window. Needs `make mcp` in blood_lib
	@mkdir -p target/counter
	@cp -r skills/blood_ui_testing/examples/counter/. target/counter/
	@$(BLOOD_LIB)/scripts/use.sh target/counter
	cd target/counter && blood pkg lock && blood --all-errors check
	cd target/counter && { blood test --guard app & t=$$!; $(abspath $(BLOOD_LIB))/scripts/hlab.sh window counter.main target/counter; b=$$?; wait $$t && exit $$b; }
	skills/blood_ui_testing/examples/counter_test.py target/counter/target/counter target/counter/click.json target/counter/target/snaps

install: test-skills ## Install the skills for Claude Code on this machine
	@scripts/skills.py install

uninstall: ## Take them away again
	@scripts/skills.py uninstall

blood: ## Copy the skill of the language again, from the Blood that is installed
	@scripts/update_blood.sh

push: ## Commit all and push: make push M='why'
	@[ -n "$(M)" ] || { echo "say why: make push M='...'"; exit 1; }
	lab repo push -m "$(M)"
