# blood_skills

What an agent has to know to work with the language Blood in Hero.

| Skill | For |
|---|---|
| [blood_install](skills/blood_install/blood_install.md) | install Blood at our version |
| [blood_use](skills/blood_use/blood_use.md) | write, check, test and build; what goes wrong |
| [blood_oschema](skills/blood_oschema/blood_oschema.md) | make a service from an oschema, and call one |
| [blood_foundry](skills/blood_foundry/blood_foundry.md) | run and use the Foundry server in Blood |

The language itself is in the skill that comes with the compiler: `~/.local/blood/share/skill/SKILL.md`.

`make test` compiles and runs the examples, so a skill that is no longer true shows. It needs Blood, a hero_router that runs, and `blood_oschema` beside this repo with its generator built.

Each skill is a folder with `NAME.md` and `NAME.toml`, as in `hero_skills`. `lab skills sync` does not take them from here yet: read them from this repo.
