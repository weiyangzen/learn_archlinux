# Research: sources/virtualization-containers/qemu/target/loongarch/kvm/kvm_loongarch.h

Source group: `group-036726-bbe147652dc9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/loongarch/kvm/kvm.c`

**Purpose**
- LoongArch-specific KVM backend glue for QEMU vCPU lifecycle: init, feature negotiation, register/state sync, VM run/exit handling, debug breakpoints, and interrupt/IRQ routing hooks.

**Important symbols/configuration**
- Global state:
  - `cap_has_mp_state`: cached `KVM_CAP_MP_STATE` support.
  - `brk_insn`: host-provided software breakpoint instruction (`KVM_REG_LOONGARCH_DEBUG_INST`).
  - `kvm_arch_required_capabilities[]`: currently empty (`KVM_CAP_LAST_INFO` sentinel only).
- Core state sync:
  - `kvm_arch_get_registers()` / `kvm_arch_put_registers()` orchestrate core regs, CPUCFG, CSR, FPU, LBT, pv features, steal-time, MP state.
  - CSR transfer is explicit and long-form; `TCFG` intentionally written last to avoid early timer enable.
- Feature detection/enablement:
  - `kvm_feature_supported()` checks new VM feature attrs first, with fallback CPUCFG2 probing for LSX/LASX.
  - `kvm_cpu_check_*` functions gate `lsx`, `lasx`, `lbt`, `pmu`, `ptw`, `kvm-pv-ipi`, `kvm-steal-time`.
  - QOM bool properties added in `kvm_loongarch_cpu_post_init()` for user control.
- Runtime integration:
  - `kvm_loongarch_vm_stage_change()` saves/restores `KVM_REG_LOONGARCH_COUNTER` on run-state transitions.
  - `kvm_arch_handle_exit()` handles LoongArch IOCSR MMIO-style exits and debug exits.
  - `kvm_loongarch_set_interrupt()` injects/withdraws IRQ via signed `KVM_INTERRUPT`.
- IRQ routing:
  - `kvm_loongarch_init_irq_routing()` enables async interrupts and preinstalls pin routes when GSI routing exists.

**Dependencies**
- Linux KVM UAPI (`<linux/kvm.h>`, LoongArch KVM attrs/regs).
- QEMU KVM core APIs (`kvm_vcpu_ioctl`, `kvm_vm_ioctl`, `kvm_get_one_reg`, `kvm_set_one_reg`).
- LoongArch CPU/env structures (`CPULoongArchState`, `LoongArchCPU`) and CPUCFG/CSR bitfield helpers.
- QEMU machine/object/property/runstate/address-space subsystems.

**Integration role**
- Architecture implementation of generic KVM hooks (`kvm_arch_*`) for LoongArch target.
- Bridges user-visible CPU options to host capability checks and concrete KVM register programming.
- Connects KVM exit reasons to QEMU memory/address-space emulation for IOCSR.

**Risks / sharp edges**
- `static int once` in `kvm_arch_put_registers()` is process-global, not per-vCPU/VM; can suppress pv-feature programming after first call.
- Heavy `ret |= ...` aggregation can blur first failing operation and may return nonstandard combined negatives.
- Hardcoded CPUCFG range (`0..20`) and default PMU event count (`4`) may age poorly as kernel interfaces evolve.
- `kvm_arch_msi_data_to_gsi()` calls `abort()`; unsafe if unexpected call paths reach it.
- Multiple arch hooks are stubs/no-ops; behavior depends on higher layers never requiring missing functionality (e.g., HW breakpoints).

**Study notes**
- Trace full migration/reset path focusing on ordering constraints (`CPUID` full-state only, timer last, steal-time only full-state).
- Compare feature attr probing with current kernel LoongArch KVM ABI for compatibility assumptions.
- Verify callsites for MSI/hw-breakpoint stubs to confirm dead-path status.

---

## `sources/virtualization-containers/qemu/target/loongarch/kvm/kvm_loongarch.h`

**Purpose**
- Small public arch header exposing LoongArch KVM-specific entry points used by nearby target code.

**Important symbols/configuration**
- Declares:
  - `kvm_loongarch_cpu_post_init`
  - `kvm_loongarch_init_irq_routing`
  - `kvm_loongarch_set_interrupt`
  - `kvm_arch_reset_vcpu`

**Dependencies**
- Depends on prior visibility of `LoongArchCPU` and `CPUState` types from included target headers elsewhere.

**Integration role**
- Interface boundary between `kvm.c` implementation and other LoongArch target modules.

**Risks / study notes**
- Minimal surface, but header hygiene relies on include order (no forward declarations here).

---

## `sources/virtualization-containers/qemu/target/loongarch/kvm/meson.build`

**Purpose**
- Build wiring for LoongArch KVM source compilation.

**Important symbols/configuration**
- `loongarch_ss.add(when: 'CONFIG_KVM', if_true: files('kvm.c'))`
  - Compiles `kvm.c` only when KVM support is enabled.

**Dependencies**
- Meson target source set `loongarch_ss` and global config symbol `CONFIG_KVM`.

**Integration role**
- Ensures LoongArch KVM backend is conditionally linked into the target build.

**Risks / study notes**
- Single-line gate is straightforward; missing or mis-set `CONFIG_KVM` cleanly excludes the backend.

