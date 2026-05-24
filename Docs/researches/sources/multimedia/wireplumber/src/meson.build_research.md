# Research: sources/multimedia/wireplumber/src/meson.build

Source group: `group-026370-eaf757dfb3e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/wireplumber/src/main.c`

**Purpose**
- Entry point for the WirePlumber daemon binary.
- Parses CLI options, loads runtime config/profile, creates `WpCore`, activates it asynchronously, runs GLib main loop, and exits with sysexits-style codes.

**Important symbols / configuration**
- `enum WpExitCode`: maps daemon outcomes to stable process exit codes (`OK`, `USAGE`, `UNAVAILABLE`, `SOFTWARE`, `CONFIG`).
- CLI globals + `GOptionEntry entries[]`:
  - `--version` / `-v`
  - `--config-file` / `-c`
  - `--profile` / `-p`
- `WpDaemon` struct: lifecycle container for `WpCore`, `GMainLoop`, and accumulated `exit_code`.
- `on_core_activated()`: async activation completion path; maps `WP_LIBRARY_ERROR_*` to exit classes.
- `warn_about_deprecated_config()`: scans known legacy Lua config dirs (`main.lua.d`, `policy.lua.d`, `bluetooth.lua.d`) and emits migration warning for 0.5.
- Defaults:
  - `config_file = "wireplumber.conf"` if unset
  - `profile = "main"` if unset
- Core properties:
  - `PW_KEY_APP_VERSION = WIREPLUMBER_VERSION`
  - `"wireplumber.daemon" = "true"`
  - `"wireplumber.profile" = profile`
  - `PW_KEY_APP_NAME` varies by profile
  - `PW_KEY_REMOTE_NAME` set to manager-first remote only if `pw_check_library_version(0,3,84)`.

**Dependencies**
- WirePlumber API (`wp/wp.h`): init, config, properties, core activation, base-dir iterators.
- GLib/GIO + GLib Unix signals (`glib-unix.h`): main loop, options, signal integration, memory helpers.
- PipeWire (`pipewire/pipewire.h`): keys/default remote/version gating.
- C locale (`setlocale`): enforces `LC_NUMERIC="C"` for predictable numeric parsing/formatting.

**Integration role**
- This is the daemon bootstrap boundary between installed config/scripts and runtime PipeWire session management.
- Meson’s daemon target compiles this as the `wireplumber` executable; runtime behavior depends on config installed under data/config dirs.

**Risks / edge cases**
- `SIGHUP` is treated as stop, not reload; operational expectation mismatch if admins expect reload semantics.
- Activation error mapping is coarse (unknown errors collapse to `WP_EXIT_SOFTWARE`), which may reduce diagnosability.
- Deprecated-config detection only checks specific historical dirs; nonstandard legacy locations may be missed.
- Uses global option state (`config_file`, `profile`), acceptable for single-process CLI but not reusable/library-style code.

**Study notes**
- Good example of GLib-style daemon lifecycle with auto-cleanup (`G_DEFINE_AUTO_CLEANUP_CLEAR_FUNC`).
- Exit semantics intentionally preserve first error (`daemon_exit` only overrides `OK`).
- Manager socket preference is compatibility-gated by PipeWire library version to avoid invalid property behavior on older stacks.

---

## FILE: `sources/multimedia/wireplumber/src/meson.build`

**Purpose**
- Defines source-level build/install behavior for WirePlumber `src`: optional tools, daemon subcomponents, scripts install, and daemon executable target.

**Important symbols / configuration**
- `scripts_doc_files_relative`: README files under script subtrees; treated as non-runtime docs.
- `build_tools` gate: includes `subdir('tools')`.
- `build_daemon` gate:
  - includes `subdir('config')` and `subdir('systemd')`
  - installs `scripts/` into `wireplumber_data_dir` while excluding doc files and preserving directory layout (`strip_directory: false`)
  - defines `wp_sources = ['main.c']`
  - builds executable `wireplumber` with install enabled.

**Dependencies**
- Target dependency list: `gobject_dep`, `gio_dep`, `wp_dep`, `pipewire_dep`.
- Build-time structure depends on sibling Meson subdirs (`tools`, `config`, `systemd`).

**Integration role**
- Connects daemon source and runtime script assets into installable package layout.
- Ensures policy/config scripts ship with daemon build, while avoiding installing README docs as runtime assets.

**Risks / edge cases**
- Runtime behavior relies on script install path correctness (`wireplumber_data_dir`); packaging overrides must stay aligned.
- Conditional gates (`build_daemon`, `build_tools`) can produce partial builds; downstream tooling must not assume daemon/tools always exist.
- Exclude list is manually curated; new documentation files may be accidentally installed unless maintained.

**Study notes**
- Minimal compile unit (`main.c`) here implies most behavior comes from linked WirePlumber library + installed scripts/config.
- Script installation strategy keeps subtree structure intact, which is important for script discovery conventions.

