# Research: sources/base-system/systemd/mkosi/mkosi.coverage/mkosi.postinst

Source group: `group-008482-daac4a0eb2e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/mkosi/mkosi.coverage/mkosi.conf`

**Purpose**
- Activates mkosi coverage-specific content only when `COVERAGE=1` is set.
- Injects kernel command-line env propagation so runtime components see `COVERAGE_BUILD_DIR=/coverage`.

**Important symbols / configuration**
- `[Match] Environment=COVERAGE=1`: conditional config gate.
- `[Content] KernelCommandLine=`:
  - `COVERAGE_BUILD_DIR=/coverage`
  - `systemd.setenv=COVERAGE_BUILD_DIR=/coverage` (explicitly sets env via systemd at boot).

**Dependencies**
- mkosi’s config matching/content pipeline.
- Kernel cmdline parsing and systemd environment ingestion at boot.

**Integration role**
- This is the activation switch for the companion post-install logic (`mkosi.postinst`) and runtime coverage write path (`/coverage`).

**Risks**
- If `COVERAGE` is not set, no coverage boot-time env is injected.
- Relies on consumers honoring `COVERAGE_BUILD_DIR`; mismatch with tooling expectations could silently reduce coverage data.

**Study notes**
- The duplicated setting (`plain` + `systemd.setenv`) suggests defensive propagation across early boot/runtime layers.
- Keep `/coverage` path consistent with postinst-created directory and service overrides.

---

### `sources/base-system/systemd/mkosi/mkosi.coverage/mkosi.postinst`

**Purpose**
- Prepares coverage output storage in the image (`$BUILDROOT/coverage`) so all processes/users can write `.gcda`.
- Adds service overrides to relax sandboxing enough for gcov data emission.
- Ensures nspawn-launched containers also see `/coverage`.

**Important symbols / configuration**
- `set -e`: fail-fast script behavior.
- Cleanup and create:
  - remove stale `"$BUILDROOT"/coverage/*.gcda`
  - `mkdir -p "$BUILDROOT/coverage"`
- Compiler-mode branch:
  - `if ((LLVM)); then ... else ... fi`
  - LLVM path: preserves directory structure under `/coverage`.
  - GCC path with `-fprofile-dir=`: transforms `/` to `#` in target gcda names.
- Permissions:
  - `chmod --recursive 777 "$BUILDROOT/coverage"` for cross-user writes.
- Global service override:
  - `/usr/lib/systemd/system/service.d/99-gcov-override.conf`
  - `ProtectSystem=no`, `ProtectHome=no`
- Targeted `ReadWritePaths=/coverage` drop-ins for:
  - `capsule@`, `test-`, `systemd-journal-gatewayd`, `systemd-journal-upload`
  - user daemon `test-`
- nspawn integration:
  - `sed -ri ... systemd-nspawn@.service` appends `--bind=/coverage` to `ExecStart`.

**Dependencies**
- Bash, `find`, `sed`, `xargs`, `touch`, `chmod`, `rsync`.
- Build-time vars: `BUILDROOT`, `BUILDDIR`, `LLVM`.
- systemd unit/drop-in layout in image root.
- Coverage artifacts `.gcno` existing in build tree.

**Integration role**
- Bridges build outputs (`.gcno`) to runtime-writeable `.gcda` destinations.
- Alters systemd service confinement specifically to allow coverage writes.
- Extends into machinectl/nspawn test execution path via bind mount.

**Risks**
- `chmod 777` is intentionally permissive; weakens isolation/security in test images.
- Disabling `ProtectSystem`/`ProtectHome` broadens service filesystem access.
- Direct `sed` edit of `systemd-nspawn@.service` is brittle against upstream unit format changes.
- `xargs` without null delimiters may break on unusual filenames.
- Coverage file pre-creation logic depends on compiler naming conventions; mismatch can miss writes.

**Study notes**
- Script explicitly handles GCC vs LLVM gcda path semantics; this is the core portability mechanism.
- Overrides are scoped where possible (`test-` + known DynamicUser services) to avoid global namespace side effects.
- This is test-image-oriented plumbing; security trade-offs appear deliberate for coverage completeness.

