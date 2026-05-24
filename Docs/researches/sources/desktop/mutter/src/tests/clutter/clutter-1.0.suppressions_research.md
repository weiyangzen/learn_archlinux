# Research: sources/desktop/mutter/src/tests/clutter/clutter-1.0.suppressions

Source group: `group-011658-cb7b293db824`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/mutter/src/tests/clutter/README`

**Purpose**
- Defines the testing taxonomy for Clutter tests in Mutter: `conform/`, `performance/`, `interactive/`, and `accessibility/`.
- Sets expectations for CI suitability, metric reporting format, and test documentation quality.

**Important symbols / configuration**
- Performance marker output contract: lines formatted like `@ marker-name: 42.23` on stdout.
- FPS-specific guidance: tests using framerate as metric must explicitly enable FPS debugging.
- Shared helper mention: `test-common.h` provides FPS reporting utilities.
- Valgrind guidance: use repository suppression file when running tests under Valgrind.

**Dependencies**
- GLib test API/macros and Clutter test API for conformance-style unit tests.
- ATK interfaces for accessibility tests.
- Valgrind (Memcheck) workflow integration via suppression file.

**Integration role**
- Acts as policy/spec for how test suites are organized and consumed by CI/perf pipelines.
- Bridges test source behavior (stdout markers, test descriptions) with external tooling that parses performance metrics.

**Risks**
- Marker format drift would break automated perf metric ingestion.
- Over-reliance on interactive tests reduces CI signal and regression detection.
- Missing rationale/bug links in tests can make failures hard to triage historically.
- Not using suppressions in Valgrind runs may create noisy false positives.

**Study notes**
- Treat this as normative guidance for adding or migrating tests.
- If touching perf tests, verify marker strings are stable and machine-parseable.
- Prioritize moving deterministic interactive cases into `conform/` where feasible.

---

### FILE: `sources/desktop/mutter/src/tests/clutter/clutter-1.0.suppressions`

**Purpose**
- Valgrind Memcheck suppression file for known/accepted issues in Clutter test runs (GLX/Mesa/X11/Font/Pango/GType paths).

**Important symbols / configuration**
- Suppression blocks are named (e.g., `ioctl_1`, `mesa_init_context`, `type_register`) and typed (`Memcheck:Param`, `Memcheck:Leak`).
- Pattern matching via stack frames (`fun:` entries, wildcards like `fun:*alloc`, ellipsis `...`) to tolerate call-stack variation.
- Covers:
  - GLX/ioctl parameter warnings during redraw/context ops.
  - One-time/init-path leaks from GLib type system, GLX, fontconfig, freetype, Xlib, Pango, and Clutter/Cogl internals.

**Dependencies**
- Coupled to Valgrind Memcheck suppression syntax.
- Platform/driver stack assumptions: GLX, Mesa/DRI, X11, Pango/Fontconfig/Freetype, GLib GType.

**Integration role**
- Keeps memory-check test runs actionable by filtering expected third-party/system/library noise.
- Supports the README’s instruction for Valgrind-backed test execution.

**Risks**
- Overbroad suppressions (`*alloc`, `...`) can hide real regressions if stack signatures overlap.
- Stack/function-name changes in dependencies can make suppressions stale (false negatives or renewed noise).
- GLX/X11-centric entries may be less relevant on non-GLX backends, risking maintenance drift.

**Study notes**
- Revalidate suppressions periodically against current dependency versions.
- Prefer tightening patterns for project-owned frames when possible to reduce masking risk.
- When investigating leaks, run with and without selected suppressions to confirm ownership.

---

### FILE: `sources/desktop/mutter/src/tests/clutter/meson.build`

**Purpose**
- Top-level Meson entry for Clutter test subtree: defines include paths and includes all test category subdirectories.

**Important symbols / configuration**
- `clutter_tests_includepath = include_directories('.')`
- `clutter_tests_includes = [ tests_includepath, clutter_tests_includepath ]`
- Subdir composition:
  - `accessibility`
  - `conform`
  - `interactive`
  - `micro-bench`
  - `performance`

**Dependencies**
- Depends on parent-defined `tests_includepath`.
- Meson build system and per-subdir `meson.build` files.

**Integration role**
- Aggregates all Clutter test classes into the build graph and propagates shared include path configuration.
- Build-time reflection of README taxonomy (plus `micro-bench` category).

**Risks**
- Hidden coupling to parent scope variable `tests_includepath`; breakage if renamed/removed upstream.
- Category mismatch risk: README mentions `performance/`, build uses both `performance/` and `micro-bench/` (possible doc drift).
- Missing/incorrect subdir files can silently drop test coverage from builds if not monitored.

**Study notes**
- Confirm whether `micro-bench` is intentionally distinct from `performance` in current test strategy.
- If adding new test categories, update both Meson and README to prevent taxonomy divergence.

