# Research: sources/virtualization-containers/qemu/tests/functional/acpi-bits/bits-tests/smilatency.py2

Source group: `group-036828-ac63afe475cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/virtualization-containers/qemu/tests/functional/acpi-bits/bits-tests/smbios.py2](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/functional/acpi-bits/bits-tests/smbios.py2)
- **Purpose**
  - Full SMBIOS/DMI table discovery + decode module for BIOS Bits test VM.
  - Supports legacy scan (`0xF0000-0xFFFFF`) and EFI config table lookup, then parses header + all SMBIOS structure types (0–42, 126, 127, unknown fallback).
- **Important symbols/configuration**
  - `SMBIOS`: entry object; builds `header`, `structures`, and type lookup (`structure_type`).
  - `Header`: parses SMBIOS entry-point fields including table address/length.
  - `SmbiosBaseStructure`: common fixed-header/string-table parsing pattern used by all structure subclasses.
  - `_smbios_structures`: ordered decoder registry; `SmbiosStructureUnknown` must remain last.
  - Output/check helpers: `log_smbios_info()`, `dump_raw()`, `dump()`, `annex_a_conformance()`.
- **Dependencies**
  - BIOS Bits runtime modules: `bits`, `bitfields`, `unpack`, `redirect`, `ttypager`.
  - Platform-specific dependency on `efi` when `sys.platform == "BITS-EFI"`.
  - `ctypes`, `uuid`, `struct`, `sys`.
- **Integration role**
  - Foundational hardware metadata decoder used by functional tests and interactive diagnostics.
  - Provides both human-readable summaries and raw memory dumps for low-level debugging.
- **Risks / issues visible in code**
  - Heavy use of bare `except:` can hide parse defects and allow partial/incorrect results.
  - Inconsistent error flags (`decode_failure` vs `decodeFailure`) reduce reliability of failure detection.
  - Multiple likely logic bugs in conformance checks (examples: inverted `_DMI_` anchor check, impossible `and` conditions for UUID/wakeup checks, direct checksum-field comparison vs computed checksum in some checks).
  - Python 2 idioms (`has_key`, `xrange`, print statements) lock portability.
  - `structure_type()` rebuilds a matrix each call and may return mixed scalar/list types depending on duplicates.
- **Study notes**
  - Best read order: `SMBIOS` -> `Header` -> `SmbiosBaseStructure` -> one representative type class -> `_smbios_structures` registry -> dump/conformance utilities.
  - Treat `annex_a_conformance()` as partial/in-progress; verify each rule against SMBIOS spec before trusting failures.

## [sources/virtualization-containers/qemu/tests/functional/acpi-bits/bits-tests/smilatency.py2](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/functional/acpi-bits/bits-tests/smilatency.py2)
- **Purpose**
  - Measures SMI latency and reports threshold compliance (`<150us`) plus latency distribution bins.
  - Includes a synthetic I/O-triggered SMI timing helper (`outb` to SMI port).
- **Important symbols/configuration**
  - `smi_latency()`: main benchmark over 15 seconds using `bits.smi_latency(...)`.
  - `MSR_SMI_COUNT = 0x34`: optional count delta reporting.
  - `test_with_usb_disabled()`: runs latency test after `usb.handoff_to_os()`.
  - `time_io_smi(port=0xb2, value=0, count=1000)`: manual SMI trigger timing utility.
  - `register_tests()` currently effectively disabled (`pass`; registration lines commented).
- **Dependencies**
  - `bits`, `testsuite`, `usb`, `time`, `collections.namedtuple`.
- **Integration role**
  - Performance/regression test for firmware SMI behavior; intended for BIOS Bits menu/test harness.
- **Risks / issues visible in code**
  - Not registered by default, so coverage may be absent unless invoked manually.
  - Results are noise-sensitive (keyboard/user activity warning, platform interrupt behavior).
  - Time-based estimate in `time_io_smi` is coarse and not deterministic across runs.
- **Study notes**
  - Prioritize understanding `bits.smi_latency` return shape (`max`, `total`, `count`, `times`) since reporting logic depends on it.
  - If enabling in CI-like flows, isolate environment and suppress external input sources.

## [sources/virtualization-containers/qemu/tests/functional/acpi-bits/bits-tests/testacpi.py2](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/functional/acpi-bits/bits-tests/testacpi.py2)
- **Purpose**
  - ACPI conformance/consistency test suite covering table checksums and selected semantic checks (`_MAT`, optional `_PSS`, etc.).
- **Important symbols/configuration**
  - `register_tests()`: registers active ACPI tests (DSDT/FACP/HPET/MADT/MPST/RSDP/XSDT and `_MAT`); `_PSS` tests are commented out.
  - `test_mat()`: cross-validates Processor objects, `_MAT` subtables, and MADT mappings.
  - `test_pss()`, `test_pstates()`, `test_psd_thread_scope()`: deeper CPU power-state validation (present but not all registered).
  - `test_table_checksum(data)`: generic ACPI checksum rule.
  - Table-specific wrappers: `test_apic`, `test_dsdt`, `test_facp`, `test_hpet`, `test_mpst`, `test_rsdp`, `test_xsdt`.
- **Dependencies**
  - `acpi`, `bits`, `bits.mwait`, `testutil`, `testsuite`, `time`, `struct`.
- **Integration role**
  - Core firmware validation module in BIOS Bits ACPI test submenu.
  - Bridges raw ACPI table parsing (`acpi.parse_*`) with pass/fail assertions in `testsuite`.
- **Risks / issues visible in code**
  - Missing tables often return early without explicit fail, which can under-report coverage gaps.
  - Runtime P-state test writes `IA32_PERF_CTL` and busy-waits; potential side effects/timing flakiness.
  - Some tests exist but are not active via `register_tests()`.
- **Study notes**
  - Start from `register_tests()` to see what is truly exercised.
  - `_MAT` test is highest-value consistency check because it correlates AML declarations with MADT topology.

## [sources/virtualization-containers/qemu/tests/functional/acpi-bits/bits-tests/testcpuid.py2](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/functional/acpi-bits/bits-tests/testcpuid.py2)
- **Purpose**
  - Utilities for checking CPUID consistency across logical CPUs, with configurable mask/shift behavior per register.
- **Important symbols/configuration**
  - `cpuid_helper(...)`: collects per-CPU CPUID outputs, applies masks/shifts, groups unique tuples, and builds human-readable diagnostics.
  - `test_cpuid_consistency(...)`: test harness wrapper asserting single unique CPUID result set.
  - Supports global `mask` or per-register masks (`eax_mask`, `ebx_mask`, `ecx_mask`, `edx_mask`).
- **Dependencies**
  - `bits` (CPU list + CPUID calls), `testsuite`, `testutil` (`find_common_mask`, APIC formatting).
- **Integration role**
  - Shared helper for firmware/CPU feature uniformity tests in multiprocessor environments.
- **Risks / issues visible in code**
  - Python 2-only constructs (`iterkeys`, print style in ecosystem) limit portability.
  - Mask defaults rely on bitwise `~0` sentinel semantics; behavior is correct in current style but easy to misuse when porting/refactoring.
- **Study notes**
  - Focus on how `uniques` map enables both strict equality checks and “common bits” diagnostics when values differ across CPUs.


