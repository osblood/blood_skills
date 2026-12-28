export PATH := $(HOME)/.local/blood:$(PATH)
OSCHEMA := ../blood_oschema
WALK    := target/notes

.DEFAULT_GOAL := help
.PHONY: help test test-lessons test-notes push

help: ## Show this list
	@awk '/^[a-z-]+:.*## / {n = $$1; sub(/:.*/, "", n); d = $$0; sub(/.*## /, "", d); printf "  make %-14s %s\n", n, d}' $(MAKEFILE_LIST)

test: test-lessons test-notes ## Is what the skills say still true?

test-lessons: ## The examples of blood_use
	@mkdir -p target/lessons
	@cp skills/blood_use/examples/lessons.blood target/lessons/
	@printf 'Package { name: "lessons" }\n' > target/lessons/package.blood
	@printf 'Workspace {\n    toolchain: "0.0.25"\n    members: ["."]\n}\n' > target/lessons/workspace.blood
	cd target/lessons && blood --all-errors check && blood test

test-notes: ## The steps of blood_oschema, with the real hero_router
	@mkdir -p $(WALK)/vendor $(WALK)/target
	@cp -r skills/blood_oschema/examples/notes/. $(WALK)/
	@git -C $(OSCHEMA) archive HEAD rpcbin | tar -x -C $(WALK)/vendor
	$(OSCHEMA)/target/bin/oschema gen $(WALK)/services/notes/oschemas notes $(WALK)/notes notes
	cd $(WALK) && blood pkg lock && blood --all-errors check && blood test notes && blood build notes.main -o target/notes
	cd $(WALK) && { target/notes & p=$$!; sleep 1; target/notes try; r=$$?; kill $$p; wait $$p && exit $$r; }

push: ## Commit all and push: make push M='why'
	@[ -n "$(M)" ] || { echo "say why: make push M='...'"; exit 1; }
	lab repo push -m "$(M)"
