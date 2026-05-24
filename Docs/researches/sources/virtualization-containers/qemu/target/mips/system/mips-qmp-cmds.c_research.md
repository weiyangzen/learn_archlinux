# Research: sources/virtualization-containers/qemu/target/mips/system/mips-qmp-cmds.c

Source group: `group-036735-d50862d1ed1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/mips/system/addr.c`
**Purpose**
Implements fixed virtual/physical address conversions for classic MIPS unmapped segments (`kseg0`, `kseg1`).

**Important symbols/config**
- `cpu_mips_kseg0_to_phys`, `cpu_mips_kseg1_to_phys`: mask VA with `0x1fffffff` (512MB window).
- `cpu_mips_phys_to_kseg0`: sign-extends into kseg0 via `addr | ~0x7fffffff`.
- `cpu_mips_phys_to_kseg1`: forces kseg1 base with `0xffffffffa0000000`.

**Dependencies**
- `cpu.h` for target types/prototypes; no dynamic state use (`opaque` unused).

**Integration role**
Used as low-level helpers for direct-mapped segment translation paths, likely wiring into CPU memory access/debug helpers outside this file.

**Risks**
- Hard-coded constants assume canonical MIPS segment layout; misuse on non-matching variants would mis-translate.
- `opaque` ignored, so no per-CPU customization.

**Study notes**
Very small, deterministic bit-manipulation layer; good anchor for validating kseg mapping behavior.

---

## `sources/virtualization-containers/qemu/target/mips/system/cp0.c`
**Purpose**
Handles writes/synchronization for key CP0 control registers (`Status`, `Cause`) and propagates side effects (hflags, timer count stop/start, SW IRQ lines).

**Important symbols/config**
- `sync_c0_status`: mirrors `CP0_Status` fields (CU/MX/KSU/ASID) into current/selected TC `CP0_TCStatus`; calls `compute_hflags`.
- `cpu_mips_store_status`:
  - Applies writable mask `CP0_Status_rw_bitmask`.
  - MIPSr6-specific constraints on `KSU`, `SR/NMI`, and (MIPS64) `KX/SX/UX` dependency chain.
  - Flushes TLB when 64-bit segment access is disabled.
  - Sync path differs for MT ASE (`ase_mt_available`).
- `cpu_mips_store_cause`:
  - Writable mask includes software interrupt bits and optional `DC`.
  - `DC` toggles count timer run state (`cpu_mips_stop_count`/`start_count`).
  - Updates software IRQ0/1 via `cpu_mips_soft_irq`.

**Dependencies**
- `internal.h`, `exec/cputlb.h`.
- External helpers: `compute_hflags`, `tlb_flush`, `ase_mt_available`, timer/IRQ helpers.

**Integration role**
Central CP0 write-side policy point: enforces architectural rules and keeps execution/memory/interrupt subsystems coherent after privileged register changes.

**Risks**
- Bitmask/field coupling is fragile; incorrect mask evolution can silently break privilege mode semantics.
- Side effects are distributed (TLB, hflags, timer, IRQ), so ordering/regression risk is high.

**Study notes**
This file is core for “register write has architectural consequences”; trace from guest `mtc0` to these handlers.

---

## `sources/virtualization-containers/qemu/target/mips/system/cp0_timer.c`
**Purpose**
Implements MIPS R4K CP0 Count/Compare timer model and interrupt signaling.

**Important symbols/config**
- `cpu_mips_get_count_val`: derives logical Count from base offset + virtual clock ticks.
- `cpu_mips_timer_update`: computes next expiry from `Compare - Count`; clamps zero delta to `UINT32_MAX`.
- `cpu_mips_timer_expire`: re-arms timer, sets `Cause.TI` (R2+), raises IRQ selected by `CP0_IntCtl.IPTI`.
- Public mutators:
  - `cpu_mips_get_count`
  - `cpu_mips_store_count`
  - `cpu_mips_store_compare`
  - `cpu_mips_start_count` / `cpu_mips_stop_count`
- `cpu_mips_clock_init`: allocates virtual clock timer callback.

**Dependencies**
- QEMU timer API (`qemu_clock_get_ns`, `timer_mod`, `timer_new_ns`), clock conversion helpers, `qemu_irq_raise/lower`.
- `internal.h` for CPU/env structures and constants.

**Integration role**
Bridges CP0 register state with QEMU virtual time and interrupt controller path.

**Risks**
- Count base-offset arithmetic is subtle; wrong offset handling causes drift/jumps.
- Expiry race handling (`timer_pending` + `timer_expired`) is correctness-critical for missed interrupts.
- Behavior depends on `CP0_Cause.DC`; inconsistent toggling elsewhere impacts timer semantics.

**Study notes**
Key invariant: `CP0_Count` stores either frozen value (`DC=1`) or offset baseline (`DC=0`).

---

## `sources/virtualization-containers/qemu/target/mips/system/machine.c`
**Purpose**
Defines migration VMState serialization/deserialization for MIPS CPU state, including FPU, TCs, TLB, CP0 registers, timer subsection, and Octeon-specific state.

**Important symbols/config**
- `cpu_post_load`: restores derived runtime state (`restore_fp_status`, `compute_hflags`, `restore_pamask`).
- Custom VMState info:
  - `vmstate_info_fpr` (`get_fpr`/`put_fpr`) stores full MSA-width register content.
  - `vmstate_info_tlb` (`get_tlb`/`put_tlb`) packs/unpacks TLB flags and VPN width by target bits.
- Major descriptors:
  - `vmstate_fpu`, `vmstate_tc`, `vmstate_mvp`, `vmstate_tlb`
  - top-level `vmstate_mips_cpu` (`version_id=21`, `minimum_version_id=21`)
  - conditional subsections: timer (`mips_timer_needed`), octeon multiplier (`mips_octeon_needed`).

**Dependencies**
- Migration framework (`migration/cpu.h`, `migration/qemu-file-types.h`), timer API, CPU/FPU helpers.

**Integration role**
Authoritative compatibility contract for live migration/savevm of MIPS targets; preserves old layout via `VMSTATE_UNUSED` placeholders.

**Risks**
- Any field order/type/version mismatch can break migration compatibility.
- Manual TLB flag packing is error-prone.
- Post-load restoration must stay aligned with runtime-derived state expectations.

**Study notes**
Treat this as ABI surface: changes require explicit versioning and compatibility review.

---

## `sources/virtualization-containers/qemu/target/mips/system/meson.build`
**Purpose**
Registers MIPS system target source files into Meson build set `mips_system_ss`.

**Important symbols/config**
- Includes: `addr.c`, `cp0.c`, `cp0_timer.c`, `machine.c`, `mips-qmp-cmds.c`, `physaddr.c`.

**Dependencies**
- Meson `files()` and `mips_system_ss.add()` build graph.

**Integration role**
Build-time composition point for this subsystem.

**Risks**
- Missing/extra entries directly affect link/build completeness.
- Ordering generally not semantic here, but stale file list causes build regressions.

**Study notes**
Use as quick inventory of “system/” MIPS components.

---

## `sources/virtualization-containers/qemu/target/mips/system/mips-qmp-cmds.c`
**Purpose**
Implements MIPS target QMP handlers for CPU model queries.

**Important symbols/config**
- `qmp_query_cpu_model_expansion`: explicitly unsupported, returns error.
- `qmp_query_cpu_definitions`: enumerates target CPU classes and emits `CpuDefinitionInfoList`.
- Helper `mips_cpu_add_definition`: maps class typename to model name and prepends list entry.

**Dependencies**
- QAPI command interface, object model (`object_class_get_list`), GLib list/memory helpers.

**Integration role**
Exposes monitor/QMP introspection for available MIPS CPU models; no expansion support unlike some targets.

**Risks**
- List prepending may reverse enumeration order (usually acceptable but observable).
- Expansion unsupported may limit management tooling parity.

**Study notes**
Small management-plane glue; useful for tooling capability checks.

---

## `sources/virtualization-containers/qemu/target/mips/system/physaddr.c`
**Purpose**
Implements MIPS virtual-to-physical translation logic across segmented address spaces, EVA segment controls, and TLB/unmapped paths; includes debug physical lookup.

**Important symbols/config**
- `is_seg_am_mapped(am, eu, mmu_idx)`: decodes segment access mode matrix; can return mapped/unmapped or `TLBRET_BADADDR`.
- `get_seg_physical_address`: dispatches to TLB map or direct-mapped physical calculation with full RWX perms.
- `get_segctl_physical_address`: extracts `AM/EU/PA` from `SegCtl` fields.
- `get_physical_address`:
  - Primary dispatcher by VA range (`useg/xuseg/xsseg/xkphys/xkseg/kseg0..3`).
  - Enforces mode/bit checks (`KX/SX/UX`, `SEGMask`, `PAMask`).
  - Uses `CP0_SegCtl*` and optional XR/XAM behavior for xkphys EVA modes.
- `mips_cpu_get_phys_addr_debug`: debug translation wrapper.

**Dependencies**
- CPU/MMU internals (`cpu.h`, `../internal.h`), page protection flags, TLB backend callback `env->tlb->map_address`.

**Integration role**
Core MMU translation engine for system emulation and debug memory access.

**Risks**
- Highly architecture-specific branching; easy to introduce privilege/segment correctness bugs.
- Bitfield logic around `SegCtl`/XR/XAM and mode flags is dense and brittle.
- Unmapped path grants RWX by default; correctness depends on segment semantics.

**Study notes**
Critical file for MMU behavior validation; pair with CP0 status/segment register write paths when debugging address faults.

