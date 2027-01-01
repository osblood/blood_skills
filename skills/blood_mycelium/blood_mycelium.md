# Mycelium in a Blood Program

**One library does it: `mycelium_node`, in the repo `blood_mycelium`.** A program that has it is a node: others reach it by its key, wherever both are. It needs no daemon, no root and no network interface. Do not write a second way to the network in your repo, and do not copy the library.

To talk to a node that runs as a service, see `hmycelium` in /skill:blood_apps.

## Which ways there are

The node has all of these at once, takes the best, and changes by itself when one is gone. Your program sees only keys.

| Way | Peer is written as |
|---|---|
| direct, over TCP or QUIC, also through other nodes | `tcp://1.2.3.4:9651`, `quic://1.2.3.4:9651` |
| over our supernodes, and over TCP where UDP is blocked | `edge://600:1:2::3` |

Two nodes that have any way to each other tell each other their `edge://` address by themselves. Only when the supernodes are the *only* way must one side be given the address of the other.

## Add it to a repo

1. `workspace.blood`, in `members`: `"lib/mycelium_node", "lib/edge_seal", "lib/fast_relay", "lib/supernode_net", "lib/node_program"`. `make libs` brings them from `../blood_mycelium`: they are mirrors, never in git.
2. `package.blood` of the program:
   ```
   Dep { name: "mycelium_node", source: .Path { path: "../lib/mycelium_node" }, caps: [.Net, .Clock], allow_ffi: true },
   Dep { name: "edge_seal", source: .Path { path: "../lib/edge_seal" }, allow_ffi: true },
   Dep { name: "node_program", source: .Path { path: "../lib/node_program" }, allow_ffi: true },
   ```
3. `repo.mk`, target `openssl`: fill both `lib/mycelium_node/openssl` and `lib/edge_seal/openssl`. Copy the target from `blood_mycelium` or `blood_router`.
4. `make libs openssl`, `blood pkg lock`, `make check`.

**`main` provides three things, and functions between it and the node name them in `needs`:** `mycelium_node.Wires, edge_seal.Crypto, node_program.Udp`.

Examples that work: `blood_mycelium/server/main.blood` (a service), `blood_router/server/mycelium_live.blood` (settings that are kept), `blood_videoconf/ui/far.blood` and `run_with_node` in `ui/main.blood` (a window, sound and pictures).

## Switch it on

```
provide { mycelium_node.Node.Live(state, mycelium_node.new_bells()) } {
    let _ = mycelium_node.Node.become(seed)          // the secret key, 32 bytes: keep it, it is who you are
    let trouble = mycelium_node.Node.switch(.Some(mycelium_node.Settings {
        peers: [p.clone() for p in mycelium_node.FIRST_PEERS], discovery: true,
        supernodes: mycelium_node.our_supernodes(),  // left out: none
        topics: ["my_app.call"],
    }))
    // beside your own work, as tasks: run_links(), and look_up_names() once a second
}
```

`topics` are open from the start. What comes on a topic that nobody has open is refused.

## Send

| You want | Call | |
|---|---|---|
| it arrives, or you know that it did not | `tell_far`, `send_tracked` | up to 16 MiB; sent again until it is there |
| an answer | `ask`, or `ask_later` with `take_answer` | |
| it is there *now*, or never | `dash_to` | the fast path: sent once, topic and payload at most `DASH_MOST` bytes |

Use the fast path for sound, pictures, positions of a mouse. Number the packets yourself: they can get lost or change places. Everything else is a message. What was sent on the fast path is read like a message, and has `id` 0.

## Look at it

`Node.edge()` says the own address there, which supernode, how far it is (`us`), whether over TCP, and `straight`: packets that did *not* go over a supernode. `Node.peers()` has all links.

To test only the supernodes: `peers: ["edge://..."]`, `discovery: false`, `quic: .None`. In hmeet that is `--supernode`.

## When it does not work

| You see | Do this |
|---|---|
| `edge().trouble`: no supernode has it yet | wait 5 seconds: TCP is tried when UDP does not answer. Then see whether the machine has internet at all |
| `edge().trouble`: the clock is wrong | set the clock |
| it connects for some and not for others | you look for addresses by hand: they begin with `6` **or** `7`. Use `edge_in` |
| `no service` or `service_wiring` from the compiler | one of the three above is missing in `provide` or `needs` |
| `dash_to` fails with `TooLarge` | split it, or send a message |

## Change the library

Only in `~/hero/code/blood_mycelium/lib`, never in the mirror. `over_edge_tests.blood` runs two nodes and a supernode in one program: start there. **Push `blood_mycelium` first, then the repos that use it.**
