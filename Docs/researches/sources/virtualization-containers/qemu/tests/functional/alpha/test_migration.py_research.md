# Research: sources/virtualization-containers/qemu/tests/functional/alpha/test_migration.py

Source group: `group-036829-f708a1ec8720`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/functional/alpha/meson.build`
**Purpose**
- Declares Alpha functional test membership for Meson-driven test selection.

**Important symbols / configuration**
- `tests_alpha_system_quick = ['migration']`
- `tests_alpha_system_thorough = ['clipper', 'replay']`
- Implies `migration` is expected in faster CI lanes, while `clipper` and `replay` are heavier/deeper checks.

**Dependencies**
- Meson test discovery conventions used by QEMU functional test harness.

**Integration role**
- Connects Python test modules (`test_migration.py`, `test_clipper.py`, `test_replay.py`) to CI/runtime test tiers for Alpha system emulation.

**Risks**
- Misclassification (quick vs thorough) can hurt CI signal quality (slow quick lane or under-tested thorough lane).
- Name drift between list entries and actual test module names can silently drop coverage.

**Study notes**
- Verify how these list entries map to invoked test binaries/scripts in the parent Meson files.

---

### `sources/virtualization-containers/qemu/tests/functional/alpha/test_clipper.py`
**Purpose**
- Boots a Debian Alpha kernel on `clipper` machine and validates boot reached kernel command-line echo on serial console.

**Important symbols / configuration**
- `AlphaClipperTest(LinuxKernelTest)`
- `ASSET_KERNEL`: Debian Lenny installer kernel URL + pinned SHA256.
- `test_alpha_clipper()`:
  - `self.set_machine('clipper')`
  - `self.uncompress(..., format="gz")`
  - VM args: `-nodefaults -kernel <path> -append <cmdline>`
  - cmdline: `KERNEL_COMMON_COMMAND_LINE + 'console=ttyS0'`
  - pass condition: console contains `Kernel command line: ...`

**Dependencies**
- `qemu_test.LinuxKernelTest`, `qemu_test.Asset`
- Network/download cache for external asset from `archive.debian.org`
- QEMU alpha `clipper` machine support and serial console output behavior.

**Integration role**
- Provides architecture/machine-specific boot smoke test in thorough lane, validating kernel boot path and basic console plumbing.

**Risks**
- External historical URL availability or mirror instability.
- Very old kernel/userspace assumptions may fail on future emulator behavior changes.
- Console pattern matching is narrow; boot regressions not affecting this line may be missed.

**Study notes**
- Compare with other arch `LinuxKernelTest` cases for common failures (asset fetch, decompression, console timing).

---

### `sources/virtualization-containers/qemu/tests/functional/alpha/test_migration.py`
**Purpose**
- Exercises Alpha VM migration transports on `clipper`.

**Important symbols / configuration**
- `AlphaMigrationTest(MigrationTest)`
- Three tests all set machine then call inherited helpers:
  - `migration_with_tcp_localhost()`
  - `migration_with_unix()`
  - `migration_with_exec()`

**Dependencies**
- `migration.MigrationTest` provides generic migration orchestration/assertions.
- Local transport capabilities: TCP loopback, Unix sockets, exec-based channel.

**Integration role**
- Alpha-specific hook into shared migration test matrix; keeps migration core coverage in quick tier for this architecture.

**Risks**
- If base `MigrationTest` assumptions are less compatible with Alpha machine defaults, failures may be transport-independent but appear as transport regressions.
- Exec/unix transport can be environment-sensitive in constrained CI sandboxes.

**Study notes**
- Inspect `MigrationTest` base to understand exact success criteria (guest state checks, completion events, downtime thresholds).

---

### `sources/virtualization-containers/qemu/tests/functional/alpha/test_replay.py`
**Purpose**
- Validates record/replay flow for Alpha `clipper` boot by checking deterministic console output.

**Important symbols / configuration**
- `AlphaReplay(ReplayKernelBase)`
- `ASSET_KERNEL`: same Debian Alpha kernel URL/hash as `test_clipper.py`.
- `test_clipper()`:
  - `set_machine('clipper')`
  - decompress kernel (`format='gz'`)
  - cmdline includes `console=ttyS0`
  - `run_rr(..., console_pattern, shift=9, args=('-nodefaults',))`

**Dependencies**
- `replay_kernel.ReplayKernelBase` (record/replay harness)
- `qemu_test.Asset`
- QEMU replay subsystem support for target/machine.

**Integration role**
- Adds Alpha coverage for replay determinism using a minimal kernel boot scenario; complements plain boot and migration tests.

**Risks**
- Replay timing/`shift=9` sensitivity can produce flaky behavior across host performance profiles.
- Same external asset availability risk as clipper boot test.
- Pattern only checks one console line, so subtle replay divergence may escape detection.

**Study notes**
- Investigate why `shift=9` is required for Alpha here; likely architecture-specific replay timing tuning worth documenting.

