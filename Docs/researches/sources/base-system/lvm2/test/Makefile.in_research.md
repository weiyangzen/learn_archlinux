# Research: sources/base-system/lvm2/test/Makefile.in

Source group: `group-003861-cc2ece099328`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/lvm2/test/.gitignore`

**Purpose**
- Keeps generated test artifacts out of version control for the LVM2 test subtree.

**Important entries**
- `.bin-dir-stamp`: build/test stamp marker.
- `bin`, `init.sh`: generated helper artifacts/scripts.
- `results/`: default test output directory (matches `LVM_TEST_RESULTS` default in `Makefile.in`).

**Dependencies / integration role**
- Tied to test build/run flow in `test/Makefile.in` where stamp files and `results` are created.

**Risks**
- If new generated files are added but not ignored, repo noise/accidental commits can occur.
- Ignoring broad paths (like `bin`) can hide unintentionally edited files if developers place manual content there.

**Study notes**
- Compare ignored artifacts with `CLEAN_TARGETS`, `.tests-stamp`, and `.lib-dir-stamp` in `Makefile.in` to ensure consistency.

---

## `sources/base-system/lvm2/test/Makefile.in`

**Purpose**
- Primary build/run/install orchestrator for LVM2 test suite (`shell`, `api`, `unit`, `dbus`), including local and installed testsuite modes.

**Important symbols / configuration**
- Test selection:
- `T` (include regex), `S` (skip regex), `RUN`/`RUN_BASE` computed via `find ... -regex`.
- Output/control:
- `LVM_TEST_RESULTS` (default `results`), `VERBOSE`, exported fallback `PATH`.
- Feature-gated variants:
- `@BUILD_DMEVENTD@`, `@BUILD_LVMPOLLD@`, `@BUILD_LVMLOCKD@` control extra tools and `check_*` targets.
- Udev sync:
- `@UDEV_SYNC@` sets `dm_udev_synchronization`.
- Core build groups:
- `LIB_*` sets define scripts/binaries/config/data copied or linked into `lib/`.
- Path environment generation:
- `lib/paths-common`, `lib/paths`, `lib/paths-installed` build runtime env files with substituted configure values.
- Main targets:
- `check`, `check_system`, `check_local`, `check_local_extended`, optional lockd/lvmpolld checks, `run-unit-test`, `install`, `clean` via template.
- `.NOTPARALLEL` disables parallel make for safety/order.

**Dependencies**
- Includes `$(top_builddir)/make.tmpl` for common rules/macros.
- Uses configured paths/variables from Autotools substitutions (`@...@`).
- Depends on top-level artifacts:
- binaries/tools (e.g., `dmsetup`, daemons), profiles under `conf/`, command list `tools/.commands`, version files.
- Builds helper binaries from C/C++ sources (`lib/not.c`, `lib/runner.cpp`, etc.).

**Integration role**
- Bridges top-level LVM2 build outputs into an isolated test runtime via symlinks/wrappers (`lvm-wrapper`, tool links).
- Standardizes execution flavours (ndev/udev/lvmpolld/lvmlockd/devicesfile) so same test corpus runs across runtime modes.
- Supports both in-tree testing and installed testsuite execution (`lib/paths-installed`, installs to `datadir/libexecdir`).

**Risks**
- Regex-based test discovery (`find ... -regex`) can be brittle across path/layout changes.
- Heavy reliance on symlinks and generated path files may break in unusual filesystem or packaging contexts.
- Conditional targets depend on configure-time flags; missing build options can silently reduce coverage.
- `.NOTPARALLEL` avoids race issues but may mask underlying order-sensitive assumptions.
- Install step links/wraps many commands; mismatched `tools/.commands` or absent binaries can produce partial test environments.

**Study notes**
- Trace `./lib/runner` CLI usage and flavour semantics first; it is the execution center.
- Review generated `lib/paths*` files to understand runtime env injection and tool overrides.
- Map each `check_*` target to required daemons/services (`lvmpolld`, `lvmlockd`, `sanlock`, `dlm`, `idm`) before running in CI.
- Validate interplay of `LVM_TEST_*` environment variables with scripts under `test/lib/` for reproducibility.

