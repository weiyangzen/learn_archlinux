# Research: sources/input/libinput/completion/zsh/meson.build

Source group: `group-022650-514f026e99e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/libinput/completion/zsh/_libinput`

- **Purpose:** Zsh completion script for the `libinput` CLI. It defines top-level command completion and command-specific option/argument completion for `list-devices`, `debug-*`, `measure`, `analyze`, `record`, and `replay`.
- **Important symbols/configuration:**
  - `_libinput` is the main dispatcher (`#compdef libinput`) using `_arguments -C` and state handling.
  - `_libinput_commands` provides subcommand descriptions.
  - `__all_seats` dynamically completes seats via `loginctl list-seats`, with fallback to `seat0`.
  - Per-command handlers (`_libinput_debug-events`, `_libinput_record`, etc.) define flags and value completion (notably `/dev/input/*` and `*.yml`).
  - Feature dispatchers `_libinput_measure` and `_libinput_analyze` use `_call_function` to route to feature-specific completion functions.
- **Dependencies:**
  - Zsh completion system functions: `_arguments`, `_describe`, `_files`, `_message`, `_call_function`, `compadd`.
  - Runtime environment: `loginctl` (for seat enumeration), `/dev/input` device nodes.
  - Expected libinput CLI option schema must stay aligned with this script.
- **Integration role:** Installed as `_libinput` in Zsh site-functions so users get shell-native discoverability for libinput tooling and diagnostic workflows.
- **Risks / issues spotted:**
  - `debug-gui` and `debug-tablet` reference `:seat:_libinput_all_seats`, but the defined helper is `__all_seats`; this looks like a likely completion bug (seat completion may fail for those commands).
  - Option drift risk: large option surface (especially `debug-events`) can desync from upstream CLI changes.
  - `loginctl` dependency is optional at runtime; fallback exists, but seat suggestions may be incomplete on non-logind systems.
- **Study notes:**
  - Good example of stateful Zsh completion dispatch with dynamic subfeature routing.
  - Device-path completion is constrained to `/dev/input`, which is appropriate and reduces noisy suggestions.
  - Mutually exclusive option groups are modeled with `_arguments` grouping syntax (`+ '(group)'`), useful for learning robust Zsh completion design.

## `sources/input/libinput/completion/zsh/meson.build`

- **Purpose:** Meson install logic for the Zsh completion file.
- **Important symbols/configuration:**
  - `zshcompletiondir = get_option('zshcompletiondir')`.
  - Empty value fallback: `get_option('datadir') / 'zsh' / 'site-functions'`.
  - Installation gated by `zshcompletiondir != 'no'`.
  - Installs `_libinput` via `install_data(..., install_mode: 'rw-r--r--')`.
- **Dependencies:**
  - Meson options defined elsewhere (`zshcompletiondir`, `datadir`).
  - Packaging/install environment honoring Meson install dirs.
- **Integration role:** Connects the completion source file to distribution packaging and local installs, enabling system-wide Zsh completion availability.
- **Risks / issues spotted:**
  - If `zshcompletiondir` is misconfigured by packagers, completion may silently install to a non-standard path or be disabled (`no`).
  - No validation in this snippet that destination is in Zsh `fpath`; relies on distro/user config.
- **Study notes:**
  - Straightforward pattern for optional shell-completion installation in Meson-based projects.
  - `install_mode` is explicit and conservative, suitable for shared completion scripts.

