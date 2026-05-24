# Research: sources/desktop/gnome-shell/subprojects/extensions-tool/man/gnome-extensions.rst

Source group: `group-010336-a97d7489e930`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-shell/subprojects/extensions-tool/man/gnome-extensions.rst`

- **Purpose**
  - Canonical man-page spec for the `gnome-extensions` CLI (user command section 1).
  - Defines command surface and expected behavior for extension lifecycle tasks (enable/disable/reset/info/list/create/pack/install/uninstall/upload).

- **Important symbols / configuration**
  - Global option (except `help`/`version`): `--quiet` / `-q`.
  - Core command contract includes:
    - State management: `enable`, `disable`, `reset`.
    - Introspection: `info`/`show`, `list` filters (`--enabled`, `--active`, `--updates`, etc.).
    - Authoring/distribution: `create`, `pack`, `install`, `upload`.
  - Packaging rules in `pack` are explicit: required `extension.js` + `metadata.json`, optional style/prefs files, extra inclusion via `--extra-source`, schema and translation handling.
  - Security-relevant guidance:
    - `install` warns about untrusted extension bundles.
    - `upload` prefers interactive credential entry over `--password` / `--password-file`.
  - Exit contract: success `0`, non-zero on failure.

- **Dependencies**
  - Depends conceptually on GNOME Shell extension runtime/state model (enabled vs active, user/system locations, prefs support).
  - References external service integration: `https://extensions.gnome.org` for `upload`.

- **Integration role**
  - Acts as user-facing behavioral contract; implementation should match this document.
  - Feeds generated man page build/install flow (via `rst2man` in sibling `meson.build`).

- **Risks / gaps**
  - Potential doc-code drift (especially nuanced state behavior: enabled vs active; reset semantics across sessions like GNOME Classic).
  - Credential flags remain available despite warning; misuse risk in CI/logged environments.
  - Minor editorial issue (`Similarily`) indicates possible doc maintenance debt.

- **Study notes**
  - Cross-check each documented command/option against actual parser/handler code for parity.
  - Verify how non-zero exit codes are differentiated (single generic failure vs structured codes).
  - Validate whether `install` immediate vs next-session load behavior is still accurate in current GNOME Shell versions.

---

### `sources/desktop/gnome-shell/subprojects/extensions-tool/man/meson.build`

- **Purpose**
  - Build-system rule to generate and install the `gnome-extensions(1)` man page from reStructuredText.

- **Important symbols / configuration**
  - `custom_target('gnome-extensions.1', ...)`
    - `input`: `gnome-extensions.rst`
    - `output`: `gnome-extensions.1`
    - `command`: `[rst2man, '--syntax-highlight=none', '@INPUT@']`
    - `capture: true` (stdout captured as output file)
    - `install: true`, `install_dir: mandir + '/man1'`

- **Dependencies**
  - Build-time dependency on `rst2man` (typically from Docutils).
  - Uses Meson variables `mandir` and `rst2man` from higher-level configuration.

- **Integration role**
  - Connects documentation source to packaging/install pipeline so end users get `man gnome-extensions`.

- **Risks / gaps**
  - Build fragility if `rst2man` is missing or version-incompatible.
  - If upstream Meson does not gate docs properly, minimal build environments may fail.
  - No explicit extra inputs for included assets (fine here since source is single `.rst`, but worth noting if refs are added later).

- **Study notes**
  - Inspect parent `meson.build` for how `rst2man` is discovered and whether docs are optional.
  - Confirm distro packaging expectations for `man1` path alignment with `mandir`.

