# Research: sources/desktop/gtk/build-aux/meson/gen-visibility-macros.py

Source group: `group-010370-537c039bb3b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/build-aux/meson/dist-data.py`

**Purpose**
- Meson dist-time helper that prepares release artifacts by:
  - Compiling GTK theme SCSS files into CSS.
  - Copying built API reference trees into the dist directory if present.

**Important symbols/config**
- `stylesheets`: fixed list of CSS output targets under `gtk/theme/Default/...`.
- `references`: fixed list of built docs trees under `docs/reference/...`.
- Env vars:
  - `MESON_SOURCE_ROOT` (SCSS source base)
  - `MESON_BUILD_ROOT` (built docs base)
  - `MESON_DIST_ROOT` (distribution output base)
- `sassc` invocation: `sassc -a -M -t compact <src.scss> <dst.css>`.

**Dependencies**
- Python stdlib: `os`, `shutil`, `subprocess`, `pathlib.PurePath`.
- External tool: `sassc` must be available on PATH.
- Relies on Meson setting the three env vars.

**Integration role**
- Likely hooked by Meson `dist` workflow to ensure tarball includes prebuilt CSS and generated documentation, avoiding requiring doc/theme toolchains for downstream consumers.

**Risks**
- Uses `subprocess.call(...)` without exit-code checks; SCSS compile failures may be silently ignored.
- No explicit directory creation for destination CSS parent paths; assumes dist layout exists.
- If env vars are missing/invalid, path construction can fail or produce wrong paths.
- `copytree` will fail if destination already exists (behavior depends on dist layout expectations).

**Study notes**
- Verify how Meson wires this script (`meson.build` custom dist script).
- Confirm whether failure-tolerant behavior is intentional for optional artifacts.
- Check whether `sassc` is pinned/portable across build environments.

---

### `sources/desktop/gtk/build-aux/meson/gen-profile-conf.py`

**Purpose**
- Generates a small C/C++ header fragment on stdout defining build profile and VCS tag metadata.

**Important symbols/config**
- CLI args:
  - `repodir = sys.argv[1]`
  - `profile = sys.argv[2]`
- Emitted macros:
  - `#define PROFILE "<profile>"`
  - `#define VCS_TAG "<short_sha>"`
- `CI_COMMIT_SHORT_SHA` env var overrides git probing.
- Fallback git command: `git -C <repodir> rev-parse --short HEAD`.
- Special fallback: on `FileNotFoundError`, `short_sha=''`, except non-`default` profile gets `"devel"`.

**Dependencies**
- Python stdlib: `os`, `subprocess`, `sys`.
- External dependency: `git` binary (unless CI var provided).

**Integration role**
- Injects build provenance/profile into compiled binaries or diagnostics without hardcoding per-build values.

**Risks**
- No argument count validation; wrong invocation raises `IndexError`.
- Only catches `FileNotFoundError`; git execution failures (non-repo, bad path, nonzero exit) are not explicitly handled.
- Reads stdout directly from `Popen`; no return-code check.
- Behavior differs by profile when git is absent, which may affect reproducibility.

**Study notes**
- Find include site for generated header to understand user-visible surfaces (`--version`, about dialog, logs).
- Confirm whether empty `VCS_TAG` is acceptable in release/default builds.

---

### `sources/desktop/gtk/build-aux/meson/gen-visibility-macros.py`

**Purpose**
- Code generator for C headers related to GTK/GDK versioning and symbol visibility/deprecation availability annotations.

**Important symbols/config**
- CLI:
  - Positional `gtk_version` (parsed as `major.minor.micro`).
  - Subcommands:
    - `versions-macros <in_path> <out_path>`
    - `visibility-macros <namespace> <out_path>`
- `gen_versions_macros(...)`:
  - Replaces `@GDK_VERSIONS@` token in template input.
  - Emits `GDK_MAJOR_VERSION`, `GDK_MINOR_VERSION`, `GDK_MICRO_VERSION`.
  - Emits `GDK_VERSION_<major>_<minor>` for even minor versions up to `current_minor + 1` step-2 loop (`range(..., +2, 2)`).
- `gen_visibility_macros(...)`:
  - Emits platform export/import macros (`__declspec` vs GCC visibility attribute).
  - Emits namespace-scoped macros for deprecated/available/unavailable APIs.
  - Generates per-minor gates using `GDK_VERSION_MIN_REQUIRED` and `GDK_VERSION_MAX_ALLOWED`.

**Dependencies**
- Python stdlib: `argparse`, `textwrap`, `pathlib.Path`.
- Generated code assumes GLib/GDK annotation macros exist (`G_DEPRECATED`, `G_UNAVAILABLE`, `GDK_UNAVAILABLE_MACRO`, etc.).

**Integration role**
- Centralizes policy for ABI visibility and API lifecycle annotations, reducing manual macro drift across releases.
- Ensures generated headers track current project version automatically during build.

**Risks**
- No validation of `gtk_version` format length; malformed input can raise exceptions.
- Hardcoded `GDK_` macro names inside generator may reduce reuse if namespace/version policy shifts.
- Even-minor stepping encodes GTK release cadence assumptions; policy changes would require script updates.
- If template token `@GDK_VERSIONS@` is missing, version defines may not be emitted (silent pass-through).

**Study notes**
- Map outputs to concrete generated headers in `meson.build` to see which libraries consume them.
- Check whether CI includes golden-file or compile checks catching macro-generation regressions.
- Verify consistency between doc comments (“version of GTK”) and `GDK_` macro namespace to avoid confusion.

