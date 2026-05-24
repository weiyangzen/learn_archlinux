# Research: sources/base-system/dbus/subprojects/expat.wrap

Source group: `group-001434-3fd0fbf6ccb1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/dbus/subprojects/expat.wrap`

### Purpose
Meson wrap definition for vendoring **Expat 2.6.4** into the dbus build when system Expat is unavailable or when subproject fallback is enabled.

### Important Symbols / Configuration
- `[wrap-file]`
  - `directory = expat-2.6.4`: extracted subproject dir name.
  - `source_url`: upstream GitHub release tarball URL.
  - `source_filename = expat-2.6.4.tar.bz2`
  - `source_hash`: integrity pin for the source archive.
  - `patch_filename`, `patch_url`, `patch_hash`: WrapDB patch layer and integrity pin.
  - `source_fallback_url`: mirror/fallback source from Meson WrapDB release assets.
  - `wrapdb_version = 2.6.4-1`: WrapDB package revision.
- `[provide]`
  - `expat = expat_dep`: exports Meson dependency alias consumed by parent project.

### Dependencies
- External fetch endpoints: GitHub libexpat releases + Meson WrapDB.
- Consumed by Meson dependency resolution (`dependency('expat', fallback: ...)` pattern).

### Integration Role
Bridges dbus’s build to a known Expat version and exported dep object (`expat_dep`), making the subproject usable as a drop-in dependency provider.

### Risks
- **Potential archive mismatch**: `source_url` ends in `.tar.xz` while `source_filename` is `.tar.bz2`; hash validation may fail unless URL redirects or metadata is intentionally mixed.
- Network/source availability risk mitigated partially by `source_fallback_url`.
- Supply-chain sensitivity: correctness depends on pinned hashes and trusted endpoints.

### Study Notes
- Verify Meson wrap behavior for `source_url` vs `source_filename` mismatch in this specific wrap format/version.
- Confirm whether `source_hash` matches the file actually downloaded from primary URL.
- Check where `expat_dep` is defined in subproject `meson.build` to trace final compiler/link flags.

---

## `sources/base-system/dbus/subprojects/glib.wrap`

### Purpose
Meson wrap definition for vendoring **GLib 2.82.5** and exposing its major dependency/program interfaces to dbus builds.

### Important Symbols / Configuration
- `[wrap-file]`
  - `directory = glib-2.82.5`
  - `source_url`: GNOME upstream release tarball.
  - `source_fallback_url`: WrapDB-hosted fallback tarball.
  - `source_filename = glib-2.82.5.tar.xz`
  - `source_hash`: integrity pin.
  - `wrapdb_version = 2.82.5-1`
- `[provide]`
  - `dependency_names`: exports many pkg-config style deps (`glib-2.0`, `gio-2.0`, `gobject-2.0`, `gthread-2.0`, etc.).
  - `program_names`: exports tooling binaries (`gdbus-codegen`, `glib-compile-schemas`, etc.).

### Dependencies
- External fetch endpoints: GNOME downloads + WrapDB mirror.
- Parent build depends on both library deps and GLib utility programs during build-time code/schema generation.

### Integration Role
Acts as a comprehensive fallback provider so dbus can resolve both runtime libs and build-time GLib tools from one subproject when host tooling is missing/incompatible.

### Risks
- Version coupling risk: dbus build scripts may assume behavior from specific GLib tool versions.
- Cross-platform complexity: provided names include Unix/Windows variants; wrong selection can cause platform-specific build failures.
- Toolchain reproducibility depends on ensuring wrapped tools are preferred over host versions when needed.

### Study Notes
- Map which dbus build steps invoke each `program_names` tool (`gdbus-codegen` is typically critical).
- Verify dependency lookup precedence (system vs fallback) to understand reproducibility.
- Track whether this wrap is used in CI by default or only in fallback mode.

