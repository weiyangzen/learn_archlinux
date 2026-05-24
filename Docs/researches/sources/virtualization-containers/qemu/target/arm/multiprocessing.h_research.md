# Research: sources/virtualization-containers/qemu/target/arm/multiprocessing.h

Source group: `group-036681-aab7ddb3365a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/target/arm/gdbstub64.c`
- **Purpose:** AArch64-specific GDB remote stub logic for register read/write, dynamic feature XML generation, and MTE-related remote commands.
- **Important symbols/config:**
  - Core reg handlers: `aarch64_cpu_gdb_read_register`, `aarch64_cpu_gdb_write_register`.
  - Feature reg handlers: SVE/SME/SME2/TLS/PAUTH/MTE pseudo-reg accessors.
  - Dynamic XML builders: `arm_gen_dynamic_svereg_feature`, `arm_gen_dynamic_smereg_feature`, `arm_gen_dynamic_tls_feature`.
  - Command handlers under `CONFIG_TCG`: `qMemTags`, `qIsAddressTagged`, `QMemTags`.
  - Registration: `aarch64_cpu_register_gdb_commands`, `aarch64_cpu_register_gdb_regs_for_features`.
- **Dependencies:** `CPUARMState`, gdbstub builder/command APIs, SVE/SME state layouts, MTE helpers, MMU index helpers, feature-detection helpers (`isar_feature_*`, `cpu_isar_feature`).
- **Integration role:** Connects target CPU state to GDB protocol, including runtime-adaptive register layouts (vector length dependent) and optional capabilities (SVE/SME/MTE/PAUTH/TLS extensions).
- **Risks:** Endianness-sensitive vector packing/unpacking, feature mismatch between XML and runtime state, partial pseudo-register writability (`vg/svg` read-only), and strict assumptions in MTE command schemas.
- **Study notes:** Read with `gdbstub.c` and feature XML files to see full remote protocol contract; pay attention to conditional compilation paths (`USER_ONLY`, `TCG`, Linux).

### FILE: `sources/virtualization-containers/qemu/target/arm/gtimer.h`
- **Purpose:** Defines logical timer slot indices for ARM generic timers.
- **Important symbols/config:** `GTIMER_*` enum values and `NUM_GTIMERS`.
- **Dependencies:** Used by CPU/timer/migration/KVM code to index timer arrays and IRQ outputs.
- **Integration role:** Shared ABI-like index contract across timer consumers.
- **Risks:** Index ordering must remain stable; silent bugs if producer/consumer disagree.
- **Study notes:** Cross-check with timer array usage in `machine.c` and KVM post-run IRQ syncing.

### FILE: `sources/virtualization-containers/qemu/target/arm/helper-a64.h`
- **Purpose:** Declares/generated helper prototypes for AArch64 TCG helpers.
- **Important symbols/config:** `HELPER_H "tcg/helper-a64-defs.h"` and inclusion of `helper-proto.h.inc` / `helper-gen.h.inc`.
- **Dependencies:** TCG helper generation framework (`exec/helper-*` includes).
- **Integration role:** Compile-time bridge from helper defs to callable/generated helper interfaces.
- **Risks:** Mis-synced helper defs vs generated includes break build or call signatures.
- **Study notes:** Pattern repeats for MVE/SME/SVE/general helper headers.

### FILE: `sources/virtualization-containers/qemu/target/arm/helper-mve.h`
- **Purpose:** MVE helper prototype/generator include wrapper.
- **Important symbols/config:** `HELPER_H "tcg/helper-mve-defs.h"`.
- **Dependencies:** Same helper generation infra.
- **Integration role:** Exposes MVE-specific TCG helper APIs.
- **Risks:** Definition/include drift.
- **Study notes:** Minimal wrapper; behavior lives in `tcg/helper-mve-defs.h` and helper impls.

### FILE: `sources/virtualization-containers/qemu/target/arm/helper-sme.h`
- **Purpose:** SME helper prototype/generator include wrapper.
- **Important symbols/config:** `HELPER_H "tcg/helper-sme-defs.h"`.
- **Dependencies:** TCG helper generation infra.
- **Integration role:** Exposes SME helper interfaces to translator/runtime.
- **Risks:** Same generated-signature drift risk.
- **Study notes:** Pair with SME execution helpers under `target/arm/tcg`.

### FILE: `sources/virtualization-containers/qemu/target/arm/helper-sve.h`
- **Purpose:** SVE helper prototype/generator include wrapper.
- **Important symbols/config:** `HELPER_H "tcg/helper-sve-defs.h"`.
- **Dependencies:** TCG helper generation infra.
- **Integration role:** SVE helper API surface.
- **Risks:** Same as other helper wrappers.
- **Study notes:** Useful anchor when tracing translator-emitted helper calls.

### FILE: `sources/virtualization-containers/qemu/target/arm/helper.h`
- **Purpose:** Main ARM helper prototype/generator include wrapper.
- **Important symbols/config:** `HELPER_H "tcg/helper-defs.h"`.
- **Dependencies:** TCG helper generation infra.
- **Integration role:** Baseline helper declarations used broadly by ARM target.
- **Risks:** Shared impact if defs change.
- **Study notes:** Central helper header; specialized helper headers extend this pattern.

### FILE: `sources/virtualization-containers/qemu/target/arm/hvf_arm.h`
- **Purpose:** ARM-specific HVF interface declarations and SME2 capability probing wrappers.
- **Important symbols/config:**
  - APIs: `hvf_arm_init_debug`, `hvf_arm_set_cpu_features_from_host`.
  - Conditional SME2 probing for macOS SDK >= 15.2 on `__aarch64__`.
  - Fallback stubs via `hvf/hvf_sme_stubs.h`.
- **Dependencies:** Hypervisor.framework APIs (`hv_sme_config_get_max_svl_bytes`), nested virt check, QEMU HVF internals.
- **Integration role:** Shields ARM HVF code from SDK/version gaps while exposing feature detection to CPU setup.
- **Risks:** Runtime/SDK feature skew, abort path in `hvf_arm_sme2_get_svl()` on unavailable runtime.
- **Study notes:** Distinguish compile-time availability checks from runtime `__builtin_available`.

### FILE: `sources/virtualization-containers/qemu/target/arm/hyp_gdbstub.c`
- **Purpose:** Shared hardware breakpoint/watchpoint pool management used by KVM/HVF debug hooks.
- **Important symbols/config:** Global pools `hw_breakpoints`, `hw_watchpoints`; insert/delete/find helpers; watchpoint range computation from WCR/WVR.
- **Dependencies:** ARM debug register field macros from `internals.h`, GDB watchpoint type enums.
- **Integration role:** Provides architecture-level debug register abstraction for accelerator backends and gdbstub flow.
- **Risks:** Range logic correctness (`BAS`/`MASK` handling), global pool semantics across vCPUs, fixed limits (`max_hw_*`).
- **Study notes:** Read alongside `kvm.c` debug-exit handling and guest debug update path.

### FILE: `sources/virtualization-containers/qemu/target/arm/internals.h`
- **Purpose:** Large private ARM target internal contract: bitfields, enums, inline helpers, fault models, MMU/EL logic, debug and migration-related declarations.
- **Important symbols/config:**
  - Architectural constants/macros for many registers (`CPACR*`, `CPTR*`, `CNTHCTL`, `DBGWCR`, `TCR2`, etc.).
  - Core helpers: EL/state/endian/MMU regime queries, SP save/restore, PAN/GCS/stage helpers.
  - Fault model: `ARMFaultType`, `ARMMMUFaultInfo`, `arm_fi_to_sfsc/lfsc`.
  - MTE helpers/descriptors and pointer-tag utilities.
  - Debug/watchpoint/breakpoint APIs and shared pools.
  - GDB dynamic feature APIs and AArch64 gdb reg access prototypes.
- **Dependencies:** Nearly all ARM target subsystems (TCG, MMU, debug, cpregs, feature model, timers, migration tolerance tracking).
- **Integration role:** Central glue layer for cross-file ARM internals; high fan-in/fan-out header.
- **Risks:** Very high coupling; inline logic changes can create subtle cross-subsystem regressions. Conditional compilation paths (`USER_ONLY`, `TCG`) complicate correctness.
- **Study notes:** Use as an index header; map each helper to its implementation file before changing semantics.

### FILE: `sources/virtualization-containers/qemu/target/arm/kvm-consts.h`
- **Purpose:** Local ARM KVM ABI constants usable even when building without KVM headers, with optional compile-time mismatch checks when KVM headers exist.
- **Important symbols/config:**
  - CP register encoding constants (`CP_REG_*`).
  - PSCI function IDs/versions/return codes (`QEMU_PSCI_*`).
  - KVM ARM target IDs and AArch64 sysreg field masks/shifts.
  - Helper macros `KVMID_AA64_SYS_REG_` / `KVMID_AA64_SYS_REG64`.
- **Dependencies:** Optional `<linux/kvm.h>`, `<linux/psci.h>` when `CONFIG_KVM`.
- **Integration role:** Stabilizes compile/link behavior across KVM-enabled and KVM-disabled builds.
- **Risks:** ABI drift if mismatch checks miss coverage; constants are foundational for register access encoding.
- **Study notes:** Treat as compatibility shim plus sanity checker.

### FILE: `sources/virtualization-containers/qemu/target/arm/kvm-stub.c`
- **Purpose:** Non-KVM stub implementations for ARM KVM hooks in system builds without KVM.
- **Important symbols/config:** Capability queries return `false`; most operational APIs `g_assert_not_reached()`.
- **Dependencies:** `kvm_arm.h` API surface.
- **Integration role:** Keeps link completeness and explicit fail-fast behavior when unavailable paths are mistakenly called.
- **Risks:** Any accidental runtime call to unsupported path hard-aborts.
- **Study notes:** Confirm meson selects this only when `CONFIG_KVM` is false.

### FILE: `sources/virtualization-containers/qemu/target/arm/kvm.c`
- **Purpose:** Full ARM KVM backend integration: host feature probing, vCPU init/finalize, register sync, debug, IRQ routing, PMU/PVTIME/MTE, migration interactions.
- **Important symbols/config:**
  - Host probing via scratch VM/vCPU: `kvm_arm_create_scratch_host_vcpu`, `kvm_arm_get_host_cpu_features`.
  - vCPU lifecycle: `kvm_arch_init_vcpu`, `kvm_arm_vcpu_init`, `kvm_arm_vcpu_finalize`, reset/sync helpers.
  - cpreg list sync: `kvm_arm_init_cpreg_list`, `write_kvmstate_to_list`, `write_list_to_kvmstate`.
  - Debug path: exit handling (`KVM_EXIT_DEBUG`), hw/sw breakpoint integration.
  - Device/listener plumbing for in-kernel device addresses.
  - Optional features: SVE VLS, pauth, MTE enablement, steal-time, PMU.
- **Dependencies:** Linux KVM ioctls/capabilities, ARM CPU model state, migration hooks, gdb/hyp debug helpers, memory/address-space infra.
- **Integration role:** Primary accelerator-specific execution and state bridge between QEMU ARM model and kernel KVM.
- **Risks:** Kernel-version-dependent behavior, capability gating complexity, migration compatibility, endian/slice handling for SIMD/SVE, abort-on-critical-failure strategy.
- **Study notes:** Follow control flow from `kvm_arch_init()` -> `kvm_arch_init_vcpu()` -> register put/get paths; then study migration and debug exits.

### FILE: `sources/virtualization-containers/qemu/target/arm/kvm_arm.h`
- **Purpose:** Public ARM KVM interface declarations used across ARM target/system code.
- **Important symbols/config:** Capability queries, cpreg sync APIs, scratch vCPU probe APIs, PMU/PVTIME/MTE helpers, IRQ/device registration APIs.
- **Dependencies:** QAPI ARM misc types, generic KVM headers, ARM CPU QOM types.
- **Integration role:** Contract between ARM CPU/machine code and KVM backend or stubs.
- **Risks:** Header/API drift between `kvm.c` and `kvm-stub.c`.
- **Study notes:** Good map of KVM-related entry points consumed by non-KVM-specific files.

### FILE: `sources/virtualization-containers/qemu/target/arm/machine.c`
- **Purpose:** ARM CPU migration VMState definitions and serialization/deserialization logic, including feature-conditional subsections and KVM/TCG pre/post hooks.
- **Important symbols/config:**
  - VMState blocks for VFP/SVE/SME/SME2 (`ZA`/`ZT0`), M-profile state, exceptions, timers, power state, irq-line state.
  - Compatibility accessors: `vmstate_cpsr`, `vmstate_pstate64`, `vmstate_fpscr/fpcr/fpsr`.
  - Migration lifecycle: `cpu_pre_save`, `cpu_post_save`, `cpu_pre_load`, `cpu_post_load`.
  - cpreg stream reconciliation and tolerance handling.
- **Dependencies:** ARM feature checks, cpreg list APIs, KVM sync hooks, PMU hooks, timer indices, migration framework macros.
- **Integration role:** Canonical definition of migratable ARM CPU state and backward compatibility behavior.
- **Risks:** Subsection ordering/needed predicates and version semantics are sensitive; mismatched cpreg lists can fail migration; strong assumptions validated (thumb PC alignment, LOB LTPSIZE).
- **Study notes:** Start from `vmstate_arm_cpu` top-level fields, then read subsections in listed order; migration failures often root here.

### FILE: `sources/virtualization-containers/qemu/target/arm/meson.build`
- **Purpose:** Build graph wiring for ARM target sources across common/system/user/stub subsets and accel-specific conditionals.
- **Important symbols/config:**
  - `TARGET_AARCH64` adds `cpu64.c`, `gdbstub64.c`.
  - `CONFIG_KVM` adds `hyp_gdbstub.c`, `kvm.c`; else `kvm-stub.c`.
  - `CONFIG_HVF` also adds `hyp_gdbstub.c`.
  - TCG subdir conditional and fallback `tcg-stubs.c`.
- **Dependencies:** Meson feature variables (`CONFIG_*`, `config_all_accel`), source-set plumbing.
- **Integration role:** Determines which ARM implementation paths are compiled for each target/emulator mode.
- **Risks:** Misconfigured conditionals can produce missing symbols or wrong backend behavior.
- **Study notes:** Key file for understanding why a function may exist but not link in a given build mode.

### FILE: `sources/virtualization-containers/qemu/target/arm/mmuidx-internal.h`
- **Purpose:** Internal metadata schema and query helpers for ARM MMU index semantics.
- **Important symbols/config:** `MMUIDXINFO` bitfield layout, `arm_mmuidx_table` extern, helpers like `arm_mmu_idx_to_el`, `regime_el`, `regime_is_stage2`, `regime_to_gcs`.
- **Dependencies:** `mmuidx.h` enum values and generated register field macros.
- **Integration role:** Central decode path from compact `ARMMMUIdx` to semantic properties used in MMU/translation code.
- **Risks:** Table/schema mismatch causes broad translation bugs; heavy reliance on assertions in debug builds.
- **Study notes:** Read together with `mmuidx.c` table initializer.

### FILE: `sources/virtualization-containers/qemu/target/arm/mmuidx.c`
- **Purpose:** Concrete initialization of `arm_mmuidx_table` mapping each MMU index to encoded properties.
- **Important symbols/config:** Macros `EL`, `REL`, `R2`, `PAN`, `S1`, `S2`, `GCS`, `TG`; full table entries for A-profile and M-profile modes.
- **Dependencies:** Enum definitions from `mmuidx.h` and field layout from `mmuidx-internal.h`.
- **Integration role:** Data backbone for runtime MMU index semantics queries.
- **Risks:** Any wrong entry bit silently misclassifies accesses and can break permission/translation behavior.
- **Study notes:** Verify table entries against comments in `mmuidx.h` when adding new regimes/features.

### FILE: `sources/virtualization-containers/qemu/target/arm/mmuidx.h`
- **Purpose:** Defines ARM MMU index model, rationale, and enum space for A/M profile translation contexts including special no-TLB stage1 indices.
- **Important symbols/config:**
  - Type bits: `ARM_MMU_IDX_A`, `ARM_MMU_IDX_M`, `ARM_MMU_IDX_NOTLB`.
  - `ARMMMUIdx` enum covering EL/regime/PAN/GCS/stage2/physical spaces and M-profile variants.
  - `ARMMMUIdxBit` bitmask enum for TLB flush masks.
- **Dependencies:** Consumed broadly by MMU, translation, debug, and cpreg logic.
- **Integration role:** Shared vocabulary for choosing translation regime and TLB context.
- **Risks:** Expanding enum requires synchronized updates in table/flush logic.
- **Study notes:** The large comment explains design tradeoffs and is essential context before editing MMU index handling.

### FILE: `sources/virtualization-containers/qemu/target/arm/multiprocessing.h`
- **Purpose:** Declares ARM MP affinity helper.
- **Important symbols/config:** `uint64_t arm_cpu_mp_affinity(ARMCPU *cpu);`
- **Dependencies:** ARM CPU QOM type.
- **Integration role:** Common helper interface for MPIDR/affinity-related logic in multiprocessor setup paths.
- **Risks:** Minimal in header; correctness lives in implementation.
- **Study notes:** Use as entry point when tracing vCPU topology/affinity behavior.

