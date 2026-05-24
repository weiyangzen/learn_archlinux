# Research: sources/multimedia/gstreamer/subprojects/packagefiles/microdns-0.2.0/microdns-meson-fixes.patch

Source group: `group-025325-bb0d9a9a329e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/multimedia/gstreamer/subprojects/packagefiles/microdns-0.2.0/microdns-meson-fixes.patch`

- **Purpose**: Backports a 5-commit upstream microdns patch series to improve Meson build/packaging behavior and Windows compatibility, likely so GStreamer’s bundled `microdns-0.2.0` builds reliably in this packaging context.
- **What changes**:
- Adds GitHub CI workflow (`.github/workflows/build.yml`) testing Meson+ninja builds on Ubuntu with both `clang` and `gcc`.
- Documents and renames parameters in `strrcmp()` in `src/mdns.c` without changing behavior (`suffix compare`, returns `0` on match).
- Replaces template-based pkg-config generation (`src/microdns.pc.in` + `configure_file`) with Meson `pkgconfig.generate()`.
- On Windows, enforces/sets minimum API target to Vista (`_WIN32_WINNT_VISTA`) so checks for `inet_ntop`, `poll`, and `struct pollfd` are valid with MinGW.
- Cleans Meson config by removing now-unused `pkg_cdata` and simplifying `pkgconfig.generate(...)` arguments.
- **Important symbols/configuration**:
- Meson variables/functions: `deps`, `cc_args`, `cdata`, `cc.compiles`, `cc.links`, `cc.has_type`, `add_project_arguments`, `pkgconf.generate`, `declare_dependency`.
- Windows macros: `_WIN32_WINNT`, `WINVER`, `_WIN32_WINNT_VISTA`.
- Feature probes gated by args: `HAVE_INET_NTOP`, `HAVE_POLL`, `HAVE_STRUCT_POLLFD`.
- **Dependencies affected**:
- Windows system libs remain explicit: `ws2_32`, `iphlpapi`.
- pkg-config metadata now relies on Meson’s generator behavior; private link deps are expected to be handled automatically instead of explicit `Requires`.
- CI introduces external GH Actions usage (`actions/checkout@v2`) and Ubuntu package install (`meson`, `ninja-build`).
- **Integration role in repo**:
- This patch file is packaging glue for the subproject copy of microdns; it normalizes build-system behavior across Linux/Windows and reduces local maintenance of `.pc` templating.
- Aligns downstream packaged source with upstream fixes without requiring immediate version bump of microdns tarball.
- **Risks/regressions to watch**:
- Generated `microdns.pc` may differ from old template (especially dependency exposure), which can impact downstream consumers expecting explicit socket libs.
- Vista-minimum defines may still be insufficient for some toolchains/SDK combinations; probe success depends on compiler environment.
- CI workflow is included in patch but may be irrelevant in distro source packaging unless upstream repo metadata is preserved.
- **Study notes**:
- Commits are mostly refactor/build-system hygiene except Windows API-target fix, which is functional.
- `strrcmp()` patch is documentation/readability only; behavior appears intentionally unchanged.
- The patch series shows a progression: adopt Meson pkgconfig module, then clean leftovers and semantics.

