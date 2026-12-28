export PATH := $(HOME)/.local/blood:$(PATH)
OSCHEMA := ../blood_oschema
WALK    := target/notes

.DEFAULT_GOAL := help
.PHONY: help test test-skills test-lessons test-notes test-template test-window install uninstall blood push

help: ## Show this list
	@awk '/^[a-z-]+:.*## / {n = $$1; sub(/:.*/, "", n); d = $$0; sub(/.*## /, "", d); printf "  make %-14s %s\n", n, d}' $(MAKEFILE_LIST)

test: test-skills test-lessons test-notes test-template test-window ## Is what the skills say still true?

test-skills: ## Their form, and whether what they name is there
	@scripts/skills.py check

test-lessons: ## The examples of blood_use
	@mkdir -p target/lessons
	@cp skills/blood_use/examples/lessons.blood target/lessons/
	@printf 'Package { name: "lessons" }\n' > target/lessons/package.blood
	@printf 'Workspace {\n    toolchain: "0.0.25"\n    members: ["."]\n}\n' > target/lessons/workspace.blood
	cd target/lessons && blood --all-errors check && blood test

test-notes: ## The steps of blood_oschema, with the real hero_router
	@mkdir -p $(WALK)/vendor $(WALK)/target
	@cp -r skills/blood_oschema/examples/notes/. $(WALK)/
	@at=rpcbin; git -C $(OSCHEMA) cat-file -e HEAD:lib/rpcbin 2>/dev/null && at=lib/rpcbin; mkdir -p $(WALK)/vendor/rpcbin; git -C $(OSCHEMA) archive HEAD:$$at | tar -x -C $(WALK)/vendor/rpcbin
	$(OSCHEMA)/target/bin/oschema gen $(WALK)/services/notes/oschemas notes $(WALK)/notes notes
	cd $(WALK) && blood pkg lock && blood --all-errors check && blood test notes && blood build notes.main -o target/notes
	cd $(WALK) && { target/notes & p=$$!; sleep 1; target/notes try; r=$$?; kill $$p; wait $$p && exit $$r; }

test-template: ## A service from the template of blood_service: checks, unit tests, build
	@rm -rf target/demo
	@skills/blood_service/scripts/new_service.sh $(CURDIR)/target/demo test_blood_demo demo
	@$(MAKE) --no-print-directory -C target/demo check build

test-window: ## A window from blood_ui_debug: made, built and used. Needs blood_office with `make mcp` done
	@rm -rf target/window/greeter target/window/vendor target/window/workspace.blood target/window/package.lock
	@skills/blood_ui_debug/scripts/add_window.sh target/window greeter
	cd target/window && blood pkg lock && ./build_window.sh greeter.main target/greeter
	skills/blood_ui_debug/examples/greeter_test.py target/window/target/greeter
	target/window/target/greeter --start --debug test_greeter_skill && target/window/target/greeter --stop --debug test_greeter_skill

install: test-skills ## Install the skills for Claude Code on this machine
	@scripts/skills.py install

uninstall: ## Take them away again
	@scripts/skills.py uninstall

blood: ## Copy the skill of the language again, from the Blood that is installed
	@scripts/update_blood.sh

push: ## Commit all and push: make push M='why'
	@[ -n "$(M)" ] || { echo "say why: make push M='...'"; exit 1; }
	lab repo push -m "$(M)"
