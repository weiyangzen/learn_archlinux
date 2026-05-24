# Research: sources/virtualization-containers/qemu/target/arm/tcg/mte_helper.h

Source group: `group-036688-db4331bc590d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/arm/tcg/m_helper.c`

- **Purpose:** Core TCG helper implementation for ARM M-profile behavior, especially v7M/v8M exception model, secure/non-secure transitions, special-register access (`MRS/MSR`), stack push/pop on exception entry/exit, lazy FP state handling, and TT/NSC-related semantics.
- **Important symbols/configuration:**
  - Compile-time split: `#ifdef CONFIG_USER_ONLY` provides reduced stubs/RAZ behavior; non-user build has full NVIC/MMU/stacking logic.
  - Register helpers: `HELPER(v7m_mrs)`, `HELPER(v7m_msr)`, `v7m_msr_xpsr`, `v7m_mrs_xpsr`, `arm_v7m_mrs_control`.
  - Exception machinery: `arm_v7m_cpu_do_interrupt`, `v7m_push_stack`, `v7m_exception_taken`, `do_v7m_exception_exit`, `do_v7m_function_return`.
  - Security/stack-bank transitions: `switch_v7m_security_state`, `write_v7m_exception`, `write_v7m_control_spsel*`, `arm_v7m_get_sp_ptr`.
  - Fault-aware stack accesses: `v7m_stack_write`, `v7m_stack_read` with `StackingMode` (`STACK_NORMAL`, `STACK_IGNFAULTS`, `STACK_LAZYFP`).
  - FP lazy preservation paths: `HELPER(v7m_preserve_fp_state)`, `HELPER(v7m_vlstm)`, `HELPER(v7m_vlldm)`, `v7m_update_fpccr`.
  - v8M security callable handling: `v7m_handle_execute_nsc`, `v7m_read_half_insn`, `v7m_read_sg_stack_word`.
- **Dependencies:** Tight coupling to NVIC (`armv7m_nvic_*`), MMU translation (`get_phys_addr`), memory access backends (`address_space_*`, `cpu_ldl_mmu/cpu_stl_mmu`), feature gating (`arm_feature`, `cpu_isar_feature`), and QEMU exception/logging/plugin hooks.
- **Integration role:** This is the behavioral bridge between translated M-profile instructions and architectural side effects; translator emits helper calls, and this file enforces architectural priority/targeting rules for faults, tail-chaining, secure state, FP context, and special register access.
- **Risks/hotspots:**
  - Very stateful, with recursive derived-exception paths (`v7m_exception_taken` re-entry) and many security-dependent branches.
  - `arm_v7m_get_sp_ptr` returns pointers that can become invalid after SP/security changes; call ordering is critical.
  - Fault targeting (Secure vs Non-secure) is subtle and easy to regress (e.g., `SFSR/CFSR/HFSR` updates and pending-exception APIs differ by path).
  - Behavior intentionally encodes IMPDEF choices; changes can diverge from expected guest/RTOS behavior.
- **Study notes:** Read in flow order: `arm_v7m_cpu_do_interrupt` -> `v7m_push_stack` -> `v7m_exception_taken` -> `do_v7m_exception_exit`; separately map FP lazy stack lifecycle and NSC/SG path for v8M security.

## `sources/virtualization-containers/qemu/target/arm/tcg/meson.build`

- **Purpose:** Build wiring for ARM TCG decode generation and source-set composition across AArch32/AArch64, user/system emulation, and feature-specific files.
- **Important symbols/configuration:**
  - Decodetree generation groups: `gen_a64`, `vfp_d`, `neon_d`, `mve_d`, `m_nocp_d`, `translate32_d`.
  - Feature switches: `TARGET_AARCH64`, `CONFIG_ARM_V7M`.
  - Source sets: `arm_ss`, `arm_common_ss`, `arm_common_system_ss`, `arm_user_ss`, `arm_stubs_ss`.
  - `m_helper.c` is included in both `arm_common_system_ss` and `arm_user_ss`.
- **Dependencies:** Meson + `decodetree.process(...)`; generated decode artifacts feed translator files (`translate*.c`) and helper layers.
- **Integration role:** Defines which helper/translator implementations exist in each build mode, so correctness of architecture behavior is partly a build-graph concern.
- **Risks/hotspots:** Misplacing files across user/system sets can produce missing symbols or wrong runtime semantics; decodetree option mismatches can silently desync decode vs translator expectations.
- **Study notes:** Cross-check each `.decode` file with corresponding `translate-*.c` inclusion and target guards.

## `sources/virtualization-containers/qemu/target/arm/tcg/mte_helper.c`

- **Purpose:** Implements AArch64 FEAT_MTE runtime helpers for tag generation, tag load/store instructions, tag-checked access validation, fault delivery policy (sync/async), and bulk/tag-probe helpers for DC ZVA and MOPS.
- **Important symbols/configuration:**
  - Tag-memory resolution: `allocation_tag_mem_probe` (key API), `allocation_tag_mem`.
  - Instruction helpers: `HELPER(irg)`, `HELPER(addsubg)`, `HELPER(ldg)`, `HELPER(stg/st2g/ldgm/stgm/stzgm_tags)`, `HELPER(mte_check)`, `HELPER(mte_check_zva)`.
  - Tag nibble ops: `load_tag1`, `store_tag1`, `store_tag1_parallel`.
  - Check/fault pipeline: `mte_probe_int` -> `mte_check`/`mte_probe` -> `mte_check_fail` -> `mte_sync_check_fail` or `mte_async_check_fail`.
  - Compare kernels: `checkN`, `checkNrev`.
  - User vs system split inside tag-memory probing (`CONFIG_USER_ONLY`) with different page/TLB/watchpoint behavior.
- **Dependencies:** MMU/TLB probing (`probe_access_full`), page flags/protection, address spaces and memory regions, atomic ops (`qatomic_*`), syndrome/exception helpers, guest randomness (`qemu_guest_getrandom`), and TCG load/store plumbing.
- **Integration role:** Central runtime contract for MTE-enabled translated memory ops; translator emits descriptors (`MTEDESC` fields) and these helpers enforce architectural tag semantics and exception prioritization.
- **Risks/hotspots:**
  - Correct priority ordering among alignment faults, translation faults, watchpoints, and tag-check faults is delicate.
  - Several paths intentionally treat missing tag storage as unchecked access (`NULL` tag mem), which is architecturally acceptable but can mask board/OS misconfiguration.
  - Performance TODOs for large FEAT_MOPS regions (`checkN/checkNrev` not optimized for expected sizes).
  - Concurrency correctness depends on using parallel-safe stores where required.
- **Study notes:** Start with `allocation_tag_mem_probe` semantics, then `mte_probe_int` descriptor decoding (`MIDX`, `WRITE`, `SIZEM1`, TBI/TCMA), then fault policy from `SCTLR_ELx.TCF*`.

## `sources/virtualization-containers/qemu/target/arm/tcg/mte_helper.h`

- **Purpose:** Public helper header defining tag-memory probe API and nibble tag load/store primitives.
- **Important symbols/configuration:**
  - `allocation_tag_mem_probe(...)` documents three operational modes: pure probe, no-fault-expected probe, and trapping non-probe.
  - Explicit tag-memory packing model: 2 tags per byte, little-endian nibble layout keyed by `LOG2_TAG_GRANULE`.
  - Declarations for `load_tag1` and `store_tag1`.
- **Dependencies:** `CPUARMState`, `MMUAccessType`, and MTE constants/types from ARM target code.
- **Integration role:** Shared contract between MTE helper implementation and other ARM TCG components; comments encode important exception-priority expectations.
- **Risks/hotspots:** API misuse around `(probe, ra)` combinations can break exception behavior; semantics rely on callers respecting mode contracts.
- **Study notes:** Treat comment block as normative behavior spec when reviewing call sites.

## `sources/virtualization-containers/qemu/target/arm/tcg/mve.decode`

- **Purpose:** Declarative decodetree specification for ARM M-profile Vector Extension (MVE/Helium) instruction encodings.
- **Important symbols/configuration:**
  - Field extractors (`%qd`, `%qm`, `%qn`, size/immediate transforms).
  - Argument bundles (`&...`) and decode formats (`@...`) reused across many opcodes.
  - Large opcode table covering vector loads/stores, scatter/gather, arithmetic, saturating/rounding shifts, FP/scalar/vector compare, conversion, predicate-related ops, and overlap groups.
  - Uses overlap groups `{ ... }` and alternatives `[ ... ]` to resolve encoding collisions and architecture-specific aliases.
- **Dependencies:** Consumed by `scripts/decodetree.py`; generated decoder is used by MVE translation code (`translate-mve.c` in build graph).
- **Integration role:** Front-door mapping from binary instruction bits to translator dispatch records; correctness here directly determines decode legality and operand wiring.
- **Risks/hotspots:**
  - Operand-order reversals and special size-bit encodings (documented in comments) are easy sources of silent misdecode.
  - Overlapping encodings rely on ordering/group structure; refactors can accidentally change precedence.
  - Some semantic constraints are deferred to translator (`trans_` functions), so decode acceptance may be broader than final legality.
- **Study notes:** Validate tricky families first: shift-immediate forms, SG/NSC-adjacent memory formats, FP scalar/vector mixed encodings, and overlap blocks where one pattern intentionally steals from another.

