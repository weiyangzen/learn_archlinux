# Research: sources/virtualization-containers/qemu/target/arm/whpx/meson.build

Source group: `group-036696-2d4e608dfc1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/target/arm/whpx/meson.build`
- Purpose: build wiring for ARM WHPX backend.
- Key config: `CONFIG_WHPX` controls whether real backend (`whpx-all.c`) is compiled into `arm_system_ss`.
- Fallback path: when WHPX is not enabled, `whpx-stub.c` is added to `arm_common_system_ss` via `if_false`, so symbol references still resolve.
- Integration role: this file is the compile-time switch between functional ARM-on-WHPX acceleration and a hard-fail stub implementation.
- Risk: wrong `CONFIG_WHPX` plumbing can silently select stubs and only fail later at runtime when stubbed functions are called.

### `sources/virtualization-containers/qemu/target/arm/whpx/whpx-all.c`
- Purpose: full ARM64 WHPX accelerator implementation for QEMU: vCPU lifecycle, register synchronization, VM exit handling, host-feature probing, and partition setup.
- Important symbols/config:
  - `ARMHostCPUFeatures` + `arm_host_cpu_features`: cached host ISA/feature/MIDR data for `-cpu host` style initialization.
  - `whpx_reg_match`, `whpx_fpreg_match`, `whpx_sreg_match`: central mapping tables between WHPX register IDs and QEMU ARM CPU state/cpreg keys.
  - `whpx_vcpu_run()`: main run loop; handles MMIO exits, cancel/interrupt, Arm reset exits, panic paths, and PC advance after data-abort MMIO.
  - `whpx_get_registers()` / `whpx_set_registers()`: bidirectional state sync between WHPX VP registers and `CPUARMState`.
  - `whpx_accel_init()`: partition creation and capability validation, Arm64/GICv3 setup, optional Hyper-V synthetic feature enablement, `WHvSetupPartition`, and memory init.
- Dependencies:
  - Heavy QEMU core integration (`CPUState`, runstate/main loop, address space APIs, ARM cpreg internals, PSCI/power control, machine class PA range callbacks).
  - Windows WHPX APIs and types (`WHv*` capability/property/register calls), plus Windows registry access for MIDR.
- Integration role:
  - This is the ARM target-side backend behind generic WHPX infrastructure (`whpx_global`, `whp_dispatch`).
  - Bridges guest architectural state with WHPX execution and exit semantics.
  - Enforces current ARM WHPX constraints: kernel irqchip required, GICv3 path, no guest debug/breakpoint support.
- Risks and edge cases:
  - Multiple `assert()`/`g_assert_not_reached()` paths can terminate QEMU on unexpected host/guest states.
  - Breakpoints/debug are explicitly unsupported (`whpx_arch_supports_guest_debug() == false`), limiting tooling.
  - `whpx_read_midr()` hard-asserts on specific registry key/value (`"CP 4000"`), which is brittle if host registry schema/access differs.
  - `whpx_sreg_match` contains compile-time conditional sync behavior (`SYNC_NO_RAW_REGS`, `SYNC_NO_MMFR0`), so register coverage can vary by build flags.
  - Global-register access uses `WHV_ANY_VP`; correctness depends on WHPX global register semantics staying stable.
- Study notes:
  - MMIO path decodes syndrome fields (`DABORT_ISS`) and manually emulates load/store via QEMU address space APIs.
  - IPA/PARange handling is clamped to host-supported physical address width, then reflected into ID registers.
  - SVE/SME are masked out from exposed host features pending full save/restore and related support.

### `sources/virtualization-containers/qemu/target/arm/whpx/whpx-stub.c`
- Purpose: non-WHPX fallback symbol provider for ARM target.
- Important symbol: `whpx_arm_get_ipa_bit_size()` exists only to satisfy linkage when WHPX is disabled.
- Behavior: unconditional `g_assert_not_reached()`; this is a deliberate fail-fast stub.
- Integration role: paired with Meson `if_false` wiring so non-WHPX builds compile cleanly without functional backend code.
- Risk: any runtime path reaching this stub indicates build/config mismatch or incorrect runtime gating; process abort is expected.

