# Research: sources/virtualization-containers/qemu/tests/functional/sparc/test_migration.py

Source group: `group-036852-93463455aa15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/tests/functional/sparc/meson.build`

**Purpose**
- Defines SPARC functional test grouping for QEMU’s Meson test matrix.

**Important symbols/configuration**
- `tests_sparc_system_quick = ['migration']`
- `tests_sparc_system_thorough = ['replay', 'sun4m']`
- Implies two execution tiers: fast smoke coverage vs deeper coverage.

**Dependencies**
- Meson test discovery conventions in QEMU’s test harness.
- Python test modules named to match listed entries (`test_migration.py`, `test_replay.py`, `test_sun4m.py`).

**Integration role**
- Controls which SPARC tests run in quick CI lanes versus thorough lanes.
- Impacts runtime/cost and regression detection depth.

**Risks**
- Misclassification can either slow quick CI (if too heavy) or reduce confidence (if too shallow).
- Name drift between list entries and actual test files can silently break intended coverage depending on harness behavior.

**Study notes**
- Verify how QEMU maps `migration`/`replay`/`sun4m` to Python test targets.
- Check whether architecture-specific gates (availability of SPARC machine types) are handled centrally or in each test.

---

### FILE: `sources/virtualization-containers/qemu/tests/functional/sparc/test_migration.py`

**Purpose**
- Runs SPARC-specific migration transport tests by reusing generic migration test logic.

**Important symbols/configuration**
- `class SparcMigrationTest(MigrationTest)`
- Test cases:
  - `test_migration_with_tcp_localhost()` uses machine `SS-4`
  - `test_migration_with_unix()` uses machine `SS-5`
  - `test_migration_with_exec()` uses machine `SS-4`
- Entry point: `MigrationTest.main()`

**Dependencies**
- External base class: `migration.MigrationTest`
- Relies on inherited helpers:
  - `set_machine(...)`
  - `migration_with_tcp_localhost()`
  - `migration_with_unix()`
  - `migration_with_exec()`

**Integration role**
- Adds architecture/machine coverage for migration transport paths without duplicating transport logic.
- Serves as quick-tier SPARC coverage (per `meson.build`).

**Risks**
- Hardcoded machine model strings (`SS-4`, `SS-5`) can break if machine aliases/configuration change.
- No explicit assertions in this file; correctness depends on inherited methods’ validation.
- Potential environment sensitivity for transport mechanisms (Unix sockets/exec path handling), though specifics are in base class.

**Study notes**
- Inspect `MigrationTest` to confirm pass/fail criteria and migration completion checks.
- Compare why `SS-5` is selected only for Unix transport; rationale may reflect historical stability/coverage intent.

---

### FILE: `sources/virtualization-containers/qemu/tests/functional/sparc/test_replay.py`

**Purpose**
- Validates record/replay-style kernel boot behavior on SPARC (`sun4m` family context) and checks console output.

**Important symbols/configuration**
- `class SparcReplay(ReplayKernelBase)`
- Asset:
  - `ASSET_DAY11 = Asset(url, sha256)`
  - URL points to `day11.tar.xz`; checksum pinned.
- `test_replay()`:
  - `set_machine('SS-10')`
  - Extracts `member="day11/zImage.elf"`
  - Calls `run_rr(kernel_path, self.REPLAY_KERNEL_COMMAND_LINE, 'QEMU advent calendar')`
- Entry point: `ReplayKernelBase.main()`

**Dependencies**
- `qemu_test.Asset` for managed downloadable artifact.
- `replay_kernel.ReplayKernelBase` for replay harness and command-line setup.
- Network/download availability unless asset cache is pre-populated.

**Integration role**
- Provides thorough-tier SPARC replay coverage (per `meson.build`).
- Couples replay infrastructure with a known-good SPARC kernel artifact and expected console marker.

**Risks**
- External artifact hosting availability affects test reliability.
- Checksum pinning protects integrity but causes hard failures on upstream asset changes.
- Console string match (`'QEMU advent calendar'`) is brittle if boot output changes.

**Study notes**
- Review `ReplayKernelBase.run_rr` semantics (record+replay phases, determinism checks, timeout policy).
- Confirm whether asset caching/mirroring exists in CI to reduce network flakiness.

---

### FILE: `sources/virtualization-containers/qemu/tests/functional/sparc/test_sun4m.py`

**Purpose**
- Functional SPARC boot test for `SS-20` machine, asserting successful kernel launch via console output.

**Important symbols/configuration**
- `class Sun4mTest(LinuxKernelTest)`
- Shared asset definition:
  - `ASSET_DAY11 = Asset(url, sha256)` (same tarball/checksum as replay test)
- `test_sparc_ss20()`:
  - `set_machine('SS-20')`
  - `archive_extract(self.ASSET_DAY11)`
  - `launch_kernel(self.scratch_file('day11', 'zImage.elf'), wait_for='QEMU advent calendar')`
- Entry point: `LinuxKernelTest.main()`

**Dependencies**
- `qemu_test.LinuxKernelTest` for boot harness methods.
- `qemu_test.Asset` for download + integrity pinning.
- Depends on extracted archive layout (`day11/zImage.elf`) and expected boot banner text.

**Integration role**
- Adds architecture/machine-specific thorough boot coverage distinct from replay and migration.
- Complements replay test by validating standard kernel launch path on a different machine model (`SS-20` vs `SS-10`).

**Risks**
- Same external artifact/network fragility as replay test.
- Hardcoded file path and expected console substring can fail on artifact content or kernel output drift.
- Implicit dependence on `scratch_file` path conventions from base class.

**Study notes**
- Compare `launch_kernel` default args/timeouts in `LinuxKernelTest` to assess flakiness risk.
- Consider consolidating shared SPARC day11 asset declaration to reduce duplication if broader refactor is desired.

