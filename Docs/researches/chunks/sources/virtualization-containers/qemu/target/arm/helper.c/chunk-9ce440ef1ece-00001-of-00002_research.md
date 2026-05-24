### `sources/virtualization-containers/qemu/target/arm/helper.c` (chunk `9ce440ef1ece-00001-of-00002`)

**Purpose**
- Implements a large portion of ARM system-register (cpreg/sysreg) behavior in QEMU: register definitions, access control, read/write side effects, reset behavior, and feature-gated registration.
- Bridges architectural state (`CPUARMState`) with runtime effects (TLB flushes, timer IRQ updates, trap routing to EL1/EL2/EL3).

**Important symbols and configuration**
- Core raw cpreg helpers: `raw_read`, `raw_write`, `read_raw_cp_reg`, `write_raw_cp_reg`, `raw_accessors_invalid`.
- Migration/state sync helpers: `write_cpustate_to_list`, `write_list_to_cpustate`, `arm_init_cpreg_list`.
- Access-control callbacks (trap/undef logic): `access_tvm_trvm`, `access_tsw`, `access_tacr`, `access_tid*`, `access_nv1*`, `access_exlock_*`, `access_mte`, etc.
- High-impact write handlers: `scr_write`, `do_hcr_write`, `sctlr_write`, `vmsa_*write`, `mdcr_el2_write`, `mdcr_el3_write`, timer writes (`gt_*write`).
- Generic timer subsystem: `gt_*` functions and `generic_timer_cp_reginfo` (+ ECV/CNTPOFF variants), IRQ routing via GICv5 PPIs and external IRQ lines.
- Large `ARMCPRegInfo` tables (`*_cp_reginfo`) define register encodings, access level, callbacks, and feature-specific variants.
- Compile-time splits: `#ifndef CONFIG_USER_ONLY` (system emulation) vs user-mode behavior; `#ifdef CONFIG_TCG` for TCG-only logic.

**Dependencies**
- CPU/core internals: `cpu.h`, `internals.h`, `cpregs.h`, `cpu-features.h`.
- Execution/memory/TLB: `exec/cputlb.h`, `exec/translation-block.h`, page protection and mmap lock helpers.
- Virtualization/timers: `target/arm/gtimer.h`, `system/cpu-timers.h`, `system/kvm.h`, `system/tcg.h`, `hw/core/irq.h`.
- Feature checks and bitfield macros are pervasive (`cpu_isar_feature`, `FIELD_EX64`, `extract*`, `deposit*`).

**Integration role**
- Central registration path: `register_cp_regs_for_features(ARMCPU *cpu)` assembles register sets according to CPU feature flags (v6/v7/v8, EL2/EL3, RME/MTE/SVE/SME, etc.).
- Access callbacks enforce architectural trap priority and virtualization semantics before generic sysreg execution.
- Write callbacks synchronize architectural model with emulator internals (TLB/cache model, PMU run-state, timer scheduling, interrupt signaling).

**Risks / correctness hot spots**
- Trap-priority complexity: many access functions compose multiple conditions (EL, secure state, HCR/SCR/CPTR bits); wrong ordering can break guest-visible behavior.
- Raw vs side-effectful access paths: migration/state-sync correctness depends on proper `raw_*fn` coverage and `ARM_CP_NO_RAW` usage.
- TLB flush conditions are subtle (ASID fields, stage-2 VMID changes, security-state transitions, TCR2 A2 toggles); missed flushes can cause stale translations.
- Timer offset rules (`CNTVOFF`, `CNTPOFF`, ECV, E2H/TGE) are nuanced and split between direct/indirect views; easy place for virtualization regressions.
- User-only vs system-mode divergence means fixes must be checked in both code paths.

**Study notes**
- Start with data model: `ARMCPRegInfo` fields (`access`, `type`, `fieldoffset`, `readfn/writefn/raw_*`, `accessfn`).
- Then trace one end-to-end register (for example `CNTV_*` or `HCR_EL2`) from reginfo entry -> accessfn -> writefn -> side effects.
- Keep ARM ARM trap-priority rules nearby when reviewing callback interactions.
- This chunk ends mid-function (`register_cp_regs_for_features`), so final registration coverage and some late reg blocks are in chunk 2.
