# Research: sources/virtualization-containers/qemu/target/ppc/mmu-book3s-v3.c

Source group: `group-036746-cfb4da26199f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/target/ppc/kvm.c`
- **Purpose:** Main PPC system-mode KVM backend: capability discovery, vCPU init, register sync, exit handling, debug hooks, PAPR/KVM feature plumbing, and HPT/TCE migration helpers.
- **Important symbols/config:** Global `cap_*` flags (e.g. `cap_htm`, `cap_mmu_radix`, `cap_resize_hpt`), `kvm_arch_*` entry points, `kvmppc_*` feature APIs, `CONFIG_PSERIES`/`TARGET_PPC64` conditionals, `KVM_*` ioctls.
- **Dependencies:** `linux/kvm.h`, PPC CPU/env types, spapr/hypercall paths, migration I/O (`QEMUFile`), watchdog, memory/host page helpers, KVM core (`system/kvm*.h`).
- **Integration role:** Bridges PPC CPU model/state with kernel KVM ABI; called by accel lifecycle, migration, debug/gdbstub, spapr platform code, and MMU/hash table management.
- **Risks:** Many hard-fail paths (`exit(1)`), silent best-effort writes for some ONE_REG paths (can defer failures to migration/runtime), strong dependence on host kernel capability correctness, and fallback `/proc`/DT parsing.
- **Study notes:** Read in slices: (1) capability init, (2) put/get register paths, (3) exit switch, (4) PAPR/TCE/HPT helpers, (5) host CPU type registration and security-cap parsing.

## FILE: `sources/virtualization-containers/qemu/target/ppc/kvm_ppc.h`
- **Purpose:** Public PPC KVM interface header for target/ppc.
- **Important symbols/config:** Declares `kvmppc_*` APIs under `CONFIG_KVM`; provides non-KVM inline stubs (many no-op/-1/`abort()`), and cache barrier/cache maintenance helpers (`kvmppc_eieio`, `dcbst`, `icbi`).
- **Dependencies:** `system/kvm.h`, PPC CPU types, migration/file types used by declared APIs.
- **Integration role:** Contract layer consumed by MMU, machine migration, and platform code without scattering `#ifdef CONFIG_KVM` at each callsite.
- **Risks:** Non-KVM stubs differ in behavior (`return`, `-1`, `abort()`), so misuse in non-KVM builds can crash unexpectedly.
- **Study notes:** Map each declaration to implementation in `kvm.c`; identify which are capability queries vs state-mutating ioctls.

## FILE: `sources/virtualization-containers/qemu/target/ppc/machine.c`
- **Purpose:** PPC CPU migration serialization/deserialization (`vmstate_ppc_cpu` and subsections), plus pre-save/post-load fixups.
- **Important symbols/config:** `cpu_pre_save`, `cpu_post_load`, `pvr_match`, VMState blocks (`vmstate_fpu`, `vmstate_altivec`, `vmstate_vsx`, `vmstate_tm`, `vmstate_slb`, TLB variants, compat/reservation/rtas_stopped).
- **Dependencies:** CPU SPR/MMU helpers, KVM compatibility hook (`kvmppc_pvr_workaround_required`), TCG-only reinit paths (decrementer/PMU/breakpoints).
- **Integration role:** Canonical migration format for PPC CPU state across versions and accelerator modes.
- **Risks:** Compatibility logic around PVR/compat mode is subtle; post-load heuristics for old RTAS stopped-state can misinfer corner cases; feature-gated subsections must stay aligned with runtime flags.
- **Study notes:** Start from `vmstate_ppc_cpu` root fields, then trace subsection `needed()` predicates and `post_load` hooks to see when state is materialized.

## FILE: `sources/virtualization-containers/qemu/target/ppc/mem_helper.c`
- **Purpose:** TCG helper implementations for PPC memory-style instructions (LMW/STMW/LSW/STSW/DCBZ/ICBI/Altivec/VSX variable-length loads-stores, etc.).
- **Important symbols/config:** `probe_contiguous` fast-path, `addr_add` 32/64-bit wrapping behavior, endian-aware vector macros (`LVE`/`STVE`), `helper_tbegin` fallback TM behavior.
- **Dependencies:** TCG MMU load/store helpers, page probing, endian utilities, PPC env flags (`msr`, feature bits).
- **Integration role:** Runtime helper path used by translated PPC instructions that need complex memory semantics or cross-page handling.
- **Risks:** Endianness/indexing logic is dense; cross-page probe fallback correctness is critical for MMIO/unaligned accesses; TM helper intentionally non-functional (always fails `tbegin`).
- **Study notes:** Compare each helper’s fast RAM path vs slow MMU path; verify semantic differences for LE mode and 32-bit addressing.

## FILE: `sources/virtualization-containers/qemu/target/ppc/meson.build`
- **Purpose:** Build composition for PPC target sources.
- **Important symbols/config:** Source sets `ppc_ss`, `ppc_system_ss`, `ppc_user_ss`; conditional adds for `CONFIG_TCG`, `CONFIG_KVM`, `TARGET_PPC64`; decodetree generation.
- **Dependencies:** Meson `source_set`, decodetree generator, `libdecnumber`.
- **Integration role:** Controls which PPC implementation files enter user/system builds and which accel-specific stubs are used.
- **Risks:** Mis-gated files can cause link gaps or wrong accel behavior; decode generation must match translator expectations.
- **Study notes:** Keep a mental map of “always built” vs “TCG-only/KVM-only/PPC64-only” when reading any source file.

## FILE: `sources/virtualization-containers/qemu/target/ppc/misc_helper.c`
- **Purpose:** Misc CPU helper ops: SPR read/write behavior, facility checks/exceptions, LPAR/core-shared register propagation, and selected platform-specific helpers.
- **Important symbols/config:** `helper_hfscr_facility_check`, `helper_fscr_facility_check`, `helper_store_*` for SDR1/PTCR/LPIDR/DPDES/PMCR, BHRB helpers, powernv `SPRC/SPRD` paths.
- **Dependencies:** CPU threading sibling iteration, TLB flush APIs, exception helpers, powernv headers for some SPR behavior.
- **Integration role:** Implements architectural side effects for translated privileged ops outside MMU/hash core.
- **Risks:** Shared-register synchronization across SMT threads is complex; facility checks rely on exact bit semantics; some behavior differs by mode (`LPAR-per-thread`, HV/PR).
- **Study notes:** Track helpers by category: facility-gated faults, synchronization across siblings, and state writes requiring TLB flush.

## FILE: `sources/virtualization-containers/qemu/target/ppc/mmu-book3s-v3.c`
- **Purpose:** Minimal Book3S v3 partition-table helper.
- **Important symbols/config:** `ppc64_v3_get_pate` validates `PTCR` alignment/size and fetches two 64-bit PATE words.
- **Dependencies:** PTCR/PATE constants from header, physical memory loads (`ldq_phys`).
- **Integration role:** Utility for hash64/v3 paths (e.g., HPT base/VRMA handling via partition entry).
- **Risks:** Strict reliance on PTCR contents; invalid PATB/PATS returns false and callers must handle.
- **Study notes:** Pair with `mmu-book3s-v3.h` constants to understand bit extraction and bounds checks.

## FILE: `sources/virtualization-containers/qemu/target/ppc/mmu-book3s-v3.h`
- **Purpose:** Book3S v3 MMU constants and small inline helpers.
- **Important symbols/config:** `PTCR_PATB/PTCR_PATS`, `PATE0_HR`, pseudo `PATE1_GR`, `TLBIE_F_*` flags, `ppc64_use_proc_tbl`, `ppc64_v3_radix`.
- **Dependencies:** PPC CPU types/register fields.
- **Integration role:** Shared definitions for v3 MMU translation and TLB invalidation helpers.
- **Risks:** Includes legacy/pseudo fields (`PATE1_GR`) kept for migration compatibility; easy to misuse as architectural truth.
- **Study notes:** Distinguish architectural fields vs QEMU-internal migration marker usage.

## FILE: `sources/virtualization-containers/qemu/target/ppc/mmu-booke.c`
- **Purpose:** BookE/embedded MMU translation and TLB lookup/permission logic (40x, BookE, BookE206 MAS-based).
- **Important symbols/config:** `ppcemb_tlb_check/search`, `mmu40x_get_physical_address`, `ppcmas_tlb_check`, `mmubooke206_get_as/check_tlb`, `booke206_update_mas_tlb_miss`, `ppc_booke_xlate`.
- **Dependencies:** TLB structures in CPU env, SPRs (`PID`, `MAS*`, `EPLC/EPSC`), logging and exception conventions.
- **Integration role:** Core data/instruction translation path for BookE CPUs in TCG/system mode, including guest-visible fault staging.
- **Risks:** Multiple PID/AS/EPID paths are error-prone; return-code-to-exception mapping is subtle; page-size/way logic must match CPU model layout.
- **Study notes:** Follow translation flow from `ppc_booke_xlate` and map each negative return code (`-1/-2/-3`) to exception side effects.

## FILE: `sources/virtualization-containers/qemu/target/ppc/mmu-booke.h`
- **Purpose:** Public prototypes for BookE MMU helper functions.
- **Important symbols/config:** Declares lookup/translation entry points for embedded and BookE206 MMUs.
- **Dependencies:** `cpu.h` types (`CPUPPCState`, `PowerPCCPU`, MMU types).
- **Integration role:** Interface used by other PPC translation/CPU files.
- **Risks:** Thin header; correctness depends on consistent expectations of return codes and fault semantics from `.c`.
- **Study notes:** Keep alongside `mmu-booke.c` to map API signatures to behavior.

## FILE: `sources/virtualization-containers/qemu/target/ppc/mmu-books.h`
- **Purpose:** Tiny helpers interpreting `mmu_idx` bit layout for BookS.
- **Important symbols/config:** `mmuidx_pr`, `mmuidx_real`, `mmuidx_hv`.
- **Dependencies:** Relies on `hreg_compute_hflags_value` bit encoding contract.
- **Integration role:** Shared utility used by hash32/hash64 translation code.
- **Risks:** If `mmu_idx` encoding changes, these helpers become stale and silently break privilege/real/HV checks.
- **Study notes:** Treat as ABI between hflags computation and MMU translation.

## FILE: `sources/virtualization-containers/qemu/target/ppc/mmu-hash32.c`
- **Purpose:** 32-bit BookS hash MMU translation (BAT + SR + HTAB paths) including protection/fault handling and R/C bit updates.
- **Important symbols/config:** `ppc_hash32_bat_lookup`, `ppc_hash32_direct_store`, `ppc_hash32_htab_lookup`, `ppc_hash32_xlate`, plus helper updates `ppc_hash32_set_r/c`.
- **Dependencies:** Hash32 constants from header, MMU index helpers, physical memory accessors, KVM header only for shared types.
- **Integration role:** Primary TCG translation backend for PPC32 hash MMU CPUs.
- **Risks:** DSISR/ISI fault-code paths are easy to regress; direct-store special cases depend on `env->access_type`; non-atomic R/C updates mirror HW behavior and can be subtle.
- **Study notes:** Walk `ppc_hash32_xlate` stages 1–9; this file is structured in the same conceptual order as the architecture flow.

## FILE: `sources/virtualization-containers/qemu/target/ppc/mmu-hash32.h`
- **Purpose:** Hash32 MMU definitions, constants, and inline helpers.
- **Important symbols/config:** SR/BAT/HPTE bitfields, HPT geometry macros, permission calculators (`ppc_hash32_key/prot/bat_prot`), `ppc_hash32_xlate` prototype.
- **Dependencies:** `system/memory.h` and PPC CPU/SPR fields.
- **Integration role:** Shared constant layer for hash32 translation code and callers.
- **Risks:** Bitfield/macros encode architectural semantics directly; any mismatch with hardware docs propagates widely.
- **Study notes:** Use this header as glossary while reading `mmu-hash32.c`.

## FILE: `sources/virtualization-containers/qemu/target/ppc/mmu-hash64.c`
- **Purpose:** 64-bit hash MMU implementation: SLB management, hash-table walk, permission model (PP/key, AMR/IAMR, NX/guard), real-mode/RMO/VRMA handling, and HPTE utilities.
- **Important symbols/config:** SLB helpers (`slb_lookup`, `ppc_store_slb`, `helper_SLB*`), hash lookup (`ppc_hash64_htab_lookup`), core xlate (`ppc_hash64_xlate`), HPT map/unmap, option tables (`ppc_hash64_opts_*`).
- **Dependencies:** MMU/hash64 and Book3S-v3 headers, CPU env SPRs (`LPCR`, `SDR1`, `PTCR`, `AMR/IAMR`), optional `vhyp` backend, TCG helpers under `CONFIG_TCG`.
- **Integration role:** Central MMU engine for PPC64 hash-mode CPUs and shared services for migration/debug HPT operations.
- **Risks:** Complex mode matrix (PR/HV/real/VRMA/vhype); subtle protection composition and exception typing (ISI/DSI vs HISI/HDSI); mixed arch-v2/v3 HPTE format conversion paths.
- **Study notes:** Start with `ppc_hash64_xlate` control flow, then drill into SLB+PTE lookup and protection computation helpers.

## FILE: `sources/virtualization-containers/qemu/target/ppc/mmu-hash64.h`
- **Purpose:** Hash64 MMU data model and API declarations.
- **Important symbols/config:** SLB/HPTE/PATE constants, `ppc_hash_pte64_t`, map/unmap APIs, `PPCHash64Options` and feature flags (`PPC_HASH64_1TSEG`, `AMR`, `CI_LARGEPAGE`), helper inlines.
- **Dependencies:** PPC CPU types and memory primitives.
- **Integration role:** Contract and canonical bit definitions consumed by hash64 implementation and related subsystems.
- **Risks:** Dense bit definitions are high-impact; format-change macros for ISA v3 must stay consistent with conversion logic in `.c`.
- **Study notes:** Cross-reference constants with code paths where they are interpreted (`ppc_store_slb`, page-size decoding, permission checks).

