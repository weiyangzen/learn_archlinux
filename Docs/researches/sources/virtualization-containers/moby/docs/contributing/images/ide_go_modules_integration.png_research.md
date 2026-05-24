# Research: sources/virtualization-containers/moby/docs/contributing/images/ide_go_modules_integration.png

Source group: `group-032678-96a8d5a84e4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/docs/contributing/images/goland_debug_config.png`

- **Purpose:** Screenshot used in `docs/contributing/debug.md` to show creating a **Go Remote** configuration in GoLand for Delve-based daemon debugging.
- **Important symbols/configuration it represents (from surrounding doc):** `DOCKER_DEBUG=1`, `DELVE_PORT=127.0.0.1:2345:2345`, and GoLand remote-debug port alignment with `DELVE_PORT`.
- **Dependencies:** Referenced by markdown image link `images/goland_debug_config.png`; depends on docs rendering and the Delve workflow described in `debug.md`.
- **Integration role:** Bridges text instructions and IDE UI steps in the contributor debugging guide.
- **Risks:** UI drift (doc explicitly cites GoLand 2021.3), screenshot can become stale vs current IDE layout/labels; port/config mismatch can mislead users.
- **Study notes:** Keep this image synchronized with `debug.md` step numbering and remote-config naming; validate that the displayed port/value still matches recommended secure localhost binding.

## `sources/virtualization-containers/moby/docs/contributing/images/goland_run_debug_config.png`

- **Purpose:** Screenshot in `docs/contributing/debug.md` showing execution of the Go Remote configuration.
- **Important symbols/configuration it represents (from surrounding doc):** “Run Go Remote configuration” step and attach/continue behavior after Delve is listening.
- **Dependencies:** Markdown reference in `debug.md`; operationally tied to prior steps (`./hack/make.sh run` / test execution waiting for IDE attach).
- **Integration role:** Confirms the “attach then continue” phase in debugger workflow.
- **Risks:** Same GoLand-version staleness risk; if visual state differs from current IDE, users may miss the correct run target.
- **Study notes:** Verify this remains adjacent to the exact attach step and mentions matching `DELVE_PORT`.

## `sources/virtualization-containers/moby/docs/contributing/images/ide_custom_gopath.png`

- **Purpose:** Screenshot in `docs/contributing/set-up-ide.md` for configuring a **custom GOPATH** in GoLand.
- **Important symbols/configuration it represents (from surrounding doc):** custom GOPATH usage when maintaining multiple repository copies.
- **Dependencies:** Referenced by `set-up-ide.md` image link; conceptually depends on repository being under GOPATH-style path expected by the doc.
- **Integration role:** Supports optional IDE setup path after base GOPATH placement guidance.
- **Risks:** GOPATH-centric guidance may age as Go module workflows evolve; IDE settings panels may move/rename.
- **Study notes:** Re-check consistency with nearby instructions (“disable modules integration” + GOPATH settings) and ensure screenshot still reflects that exact settings path.

## `sources/virtualization-containers/moby/docs/contributing/images/ide_go_modules_integration.png`

- **Purpose:** Screenshot in `docs/contributing/set-up-ide.md` showing **disabling Go modules integration** in GoLand.
- **Important symbols/configuration it represents (from surrounding doc):** “Disable Go modules integration” setting.
- **Dependencies:** Markdown reference in `set-up-ide.md`; tied to GOPATH-based project layout assumptions.
- **Integration role:** Key visual aid for IDE behavior expected by the legacy contributor setup flow.
- **Risks:** Highest semantic drift risk: module behavior and IDE defaults may change, making this instruction outdated or confusing.
- **Study notes:** Periodically validate against current Moby build/dev expectations; if modules are now acceptable/preferred, this screenshot/instruction should be revised or removed.

