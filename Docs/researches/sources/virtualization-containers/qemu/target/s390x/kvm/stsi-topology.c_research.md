# Research: sources/virtualization-containers/qemu/target/s390x/kvm/stsi-topology.c

Source group: `group-036765-6ab6f53cfc43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/target/s390x/kvm/kvm.c`

- **Purpose**: Core s390x KVM backend for QEMU system emulation. It bridges KVM ioctls and s390 CPU/machine emulation for vCPU lifecycle, register sync, intercept/exit handling, interrupt injection, debug breakpoints, CPU model negotiation, crypto/CMMA/topology controls, and migration-relevant state.
- **Important symbols/config**
  - Capability state: `cap_mem_op`, `cap_s390_irq`, `cap_vcpu_resets`, `cap_protected`, `cap_zpci_op`, `cap_protected_dump`, `cap_hpage_1m`, `cap_ri`.
  - Feature toggles/attrs: CMMA (`KVM_S390_VM_MEM_*`), crypto attrs (`KVM_S390_VM_CRYPTO_*`), TOD clock attrs, CPU model attrs (`KVM_S390_VM_CPU_*`), topology attr (`KVM_S390_VM_CPU_TOPOLOGY`).
  - Exit/intercept dispatch: `kvm_arch_handle_exit()`, `handle_intercept()`, `handle_instruction()`, DIAG/SIGP/B2/B9/EB/E3 handlers.
  - Register sync paths: `kvm_arch_put_registers()` / `kvm_arch_get_registers()` with `KVM_SYNC_*` and one-reg fallbacks.
  - Debug paths: software breakpoints (`determine_sw_breakpoint_instr`, DIAG 501 vs `0x0000`), hardware breakpoints array management.
- **Dependencies**
  - KVM core APIs (`system/kvm_int.h`, linux `kvm.h`, `kvm_vm_ioctl`, `kvm_vcpu_ioctl`).
  - s390 subsystems: I/O instructions, SCLP, SIGP, IPL/diag handlers, zPCI handlers, topology/STSI helpers, PV helpers.
  - QEMU runtime infra: CPU iteration, BQL, tracing, migration state, machine properties.
- **Integration role**: Central architecture hook implementation used by generic KVM layer (`kvm_arch_*` entry points) and by s390 machine/CPU code for s390-specific operations (interrupts, mem ops, CPU state changes, topology, PV-enablement-adjacent behavior).
- **Risks**
  - Multiple hard-fail paths (`exit(1)`, `abort()`) on unexpected KVM/intercept conditions can terminate VM process.
  - Large feature/capability matrix with conditional fallbacks is error-prone across kernel version differences.
  - Some migration-critical one-reg operations are “best effort” (errors traced, not fatal), which can hide state-sync drift.
  - Global breakpoint storage (`hw_breakpoints`) relies on expected serialization.
- **Study notes**
  - Start from `kvm_arch_init()` for capability negotiation.
  - Then trace runtime flow: `kvm_arch_handle_exit()` -> intercept/instruction handlers.
  - For migration/debug focus on register sync + breakpoint + IRQ-state save/restore functions.
  - For CPU model behavior read `kvm_s390_get_host_cpu_model()` and `kvm_s390_apply_cpu_model()` as a pair.

---

## FILE: `sources/virtualization-containers/qemu/target/s390x/kvm/kvm_s390x.h`

- **Purpose**: Public s390x KVM interface header exposing functions implemented by `kvm.c` (and stubs when KVM disabled).
- **Important symbols/config**: Prototypes for mem-op, interrupt injection, reset/state control, clock APIs, CMMA/crypto hooks, topology control, migration IRQ-state helpers.
- **Dependencies**: `target/s390x/cpu-qom.h` for `S390CPU`/`CPUState` types; `EventNotifier`, `Error` from broader QEMU headers.
- **Integration role**: Contract layer used by other s390 target components (IPL, PV, topology, machine code) without tying them to implementation file details.
- **Risks**: Header/API drift against `stubs.c` or `kvm.c` can cause silent behavior mismatches at build-time/runtime variants.
- **Study notes**: Use as quick index of s390-KVM capabilities callable from other modules.

---

## FILE: `sources/virtualization-containers/qemu/target/s390x/kvm/meson.build`

- **Purpose**: Build wiring for s390x KVM-specific sources and linker behavior.
- **Important symbols/config**
  - When `CONFIG_KVM=true`: compile `pv.c`, `kvm.c`, `stsi-topology.c`.
  - Otherwise compile `stubs.c`.
  - On s390x with linker support, pass `-Wl,--s390-pgste` for KVM builds.
- **Dependencies**: Meson conditionals (`host_machine`, `cc.has_link_argument`), `s390x_system_ss` source set.
- **Integration role**: Selects real KVM implementation vs no-KVM stubs and enables PGSTE-related linker header support for host kernels.
- **Risks**: Toolchain/linker capability mismatch can skip pgste optimization path; behavior differences across KVM/non-KVM builds rely on stub correctness.
- **Study notes**: This file explains why APIs in headers are always present even when KVM is off.

---

## FILE: `sources/virtualization-containers/qemu/target/s390x/kvm/pv.c`

- **Purpose**: Protected Virtualization (PV) control plane for s390 guests, including UV/KVM command wrappers, secure IPL support, PV dump/query APIs, and confidential guest object integration.
- **Important symbols/config**
  - PV command wrapper: `__s390_pv_cmd()` + macros `s390_pv_cmd*`.
  - VM lifecycle: `s390_pv_vm_enable/disable`, async disable (`KVM_PV_ASYNC_CLEANUP_*`).
  - Secure execution flow: `s390_pv_set_sec_parms`, `s390_pv_unpack`, `s390_pv_verify`, reset error injection.
  - Dump/query: `s390_pv_query_info`, `kvm_s390_dump_*`, `kvm_s390_pv_dmp_get_size_*`.
  - QOM type: `S390PVGuest` implementing `ConfidentialGuestSupport` with `kvm_init` checks.
- **Dependencies**
  - KVM PV ioctls (`KVM_S390_PV_COMMAND`, `KVM_S390_PV_CPU_COMMAND`).
  - s390 machine/CPU state, SCLP structures, confidential guest framework, threading for async cleanup.
- **Integration role**: Connects machine-level confidential-guest configuration to low-level PV commands and provides data/services needed during secure boot, reset, and dump operations.
- **Risks**
  - Several operations intentionally fatal on failure (`s390_pv_cmd_exit` -> `exit(1)`).
  - Static cached VM/dump info (`info_valid`, `info_vm`, `info_dump`) assumes valid query ordering and lifecycle.
  - Async disable path depends on memory size/capability checks and detached thread behavior.
- **Study notes**
  - Read in order: command wrapper -> info query -> lifecycle -> secure-IPL ops -> dump ops -> `S390PVGuest` type registration.
  - Pay attention to how PV CPU-count constraints are derived from SCCB page limits.

---

## FILE: `sources/virtualization-containers/qemu/target/s390x/kvm/pv.h`

- **Purpose**: Interface header for PV functionality exported from `pv.c`.
- **Important symbols/config**: `S390PVResponse` return structure (`cmd`, `rrc`, `rc`) and APIs for PV enable/disable, secure parameter/unpack/verify, dump services, and capability/info queries.
- **Dependencies**: Includes `s390-virtio-ccw.h` for machine type references.
- **Integration role**: Used by s390 machine/boot/reset paths to call PV services without embedding ioctl details.
- **Risks**: Return-code handling depends on callers correctly interpreting both ioctl rc and UV rc/rrc fields.
- **Study notes**: Pair with `pv.c` to map each declaration to command/subcommand semantics.

---

## FILE: `sources/virtualization-containers/qemu/target/s390x/kvm/stsi-topology.c`

- **Purpose**: Builds STSI 15.1.x SYSIB topology data returned to guest, including nested container hierarchy and CPU list entries.
- **Important symbols/config**
  - Core builders: `fill_container`, `fill_tle_cpu`, `stsi_topology_fill_sysib`, `setup_stsi`.
  - Topology list construction/sorting: `s390_topology_fill_list_sorted`, `s390_topology_id_cmp`.
  - Entry point: `insert_stsi_15_1_x()`.
  - Bounds guard: `SYSIB_GUARD` prevents SYSIB overrun.
- **Dependencies**
  - CPU topology metadata (`cpu-topology.h`, `s390_topology`, `current_machine->smp`).
  - Guest memory write helpers (`s390_cpu_virt_mem_write`, exception handling).
  - SCLP/STSI data structures.
- **Integration role**: Called from KVM exit handling (`KVM_EXIT_S390_STSI`) via `kvm.c` to emulate topology queries KVM does not fully serve directly.
- **Risks**
  - Correctness depends on strict PoP ordering/comparison logic and accurate grouping.
  - Overrun is handled by CC=3 fallback; malformed topology inputs could degrade guest-visible topology info.
- **Study notes**
  - Understand comparison order in `s390_topology_id_cmp`; it controls grouping and guest-visible ordering.
  - Verify `mnest/mag` calculations against machine SMP fields.

---

## FILE: `sources/virtualization-containers/qemu/target/s390x/kvm/stubs.c`

- **Purpose**: Non-KVM fallback implementations for s390 KVM/PV APIs when `CONFIG_KVM` is disabled.
- **Important symbols/config**
  - Safe no-ops/neutral returns for PV query/dump and simple checks.
  - `g_assert_not_reached()` for APIs that should never be called without KVM.
- **Dependencies**: Same headers/APIs as real implementation to satisfy linkage.
- **Integration role**: Keeps build and symbol resolution stable across KVM-disabled targets while surfacing misuse early.
- **Risks**
  - If call paths incorrectly reach KVM-only APIs in non-KVM mode, assertions will abort.
  - Mixed “return 0” vs “assert” behavior requires callers to respect mode contracts.
- **Study notes**: Useful for identifying which operations are expected to be guarded by higher-level `kvm_enabled()` checks.

---

## FILE: `sources/virtualization-containers/qemu/target/s390x/kvm/trace-events`

- **Purpose**: Declares tracepoints for s390 KVM module diagnostics.
- **Important symbols/config**
  - CMMA enable/clear, CPU state set failure, ioeventfd assignment.
  - Breakpoint mode, unhandled privileged instruction/diag, instruction/intercept tracing, MSI route fixup.
- **Dependencies**: QEMU tracing framework (`docs/devel/tracing.rst` syntax).
- **Integration role**: Observability hooks used in `kvm.c` for runtime debugging and behavior verification.
- **Risks**: Limited trace coverage for fatal paths; missing tracepoints can hinder root-cause analysis.
- **Study notes**: Enable these traces when debugging intercept loops, instruction emulation gaps, or IRQ routing issues.

---

## FILE: `sources/virtualization-containers/qemu/target/s390x/kvm/trace.h`

- **Purpose**: Includes generated trace header for this target/module.
- **Important symbols/config**: `#include "trace/trace-target_s390x_kvm.h"`.
- **Dependencies**: Build-time trace generation from `trace-events`.
- **Integration role**: Connects C code trace macro calls to generated backend.
- **Risks**: Build/config issues in trace generation would break instrumentation compile path.
- **Study notes**: Minimal file; main value is confirming module-specific trace namespace wiring.

