# BloodHeroUI (PoraUI) in Blood

**BloodHeroUI** is the standard native GPU UI component library for Blood desktop applications. Upstream it is published as **PoraUI** — `https://porabuild.com/bloodheroui/llms.txt` redirects (`308`) to `https://porabuild.com/poraui/llms.txt`, and the earlier `hero.*` namespace is now **`poraui.*`** (`v0.2.0` at `https://github.com/Porabuild/PoraUI.git`).

Before building a new UI, fetch `https://porabuild.com/bloodheroui/llms.txt` (following redirects) to confirm the current release tag and signatures, then verify locally with `blood map --sig --docs 'poraui.*'`.

| You want to | Read |
|---|---|
| every component signature (82 widgets, charts, pickers, overlays) | [Component Reference](./references/components.md) |
| test a live Blood window with screenshots, clicks, and layout checks | /skill:blood_ui_debug |
| write idiomatic Blood and handle compiler errors | /skill:blood and /skill:blood_use |
| install Blood and Linux/macOS host UI libraries | /skill:blood_install |

## 1. Project manifest (`package.blood`)

Blood has no `import` statement: use qualified names in the `poraui` namespace. Set `entry` to `<namespace>.main`.

```blood
Package {
    name: "my_app"
    entry: "my_app.main"
    deps: [
        Dep { name: "ui", source: .Blood, allow_ffi: true, allow_callbacks: ["blood_ui_live_relayout_cb"] }
        Dep { name: "ui.app", source: .Blood, allow_ffi: true }
        Dep { name: "poraui.core", source: .Git { url: "https://github.com/Porabuild/PoraUI.git", tag: "v0.2.0", path: "bindings/blood/packages/core" } }
        Dep { name: "poraui.theme", source: .Git { url: "https://github.com/Porabuild/PoraUI.git", tag: "v0.2.0", path: "bindings/blood/packages/theme" } }
        Dep { name: "poraui", source: .Git { url: "https://github.com/Porabuild/PoraUI.git", tag: "v0.2.0", path: "bindings/blood/packages/components" } }
    ]
}
```

### Optional tiers

Add only what the app actually uses (full standalone manifests live at `https://porabuild.com/poraui/agent-files/installation.md`):

- **Hostless tests (`poraui.scene`)** — no OS capabilities needed (`caps: []`):
  ```blood
  Dep { name: "poraui.scene", source: .Git { url: "https://github.com/Porabuild/PoraUI.git", tag: "v0.2.0", path: "bindings/blood/packages/scene" } }
  ```
- **Headless PNG / video capture (`poraui.capture`)** — add `poraui.scene` plus:
  ```blood
  Dep { name: "poraui.capture", source: .Git { url: "https://github.com/Porabuild/PoraUI.git", tag: "v0.2.0", path: "bindings/blood/packages/headless" }, allow_ffi: true, caps: [.Env, .Fs, .Process, .Stdio] }
  ```
- **Terminal panes (`poraui.terminal`)** — requires `ui.terminal` and PTY/network grants; review `installation.md` before enabling.

## 2. Minimal application (`main.blood`)

Desktop `main` provides `ui.WindowHost`. Read model state in `draw`, emit messages to `on`, and mutate state only in `on`.

```blood
namespace my_app

@derive(Copy)
priv enum Msg { Act }

priv struct Model {
    theme: poraui.theme.Theme
    on: bool = false
}

priv fn draw(s: Model, mut v: ui.View<Msg>) {
    let t = s.theme
    poraui.page(mut v, "page", t) { mut v =>
        v.col("sample", ui.Box { w: .Fixed(360.0), gap: 12.0, align: .Center }) { mut v =>
            poraui.button(
                mut v,
                "save",
                if s.on { "Saved" } else { "Save" },
                t,
                poraui.Button { icon: .Some(.Check) },
                Msg.Act,
            )
        }
    }
}

priv fn on(mut s: Model, move msg: Msg, mut _cmds: ui.Cmds<Msg>) {
    match msg { .Act => s.on = !s.on }
}

/// Open this application.
pub fn main() -> u8 {
    provide { ui.WindowHost } {
        let model = Model { theme: poraui.theme.Theme.skin(.Dark, .Default) }
        ui.app.run("My App", 560.0, 480.0, move model, draw, on)
    }
}
```

## 3. Core rules & idioms

- **Stable keys:** pass a unique, stable `key: str` to every component and container so focus, springs, and hit testing survive redraws.
- **Ephemeral style IDs:** a local `ui.Style` ID expires at the next frame — never cache it in `Model`.
- **Themes & colors:** resolve `poraui.theme.Theme.light()`, `poraui.theme.Theme.dark()`, or `Theme.skin(appearance, .Poracode)` outside `draw` and store it in `Model`. For runtime overrides edit `poraui.theme.ThemeDocument` and re-resolve. `poraui.core.Color` is `Default | Accent | Success | Warning | Danger`; `poraui.core.RgbaColor` is straight linear sRGB; use `poraui.ink` to cross the `ui` boundary.
- **Icons:** use `poraui.pora_icon` with a `poraui.theme.IconName` variant and a descriptive label (use `""` only for decorative icons inside an already-named control).
- **Collections & tables:** store `poraui.Collection` in `Model`, call `search` on edits, and apply each `poraui.ListEvent` in `on`. Original row indices are preserved across filtering and sorting.
- **Overlays & modals:** draw modal surfaces last in the root stack; save the initiating `ui.Id` in `poraui.OverlayState` and call `dismiss` to restore focus.
- **Charts:** store `poraui.ChartData` and `poraui.ChartState` in `Model`, apply `poraui.ChartEvent` in `on`, and call `update` on the data for smooth transitions. Keep series order stable (colors follow index). Place side-by-side charts inside `poraui.columns`, not `v.row`. Use `stretch: true`, `height: poraui.FILL`, `stack: .Sum` / `.Share`, `sweep: 270.0` for gauges, `line: true` / `dashed: true` on `ChartSeries`, and `zoom: true` for range dragging.
- **Offline API inspection:** once locked, inspect any struct or function locally:
  ```bash
  blood map --sig --docs 'poraui.*'
  blood show --docs poraui.Button
  ```

## 4. Build, run & verify main workflows

Always lock, check, lint, test, and verify the actual workflows before calling a UI done:

```bash
blood pkg lock
blood load .
blood check
blood lint
blood test --guard
blood run
```

On Linux, `make setup` (from `/skill:blood_lib`) installs host UI libraries and `wgpu-native` prerequisites without root.

All ways to test, with a program that has them: /skill:blood_ui_testing.

### Verify without a display (`poraui.scene.Harness`)

Write fast deterministic tests for every main workflow (clicking buttons, filling forms, toggling state, verifying accessible text) without opening a window:

```blood
let h = poraui.scene.Harness.open<Model, Msg>(model, 960.0, 640.0, false)
h.redraw()
if !h.speak("save").contains("Save") { return 1 }
if !h.click("save") || !h.model.on { return 2 }
```

### Visual & interactive verification

1. **Headless snapshots (`poraui.capture`):** build the binary and snap key states in both themes:
   ```bash
   blood build my_app.main -o target/my_app
   ./target/my_app --scene main --theme dark --snap dark.png
   ```
2. **Live window debugging (`/skill:blood_ui_debug`):** wire `lib/ui_debug` + `--debug` so agents can inspect the accessibility tree, click/type through real workflows, check layout geometry at multiple window sizes, and capture screenshots without a physical screen.
