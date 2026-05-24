# Research: sources/base-system/util-linux/tests/ts/lscpu/dumps/rv64-milkvpioneer.tar.gz

Source group: `group-009464-70900ca95014`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/tests/ts/lscpu/dumps/rv64-milkvpioneer.tar.gz`
- **Purpose**: RISC-V (`rv64`) sysroot fixture for `lscpu` regression coverage on a large CPU topology.
- **Important symbols/config**:
  - Root dir: `rv64-milkvpioneer`
  - Very large sysfs CPU tree (`~2213` members, `cpu0..cpu63` seen).
  - Includes `/proc/cpuinfo`; does **not** include `/sys/kernel/cpu_byteorder`.
  - Includes `sys/devices/system/cpu/*/topology/cluster_id` and `smt/active`.
- **Dependencies**: Consumed by `tests/ts/lscpu/lscpu` via `tar -zxf` + `lscpu --sysroot`.
- **Integration role**: Exercises parse and topology formatting on dense RISC-V CPU layouts.
- **Risks**:
  - Missing `cpu_byteorder` triggers harness post-filter (`sed` removing “Byte Order” line), potentially hiding byte-order regressions.
  - Large fixture increases maintenance cost and review noise.
- **Study notes**: Good target for validating scaling behavior (`--parse`, `--physical`) with many logical CPUs.

## FILE: `sources/base-system/util-linux/tests/ts/lscpu/dumps/rv64-visionfive2.tar.gz`
- **Purpose**: Smaller RISC-V board fixture (4 CPUs) for topology/cache parsing.
- **Important symbols/config**:
  - Root dir: `rv64-visionfive2`
  - `~328` members, `cpu0..cpu3`.
  - Has `/proc/cpuinfo` and `/sys/kernel/cpu_byteorder`.
  - Has cache entries (`cpu0/cache/index0/size`) and `cluster_id`.
- **Dependencies**: Same `lscpu` harness path.
- **Integration role**: Complements large RV64 fixture with compact, cache-rich sysfs representation.
- **Risks**: Real-hardware-specific layout may drift from newer kernels.
- **Study notes**: Useful baseline to compare with `rv64-milkvpioneer` for topology/caching differences.

## FILE: `sources/base-system/util-linux/tests/ts/lscpu/dumps/s390-kvm.tar.gz`
- **Purpose**: IBM s390 KVM virtualized fixture.
- **Important symbols/config**:
  - Root dir: `s390-kvm`
  - `~74` members, `cpu0..cpu2`.
  - Includes both `/proc/cpuinfo` and `/proc/sysinfo`.
  - s390 topology keys include `book_id`, siblings lists, package/core/thread IDs.
- **Dependencies**: Same harness; architecture line is filtered by script.
- **Integration role**: Validates s390-specific topology reporting under KVM.
- **Risks**: Small CPU count may miss corner cases for larger s390 partitions.
- **Study notes**: Good minimal sample for s390 `book_*` fields.

## FILE: `sources/base-system/util-linux/tests/ts/lscpu/dumps/s390-lpar-drawer.tar.gz`
- **Purpose**: s390 LPAR fixture with drawer-level topology.
- **Important symbols/config**:
  - Root dir: `s390-lpar-drawer`
  - `~879` members, `cpu0..cpu7`.
  - Includes `/proc/cpuinfo`, `/proc/sysinfo`.
  - Has `topology/drawer_id`, `drawer_siblings*`, `book_id`, cache index files.
- **Dependencies**: Same harness.
- **Integration role**: Covers advanced s390 hierarchy (`drawer` + `book`) not present in simpler fixtures.
- **Risks**: High topology complexity increases chance of stale expected behavior if s390 topology semantics evolve.
- **Study notes**: Key fixture for validating multi-level s390 topology formatting.

## FILE: `sources/base-system/util-linux/tests/ts/lscpu/dumps/s390-lpar.tar.gz`
- **Purpose**: General s390 LPAR fixture (broader CPU set, simpler than drawer variant).
- **Important symbols/config**:
  - Root dir: `s390-lpar`
  - `~358` members, `cpu0..cpu19`.
  - Includes `/proc/cpuinfo` and `/proc/sysinfo`.
  - Per-CPU topology paths include `book_*`, `core_*`, `thread_*`, package IDs.
- **Dependencies**: Same harness.
- **Integration role**: Mainline s390 partition scenario with moderate CPU count.
- **Risks**: No explicit byte-order file; output normalization may mask related changes.
- **Study notes**: Good comparison point between `s390-kvm` and `s390-lpar-drawer`.

## FILE: `sources/base-system/util-linux/tests/ts/lscpu/dumps/s390-nested-virt.tar.gz`
- **Purpose**: s390 nested virtualization fixture.
- **Important symbols/config**:
  - Root dir: `s390-nested-virt`
  - `~297` members, `cpu0..cpu1`.
  - Includes `/proc/cpuinfo`, `/proc/sysinfo`.
  - Has `smt/active`, vulnerabilities entries (e.g., `meltdown`), and `drawer_id` + `book_id`.
- **Dependencies**: Same harness.
- **Integration role**: Captures nested-virtualization metadata interactions on s390.
- **Risks**: Security/vulnerability sysfs keys are kernel-dependent and may age quickly.
- **Study notes**: Useful for checking virtualization-sensitive fields and optional sysfs handling.

## FILE: `sources/base-system/util-linux/tests/ts/lscpu/dumps/s390-zvm.tar.gz`
- **Purpose**: s390 z/VM fixture.
- **Important symbols/config**:
  - Root dir: `s390-zvm`
  - `~93` members, `cpu0..cpu3`.
  - Includes `/proc/cpuinfo`, `/proc/sysinfo`.
  - Contains `book_id` and sibling topology fields.
- **Dependencies**: Same harness.
- **Integration role**: Distinct hypervisor mode for s390 coverage.
- **Risks**: Small fixture footprint may not expose scaling bugs.
- **Study notes**: Good targeted sample for z/VM-specific topology behavior.

## FILE: `sources/base-system/util-linux/tests/ts/lscpu/dumps/sparc64.tar.gz`
- **Purpose**: SPARC64 architecture fixture.
- **Important symbols/config**:
  - Root dir: `sparc64`
  - `~124` members; sparse CPU IDs observed (up to `cpu15`).
  - Includes `/proc/cpuinfo`; no `/proc/sysinfo` in this dump.
  - Exposes SPARC-style cache/clock sysfs (`l1_*`, `l2_*`, `clock_tick`).
- **Dependencies**: Same harness.
- **Integration role**: Non-x86/non-s390 legacy architecture guardrail.
- **Risks**: Sparse CPU numbering can surprise parsers if assumptions leak in.
- **Study notes**: Important for cache-field compatibility outside common x86 paths.

## FILE: `sources/base-system/util-linux/tests/ts/lscpu/dumps/vbox-win.tar.gz`
- **Purpose**: VirtualBox-on-Windows style guest fixture (Linux sysroot snapshot from that environment).
- **Important symbols/config**:
  - Root dir: `vbox-win`
  - `~232` members, `cpu0..cpu1`.
  - Includes `/proc/cpuinfo`.
  - Has `intel_pstate`, `cpufreq`, CPU cache index files.
- **Dependencies**: Same harness.
- **Integration role**: Virtualized x86 cpufreq/pstate coverage with small topology.
- **Risks**: Hypervisor-specific cpufreq exposure can vary by host/kernel versions.
- **Study notes**: Useful when investigating x86 frequency/governor parsing regressions.

## FILE: `sources/base-system/util-linux/tests/ts/lscpu/dumps/vmware_fpe.tar.gz`
- **Purpose**: VMware fixture with richer modern x86 sysfs surface.
- **Important symbols/config**:
  - Root dir: `vmware_fpe`
  - `~2665` members, `cpu0..cpu15`.
  - Includes `/proc/cpuinfo`.
  - Contains `smt/active`, vulnerability files (`meltdown`, `spectre_*`, etc.), cpufreq policy directories, and cache index files.
- **Dependencies**: Same harness.
- **Integration role**: High-detail x86 virtualization fixture for advanced output fields.
- **Risks**:
  - Large and feature-dense; sensitive to kernel feature naming drift.
  - Vulnerability-related keys can change semantics over time.
- **Study notes**: Best fixture here for stress-testing optional-feature detection and verbose parse paths.

---

### Cross-file integration context
- All files are consumed uniformly by `tests/ts/lscpu/lscpu`:
  - extract archive into `$TS_OUTDIR/dumps/<name>`
  - run `lscpu --sysroot`, `lscpu --parse --sysroot`, and `lscpu --parse --physical --sysroot`
  - remove `Architecture` line always; remove `Byte Order` line when `sys/kernel/cpu_byteorder` is absent.
- Net effect: these archives are **golden hardware snapshots** anchoring architecture/hypervisor regression coverage for `lscpu`’s sysroot mode.

