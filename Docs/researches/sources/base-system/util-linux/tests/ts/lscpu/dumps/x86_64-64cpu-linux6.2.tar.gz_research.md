# Research: sources/base-system/util-linux/tests/ts/lscpu/dumps/x86_64-64cpu-linux6.2.tar.gz

Source group: `group-009465-b0302d36011a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/tests/ts/lscpu/dumps/x86_64-64cpu-linux6.2.tar.gz`
**Purpose**: Newer-kernel x86_64 fixture for `lscpu --sysroot` coverage with modern CPU sysfs surface.

**Important symbols/configuration**: Contains synthetic `proc/cpuinfo`, `proc/bus/pci/devices`, and rich `sys/devices/system/cpu/*` tree including `online/offline/possible/present`, `cpufreq/policy*`, `smt/{control,active}`, and `vulnerabilities/*`. Observed values include `present/possible/online=0-7`, empty `offline`, `kernel_max=319`, `node0/cpumap=ff`, and `vulnerabilities/meltdown=Not affected`. `sys/kernel/cpu_byteorder` is present (`little`).

**Dependencies**: Consumed by the `tests/ts/lscpu/lscpu` harness via `tar`/`gzip`, then parsed by `TS_CMD_LSCPU` using `--sysroot`.

**Integration role**: Exercises current-kernel fields that older dumps do not have, especially SMT and vulnerability reporting paths.

**Risks**: Interface drift in vulnerability names or cpufreq policy files can make this fixture age quickly; binary tarball format is hard to diff/review in code review.

**Study notes**: Use this fixture when validating behavior tied to modern kernel metadata and when checking output stability without Byte Order line stripping (because `cpu_byteorder` exists).

---

## `sources/base-system/util-linux/tests/ts/lscpu/dumps/x86_64-64cpu.tar.gz`
**Purpose**: Large topology fixture (legacy-era) for high CPU-count and NUMA parsing behavior.

**Important symbols/configuration**: Includes `proc/cpuinfo`, PCI devices, full per-CPU cache topology files, cpufreq `ondemand` tunables, and cpuidle. Key observed values: `present=0-63`, `possible=0-79`, `online=0-63`, `offline=64-79`, `kernel_max=4095`; NUMA nodes present are `node0`, `node2`, `node3` (node-hole scenario). `cpu_byteorder` is missing.

**Dependencies**: Same harness path (`tests/ts/lscpu/lscpu`) with `lscpu` run in normal/`--parse`/`--parse --physical` modes.

**Integration role**: Stresses CPU-range handling, offline/possible distinctions, and non-contiguous NUMA node layouts.

**Risks**: Old snapshot (2012 timestamp) may not represent current kernel semantics; missing `cpu_byteorder` introduces host-endianness sensitivity, partially mitigated by harness post-filtering.

**Study notes**: Good fixture for regression checks around topology cardinality, cache parsing, and sparse node IDs.

---

## `sources/base-system/util-linux/tests/ts/lscpu/dumps/x86_64-dell_e4310.tar.gz`
**Purpose**: Small real-machine-style x86_64 fixture for low-core-count behavior and older sysfs layout.

**Important symbols/configuration**: Provides `proc/cpuinfo`, PCI devices, per-CPU cache entries, cpufreq `ondemand`, cpuidle, and node info. Observed values: `present=0-3`, `possible=0-7`, `online=0-3`, `offline=4-7`, `kernel_max=255`, single NUMA node (`node0`) with cpumap ending in `...000f`. `cpu_byteorder` is missing.

**Dependencies**: Used identically by `tests/ts/lscpu/lscpu` through `--sysroot`.

**Integration role**: Baseline fixture for compact topology and partial-population cases (`possible` > `online`).

**Risks**: Very old hardware-era data (2011 timestamp) may omit modern fields; can under-cover newer `lscpu` branches unless paired with newer dumps.

**Study notes**: Useful control case against large fixtures: easier to reason about expected CPU maps and parse output deltas.

