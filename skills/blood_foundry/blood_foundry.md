# Blood Foundry

Repositories with their history in one SQLite file each. `~/hero/code/blood_foundry` has the library (`core/`) and two programs: `hfoundry`, the server and the command line (`server/`), and `hfoundry_ui`, the window only (`ui/`). The files are the same as those of the Rust `hero_foundry`; the server is another one, with its own name and data.

## Run

```bash
cd ~/hero/code/blood_foundry
make run        # build, install, start under hero_proc
make status
make            # all targets
```

## By hand

```bash
export PATH=$HOME/hero/bin:$PATH
hfoundry blood_foundry create notes
hfoundry blood_foundry put notes a.md "hello"
hfoundry blood_foundry cat notes a.md
hfoundry blood_foundry log notes
```

## From Blood

```blood
let peer = foundry_client.connect("blood_foundry")?
provide { foundry_server.repo.RepoApi.Remote(peer) } {
    let f = foundry_server.repo.RepoApi.repo_read_file(foundry_server.repo.ReadFileInput { repo_name: "notes", path: "a.md" })?
}
foundry_client.disconnect(peer)?
```

Without a server, on the file itself:

```blood
let r = foundry.Repo.open("/data/notes/db.foundry")?
defer foundry.Repo.close(move r)
let data = r.read(r.tip("")?, "a.md")?
```

## Know this

- **What it cannot do yet:** sync, sharing, remotes, signing, web sync, export and import. Those methods answer "not written yet". The list is in `docs/blood_foundry_manual/03_server.md`.
- **JSON goes through hero_router**, at `/local/blood_foundry/api/<domain>/rpc`; the server itself speaks binary RPC. `repo_write_file` needs `encoding`: "utf-8" or "base64".
- **Never let two servers write in one repository folder.** Give the Blood server its own.
- `repo_stage` answers before there is a commit. Need the commit now? Call `repo_flush`.

## Change it

`make check lint test test-integration` after each change, and `make test-compat` when the file format could be touched.
