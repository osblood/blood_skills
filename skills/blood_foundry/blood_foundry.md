# Blood Foundry

Repositories with their history in one SQLite file each. `~/hero/code/blood_foundry` has the library (`core/`) and one program: `hfoundry`, the server and the command line (`server/`). Its screens are happs in `services/blood_foundry/happs2/`, which Blood Navigator draws: `hnav --app blood_foundry/foundry`. The files are the same as those of the Rust `hero_foundry`; the server is another one, with its own name and data.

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

- **All methods of hero_foundry answer**, also sync, sharing, signing, web sync, export and import. What is missing: the HTTP addresses `/api/files` and `/api/repos`, `.hfignore`, and calls over 2 MB from another Hero. A real share between two Heroes was not tried. The list is in `docs/blood_foundry_manual/03_server.md`.
- **The program is `hfoundry`, the service `blood_foundry`.** hero_proc knows it as `hfoundry`; the socket, the data folder and the first word of a command keep the name of the service.
- **JSON goes through hero_router**, at `/local/blood_foundry/api/<domain>/rpc`; the server itself speaks binary RPC. `repo_write_file` needs `encoding`: "utf-8" or "base64".
- **Never let two servers write in one repository folder.** Give the Blood server its own.
- `repo_stage` answers before there is a commit. Need the commit now? Call `repo_flush`.

## Change it

**Build with `make`, not with `blood` alone:** what is packed in the program (`server/gen/carried*`) and the commit (`server/stamp.blood`) are made at each build, and are not in Git.

`make check test test-integration` after each change, and `make test-compat` when the file format could be touched.
