# Research: sources/virtualization-containers/qemu/target/arm/hvf/hvf_sme_stubs.h

Source group: `group-036683-5e9195aaae82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/target/arm/hvf/hvf.c`

- **Purpose**: Main ARM64 HVF backend for QEMU on Apple Silicon. It owns VM/vCPU lifecycle, register synchronization, trap/exception handling, PSCI handling, timer behavior during WFI, migration timer state, and guest-debug integration.
- **Important symbols/configuration**:
  - Register mapping tables: `hvf_reg_match`, `hvf_fpreg_match`, SME tables `hvf_sme2_zreg_match`/`hvf_sme2_preg_match`.
  - Sysreg encoding/conversion: `SYSREG(...)`, `KVMID_TO_HVF`, `HVF_TO_KVMID`, `hvf_reg2cp_reg`.
  - Generated sysreg inventory: `hvf_sreg_list`, `hvf_sreg_list_sme2` from `sysreg.c.inc`.
  - State sync core: `hvf_arch_get_registers()`, `hvf_arch_put_registers()`, `flush_cpu_state()`.
  - Trap/emulation core: `hvf_sysreg_read()`, `hvf_sysreg_write()`, `hvf_handle_exception()`, `hvf_handle_vmexit()`, `hvf_arch_vcpu_exec()`.
  - Host capability probing: `hvf_arm_get_host_cpu_features()`, IPA clamp helpers, EL2/nested-virt and SME2 gating via `__builtin_available`.
  - Migration/timer: `vmstate_hvf_vtimer`, `hvf_vm_state_change()`, `hvf_arm_wfi_timer()`, `hvf_sync_vtimer()`.
- **Dependencies**:
  - QEMU ARM internals (`CPUARMState`, cpreg infra, PMU helpers, timers, migration, IRQ, address space/MMIO).
  - Hypervisor.framework (`hv_vcpu_*`, `hv_vm_*`, `hv_gic_*`, feature/sysreg APIs).
  - macOS timing (`mach_absolute_time`).
- **Integration role**: Platform-specific implementation behind QEMU’s HVF accelerator hooks for ARM; bridges HVF run loop exits into QEMU exception/MMIO/timer/debug semantics.
- **Risks**:
  - Heavy `assert_hvf_ok` usage can hard-abort on host API failures.
  - Many traps/sysregs have partial emulation; unknown cases raise UDEF, and some paths still have `TODO`/`assert` assumptions (`ISV`, `S1PTW`).
  - PMU emulation is intentionally minimal (`pmu_event_supported()` always false), so guest PMU behavior is limited.
  - Debug register handling has dual views (guest vs gdbstub); ordering mistakes can desync.
  - SME migration path relies on `SVCR` being inserted at the end of `cpreg_indexes`.
- **Study notes**:
  - Start from `hvf_arch_vcpu_exec()` and `hvf_handle_exception()` for control flow.
  - Cross-read with `sysreg.c.inc` to understand what is synced vs emulated.
  - Tracepoints in `trace-events` are key for diagnosing unhandled exits/sysreg accesses.

## FILE: `sources/virtualization-containers/qemu/target/arm/hvf/hvf_sme_stubs.h`

- **Purpose**: Compatibility stub header for builds where system HVF headers do not expose SME2 APIs/types.
- **Important symbols/configuration**:
  - `hvf_arm_sme2_supported()` hardwired to `false`.
  - Stub SME API entry points (`hv_vcpu_get/set_sme_*`, `hv_sme_config_get_max_svl_bytes`) all `g_assert_not_reached()`.
  - Fallback type definitions (`hv_sme_zt0_uchar64_t` as `uint8_t[64]`, register enums).
- **Dependencies**: GLib assertions and basic integer/bool types.
- **Integration role**: Lets ARM HVF code compile across older macOS SDKs/non-macOS header environments while ensuring unsupported SME paths are not used.
- **Risks**:
  - Any accidental runtime call into stubbed SME functions aborts immediately.
  - Enum numeric values are placeholder-compatible for compile-time only; not for real runtime HVF SME interaction.
- **Study notes**: Verify all SME call sites are guarded by both runtime capability checks and availability checks (as done in `hvf.c`).

## FILE: `sources/virtualization-containers/qemu/target/arm/hvf/meson.build`

- **Purpose**: Build wiring for ARM HVF backend.
- **Important symbols/configuration**: Adds `hvf.c` to `arm_system_ss` only when both `hvf` and `CONFIG_HVF` are enabled.
- **Dependencies**: Meson target/source-set config.
- **Integration role**: Compile-time gate for including this backend in target/arm system build.
- **Risks**: Minimal; if conditions are wrong, backend silently won’t build.
- **Study notes**: Single-file entry means most ARM HVF behavior is centralized in `hvf.c`.

## FILE: `sources/virtualization-containers/qemu/target/arm/hvf/sysreg.c.inc`

- **Purpose**: Macro-driven canonical list of HVF sysregs and their ARM encoding tuples; reused under different macro definitions for compile-time validation and runtime list construction.
- **Important symbols/configuration**:
  - `DEF_SYSREG`, `DEF_SYSREG_EL2`, `DEF_SYSREG_VGIC`, `DEF_SYSREG_VGIC_EL2`, `DEF_SYSREG_15_02`.
  - Conditional blocks (`SYNC_NO_RAW_REGS`, `SYNC_NO_MMFR0`) and macOS-15.2 SME2 entries.
  - Explicitly blocked counter/vtimer-related VGIC entries noted in comments.
- **Dependencies**: Included from `hvf.c` with different macro meanings.
- **Integration role**: Source of truth for which sysregs are synchronized and how flags (`vgic`, `el2`) are tagged.
- **Risks**:
  - Duplication/maintenance errors in this list directly affect migration/state sync coverage.
  - Conditional list divergence can create subtle host/config-dependent register behavior.
- **Study notes**: Any new HVF sysreg support should be added here first, then validated against trap handlers and cpreg sync logic.

## FILE: `sources/virtualization-containers/qemu/target/arm/hvf/trace-events`

- **Purpose**: Declares tracepoints for HVF ARM backend diagnostics.
- **Important symbols/configuration**: Events cover sysreg read/write (handled/unhandled), IRQ/FIQ injection, aborts, PSCI calls, HVC/SMC unknowns, VM exits, illegal guest state, and vCPU kick.
- **Dependencies**: QEMU trace generation pipeline and `PRIx64` format support.
- **Integration role**: Observability surface for runtime behavior in `hvf.c`.
- **Risks**: No direct functional risk; trace enablement can add runtime overhead.
- **Study notes**: `hvf_unhandled_sysreg_*`, `hvf_exit`, and abort traces are most useful when extending trap/sysreg support.

## FILE: `sources/virtualization-containers/qemu/target/arm/hvf/trace.h`

- **Purpose**: Thin include wrapper for generated trace header.
- **Important symbols/configuration**: `#include "trace/trace-target_arm_hvf.h"`.
- **Dependencies**: Generated trace header from QEMU build system.
- **Integration role**: Binds `trace_hvf_*` calls in `hvf.c` to generated trace functions/macros.
- **Risks**: Build-time dependency on trace generation; otherwise trivial.
- **Study notes**: Keep include path aligned with target name if directory naming changes.

