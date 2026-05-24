# Research: sources/virtualization-containers/qemu/target/arm/trace-events

Source group: `group-036682-4ead31242ffd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/target/arm/ptw.c`
**Purpose**
- Core ARM translation engine for QEMU: page-table walking, MPU lookups, stage1/stage2 composition, permission/cache/shareability derivation, and fault reporting.
- Handles AArch32/AArch64, MMU-disabled paths, PMSA (v5/v7/v8), LPAE, Realm/Secure/NonSecure/Root spaces, and Granule Protection Check (GPC).

**Important symbols/config**
- `S1Translate`: walk context/state carrier (`in_mmu_idx`, `in_ptw_idx`, security spaces, debug/AT flags, protection intent, walk outputs).
- Top entrypoints: `get_phys_addr()`, `get_phys_addr_for_at()`, `arm_cpu_translate_for_debug()`.
- Major walkers: `get_phys_addr_lpae()`, `get_phys_addr_v6()`, `get_phys_addr_v5()`, `get_phys_addr_pmsav{5,7,8}()`, `get_phys_addr_twostage()`.
- Security/routing helpers: `ptw_idx_for_stage_2()`, `S2_security_space()`, `arm_mmu_idx_to_security_space()`.
- Attr/prot combiners: `get_S1prot()`, `get_S2prot()`, `get_S1prot_indirect()`, `get_S2prot_indirect()`, `combine_cacheattrs()`.
- GPC path: `arm_granule_protection_check()`, invoked by `get_phys_addr_gpc()` when `GPCCR_EL3.GPC` is set.

**Dependencies**
- Tight coupling with ARM CPU state (`cpu.h`, `internals.h`, feature probes), TLB/probe machinery (`probe_access_full_mmu`), address-space memory API, and fault/syndrome consumers.
- Uses many architectural control registers (`TCR/SCTLR/HCR/VTCR/VSTCR/TTBR/MAIR/...`) and feature gates (`RME`, `LPA2`, `HAFDBS`, `PIE`, `GCS`, `BTI`, etc.).

**Integration role**
- Central translation/fault backend used by normal execution, AT instructions, and debug translation.
- Produces `GetPhysAddrResult` and `ARMMMUFaultInfo` that later drive exception syndrome generation and TLB fill policy.

**Risks**
- Very high semantic density: security-space transitions (`NSTable`, `NS/NSE`) and two-stage recursion mutate `ptw` fields in-flight.
- Correctness depends on subtle ordering (alignment vs permission vs stage2 fault precedence).
- Atomic descriptor updates (`arm_casq_ptw`) interact with RO stage2 mappings, MMIO fallback, and lock behavior.
- `lg_page_size == 0` is an intentional “no TLB entry” signal; easy to break if refactoring.
- Feature-conditioned behavior (`NV/NV1`, `HPD`, `PIE`, `DS`) can regress silently if new ISA bits are added incompletely.

**Study notes**
- Follow call chain: `get_phys_addr()` → `get_phys_addr_gpc()` → `get_phys_addr_nogpc()` → specific walker.
- Track three spaces separately: input regime space, current walk space, output space.
- Validate against ARM pseudocode references embedded in comments (`R_*`, `I_*` notes).

---

### `sources/virtualization-containers/qemu/target/arm/syndrome.h`
**Purpose**
- Private ARM target helper header for constructing ESR/HSR syndrome values and encoding ISS subfields.

**Important symbols/config**
- `enum arm_exception_class` defines EC values.
- `FIELD(...)` layouts for generic syndrome and per-exception ISS formats.
- `syn_*()` inline builders for SVC/HVC/SMC, aborts, traps, debug exceptions, GPC/GCS/SME/PAC/BTI/MOP, etc.
- `syn_get_ec()` / `syn_set_ec()` utilities.

**Dependencies**
- `registerfields.h` bitfield macros (`FIELD_DP32`, `FIELD_EX32`).
- Used by exception-raising paths in `target/arm` to produce architecturally correct ESR/HSR payloads.

**Integration role**
- Canonical single place for syndrome bit packing; keeps trap/abort encoding consistent across files.

**Risks**
- IL-bit handling is easy to misuse (`is_16bit` usually inverted).
- AArch32-vs-AArch64 differences are partly deferred to other code paths; callers must choose correct helper.
- `wfx_ti` defines `WFET = 0xb11`, which looks inconsistent with 2-bit TI encoding and likely merits verification.

**Study notes**
- Map each `syn_*` helper to its consuming exception path; confirm FSC/DFSC values align with fault producers in `ptw.c`.

---

### `sources/virtualization-containers/qemu/target/arm/tcg-stubs.c`
**Purpose**
- Stub implementations for ARM helpers when specific backends/paths (notably TCG-dependent behavior) are unavailable or unused.

**Important symbols/config**
- Hard-fail stubs: `write_v7m_exception()`, `raise_exception_ra()` use `g_assert_not_reached()`.
- No-op/placeholder FP and interrupt helpers: `arm_set_default_fp_behaviours()`, `vfp_get_fpsr_from_host()`, `gicv5_update_ppi_state()`, etc.

**Dependencies**
- Declared API contracts in ARM core code; linked to satisfy build variants (e.g., KVM/WHPX paths not using TCG float_status plumbing).

**Integration role**
- Allows non-TCG or accelerator-specific builds to link while avoiding irrelevant helper logic.

**Risks**
- Any unexpected runtime call into assert stubs indicates serious integration/config bug.
- Silent no-op stubs can hide missing functionality if backend assumptions change.

**Study notes**
- Confirm which build configs replace these stubs with real implementations.

---

### `sources/virtualization-containers/qemu/target/arm/trace-events`
**Purpose**
- Declares ARM target tracepoints and format strings for QEMU tracing infrastructure.

**Important symbols/config**
- Event groups for generic timer, KVM MSI route fixup, CPU reset, PSCI, power control, migration cpreg handling.
- Format strings encode emitted diagnostics shape.

**Dependencies**
- Consumed by QEMU trace codegen (`trace/trace-target_arm.h`) and runtime tracing backend.

**Integration role**
- Observability surface for ARM target behavior without altering logic flow.

**Risks**
- Format/argument mismatch with call sites can break tracing or misreport values.
- Coverage is selective; translation/fault internals in `ptw.c` rely more on logging than tracepoints here.

**Study notes**
- Correlate high-value events (`arm_psci_call`, reset/powerctl) with platform bring-up debugging workflows.

---

### `sources/virtualization-containers/qemu/target/arm/trace.h`
**Purpose**
- Minimal bridge header exposing generated ARM trace declarations.

**Important symbols/config**
- Single include: `#include "trace/trace-target_arm.h"`.

**Dependencies**
- Generated trace header from `trace-events`.

**Integration role**
- Standard include point for ARM source files needing trace APIs.

**Risks**
- Build-system/codegen ordering issues would surface here quickly.

**Study notes**
- Mostly infrastructural; no logic.

---

### `sources/virtualization-containers/qemu/target/arm/vfp_fpscr.c`
**Purpose**
- Implements FP status/control register synchronization logic: AArch32 `FPSCR` split/merge with AArch64-style `FPCR`/`FPSR`, including feature-masked behavior.

**Important symbols/config**
- Read paths: `vfp_get_fpcr()`, `vfp_get_fpsr()`, `vfp_get_fpscr()`.
- Write paths: `vfp_set_fpsr()`, `vfp_set_fpcr()`, `vfp_set_fpscr()`, internal `vfp_set_fpcr_masked()`.
- Feature-sensitive masking: FP16 (`FPCR_FZ16`), AFP (`FIZ/AH/NEP`), EBF16 (`FPCR_EBF`), M-profile LTPSIZE vs vec_len/stride.
- Host coupling hooks: `vfp_get_fpsr_from_host()`, `vfp_set_fpcr_to_host()`, `vfp_clear_float_status_exc_flags()`.

**Dependencies**
- ARM feature detection (`cpu-features.h`) and per-CPU VFP state in `CPUARMState`.
- Backend-specific host-FP glue (real or stubbed depending on accelerator/build).

**Integration role**
- Canonical state translation layer for guest-visible FP control/status correctness across execution backends.

**Risks**
- Incorrect mask semantics can expose RES0/RAZ-WI bits or lose guest-visible state.
- Need careful synchronization between `env->vfp.fpsr` and host exception accumulators to avoid stale flags.

**Study notes**
- Verify guest-visible behavior by tracing `FPSCR` writes/reads around exception-producing FP ops across TCG vs non-TCG builds.

---

### `sources/virtualization-containers/qemu/target/arm/whpx_arm.h`
**Purpose**
- ARM-specific WHPX interface declarations.

**Important symbols/config**
- `whpx_arm_get_ipa_bit_size()`
- `whpx_arm_set_cpu_features_from_host(ARMCPU *cpu)`

**Dependencies**
- `cpu-qom.h` (`ARMCPU` type), WHPX implementation files.

**Integration role**
- Host capability import and IPA-size negotiation path for WHPX ARM acceleration.

**Risks**
- Header-only here; correctness depends on matching implementation and host feature mapping policy.

**Study notes**
- Cross-check implementations for how IPA bit size is derived and how host features are filtered before exposing to guest.

