# Test a Blood Service in Containers

A box is a whole Hero: hero_proc, the router and your service, on an empty disk. Flows make it, use it and take it away, so everything runs with `lab test --hflow`. It finds what a test on your own Hero cannot: on a Hero that has run before, folders, keys and rows are already there. (blood_router had a door that failed to open in half of all starts on a new Hero, and never on ours.)

How flow tests work in general (numbers, helpers, `inputs.toml`, `expect`): /skill:hflow_tester.

## Start

```bash
~/hero/code/blood_skills/skills/blood_e2e/scripts/new_e2e.sh ~/hero/code/blood_NAME     # makes integration_tests/e2e
cd ~/hero/code/blood_NAME && lab test --hflow --scenario one_box                         # about 15 seconds
```

| File | What it is |
|---|---|
| [e2e_image](./examples/e2e/e2e_image.hflow) | makes the base image when it is not there |
| [e2e_box](./examples/e2e/e2e_box.hflow) | starts a box, with your programs and with limits |
| [e2e_sh](./examples/e2e/e2e_sh.hflow) | runs a script in a box; the flow fails when the script does |
| [e2e_down](./examples/e2e/e2e_down.hflow) | takes away the boxes you name, and their network |
| [one_box/](./examples/e2e/one_box) | a scenario with them: `1_image`, `2_box`, `3_answers`, `90_teardown` |

Put your service in: add `NAME=/whole/path/target/NAME` to `programs` in `2_box`, start it in the script there as hero_router is, and ask it something in `3_`.

A flow is stored by its name, not its file. So every name starts with your repo; the script does that.

## Rules

- **One base image for all:** `localhost/test_communicator_box:1`, Ubuntu 24.04 with curl, jq, ip and a user `hero`. Do not change or remove it: others use it. Need more in it? Make your own tag.
- **No Hero program is in the image.** A box gets those of this machine as read-only mounts, so you test what you built. The box flow puts them in `/opt/hero/bin`.
- **After a build, make new boxes.** A build writes a new file, and a box that runs keeps the old one. In doubt compare `sha256sum` inside and outside.
- **Give a box limits** (`cpus`, `memory_bytes`): others work on this machine.
- **Names start with `test_` and your repo**, and `90_teardown` names what it removes. Never remove by pattern.
- **`2_` first clears what an interrupted run left.** hero_reflex can be started again by somebody in the middle of your run; then teardown did not run. Just run again.

## Two ways to run boxes

| | Own Podman (use this) | Docker of root |
|---|---|---|
| Location in a flow | `hero_system_sal` | `root/hero_system_sal` |
| Needs | nothing from root. Once: `blood_communicator/hflow_tests/engine_setup.hflow` | root's router must know yours as an administrator |
| Mounts | any file of yours | only folders of root |
| Network | make it with `internal=true`: no way out, so the box never meets a real Hero | the real mycelium: your router reaches the box, and typed steps work with `node <box>` |
| Example | blood_router `integration_tests/e2e`, blood_communicator `hflow_tests/groups_boxes` | blood_communicator `integration_test/e2e` |

In a box without a network your own router cannot call the services. Ask them with curl inside the box, over `~/hero/var/sockets/local/hero_router/rpc.sock`.

## Measure performance

Copy from blood_router `integration_tests/e2e/performance`: [load.c](../../../blood_router/integration_tests/e2e/performance/load.c) sends requests over many connections and reads every answer, `measure.sh` adds the CPU time and memory of the program, `report.py` writes `docs/performance.md`.

- **Two boxes that differ in one thing.** Same services behind it, same limits, same processors.
- **Give each its own processors** with `taskset`: the program, the load, and what stands behind it. Otherwise the load takes the time of what it measures.
- **In turns, A B B A, at least twice.** Give the median with the lowest and highest. This machine is never quiet.
- **Trust CPU time per request more than requests per second** when the machine is busy.
- **Count wrong answers.** A server that refuses everything is very fast.
- **Is it too good?** Look for a debug build, and for work that one of them does not do. Write what you find beside the numbers.

## When a flow is refused

| Message | Do |
|---|---|
| `unknown type 'object'` | a list of texts `name=file` as input; there are no objects |
| `record keys must be string literals` | in `map(...)` write `{'source': x}`, not `{source: x}` |
| `value may be too short for this index` | `substring` with `indexOf`, not `split(...)[1]` |
| `unknown function 'uint'` | write the number itself with a `u`: `4294967296u` |
| `operation … is not finished: still running` | the script in the box hangs: most often it waits for a service that did not start. Look at its log in the box |
| `no answer on …/hero_reflex/rpc_bin.sock` | hero_reflex was started again. Run it again |

To look inside, run the box by hand: `podman run -d --rm --name test_NAME_debug ...`, `podman exec -it test_NAME_debug bash`, `podman stop test_NAME_debug`.
