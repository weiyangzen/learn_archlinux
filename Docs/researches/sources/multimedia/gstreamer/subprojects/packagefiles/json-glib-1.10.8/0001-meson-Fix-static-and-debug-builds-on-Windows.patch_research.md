# Research: sources/multimedia/gstreamer/subprojects/packagefiles/json-glib-1.10.8/0001-meson-Fix-static-and-debug-builds-on-Windows.patch

Source group: `group-025321-89b5f6a1d54c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/packagefiles/json-glib-1.10.8/0001-meson-Fix-static-and-debug-builds-on-Windows.patch`

- **Purpose**
  - Backport/fix for JSON-GLib Meson build metadata so consumers receive required compile defines for static and debug builds on Windows.
  - Addresses regression where macros moved into `config.h`, which does not propagate to downstream consumers, causing MSVC import/export symbol mismatch (`__imp_...` unresolved externals).

- **Important symbols/configuration**
  - Introduces/uses `json_compile_args` in top-level `meson.build`.
  - Adds `-DJSON_STATIC_BUILD` when `default_library == 'static'`.
  - Adds `-DJSON_ENABLE_DEBUG` when `get_option('debug')` is true.
  - Propagates those defines in three integration points:
    - `library(... c_args: ... + json_compile_args)` in `json-glib/meson.build`
    - `pkgconfig.generate(... extra_cflags: json_compile_args)`
    - `declare_dependency(... compile_args: json_compile_args)`

- **Dependencies and build-system touchpoints**
  - Meson core options (`default_library`, `debug`).
  - Meson `pkgconfig` module (`pkgg.generate`) for external consumers.
  - `declare_dependency()` for in-tree Meson dependents.
  - MSVC behavior around `dllimport`/`dllexport` is the practical failure mode shown.

- **Integration role in repo**
  - This patch lives under GStreamer’s `packagefiles` overlay for vendored `json-glib-1.10.8`, so it customizes upstream behavior during subproject/package build without requiring immediate upstream version bump.
  - Ensures both internal and pkg-config-based downstreams compile with correct ABI/debug macros.

- **Risks / caveats**
  - `get_option('debug')` may not cover all debug-like buildtypes uniformly (`debugoptimized` semantics can differ); behavior depends on Meson option definition in this project.
  - Macro propagation now exists in multiple paths; future refactors must keep `library`, `pkgconfig`, and `declare_dependency` aligned.
  - If consumers bypass both pkg-config and Meson dependency objects, they may still miss required defines.

- **Study notes**
  - Root cause pattern: defines affecting symbol decoration must be exported via consumer-facing compile flags, not only generated config headers.
  - Validation targets:
    - Windows + MSVC static build link of sample/tools.
    - Debug build ensuring `JSON_ENABLE_DEBUG` consistency for both producer and consumer.
    - Check generated `.pc` file contains expected `Cflags`.

