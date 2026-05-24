# Research: sources/virtualization-containers/qemu/target/i386/xsave_helper.c

Source group: `group-036710-276f7a15ec81`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/i386/sev.c`
- **Purpose:** Core QEMU implementation of AMD SEV/SEV-ES/SEV-SNP guest lifecycle: init, launch update, measurement/attestation, secret injection, policy handling, reset flow, and QMP/HMP visibility.
- **Important symbols/configuration:**
  - QOM types: `SevCommonState`, `SevGuestState`, `SevSnpGuestState`, with per-type class ops (`launch_start`, `launch_finish`, `launch_update_data`, `kvm_init`).
  - State machine via `SevState` and transitions (`SEV_STATE_UNINIT` → `LAUNCH_UPDATE` → `LAUNCH_SECRET` → `RUNNING`).
  - User-visible properties: `sev-device`, `kernel-hashes`, `policy`, `dh-cert-file`, `session-file`, `legacy-vm-type`, SNP-specific `id-block`, `id-auth`, `host-data`, `guest-visible-workarounds`.
  - KVM/firmware glue: `KVM_SEV_*`, `KVM_SEV_SNP_*`, OVMF GUID table parsing, IGVM pre-processing path.
- **Dependencies:**
  - Linux KVM/SEV ioctls (`linux/kvm.h`, `linux/psp-sev.h`), QEMU KVM wrappers, QOM object/property system, memory mapping helpers, machine/runstate/reset notifiers, migration blocker APIs.
  - Hashing/base64 (`qcrypto_hash_*`, `g_base64_*`) for kernel hash table and attestation payloads.
- **Integration role:** Bridges QEMU machine setup, firmware metadata (OVMF GUIDs), and KVM firmware commands so confidential guest memory + CPU context are measured/protected consistently across boot/reset.
- **Risks / edge cases:**
  - Many hard-fail paths call `exit(1)` (less graceful recovery).
  - Global static queues/state (`launch_update`, `sev_mig_blocker`, saved loader context) increase coupling and reset sensitivity.
  - `sev_apply_cpu_context()` loads TR with `ldtr.base` (not `tr.base`) which is suspicious and worth verification.
  - `sev_launch_start()` logs `ret` instead of ioctl `rc` on failure (diagnostic quality issue).
  - Memory ownership around SNP ID block/auth has mixed pointer sources (`property` buffers vs `g_memdup2`) and should be audited for double-free/aliasing hazards.
- **Study notes:**
  - Read in this order: `sev_common_kvm_init()` → type-specific `launch_start()`/`launch_finish()` → `cgs_set_guest_state()` for IGVM/page-type handling.
  - For SNP boot flow, focus on metadata population: `pc_system_parse_sev_metadata()` + `snp_populate_metadata_pages()` + queued `sev_snp_launch_update()` calls.
  - For measurement semantics, compare SEV (`LAUNCH_MEASURE`) vs SNP (attestation report path, no machine-init notifier measurement).

## `sources/virtualization-containers/qemu/target/i386/sev.h`
- **Purpose:** Public SEV interface/ABI header for target/i386; exposes feature probes, policy bits, data structures shared with callers, and function prototypes.
- **Important symbols/configuration:**
  - Compile gating: `CONFIG_SEV` / `CONFIG_USER_ONLY`; stubs return `0` when unavailable.
  - Policy bits: `SEV_POLICY_*`, `SEV_SNP_POLICY_*`, `SVM_SEV_FEAT_SNP_ACTIVE`.
  - Core structs: `SevKernelLoaderContext`, `sev_es_save_area` (full VMSA layout), `sev_snp_id_authentication`.
- **Dependencies:** Pulls `target/i386/svm.h` for segment/VMCB types used inside `sev_es_save_area`.
- **Integration role:** Contract between SEV implementation (`sev.c`) and the rest of i386/QEMU machine code (kernel loader hashes, flash encryption, reset-vector handling, metadata parse).
- **Risks:** `sev_es_save_area` is layout-critical packed data; any drift from AMD/KVM expectations breaks measurement/launch compatibility.
- **Study notes:** Treat this as the authoritative format map before reading `check_vmsa_supported()` and CPU-context sync code in `sev.c`.

## `sources/virtualization-containers/qemu/target/i386/svm.h`
- **Purpose:** AMD SVM constants and packed control/save-area structs (VMCB model) used by virtualization and SEV-ES VMSA translation paths.
- **Important symbols/configuration:**
  - Exit codes (`SVM_EXIT_*`), event-injection bitfields, intercept masks, nested paging flags.
  - Packed structs: `vmcb_control_area`, `vmcb_seg`, `vmcb_save_area`, `vmcb`.
- **Dependencies:** Low-level CPU/virtualization code; included by `sev.h` for shared segment structure definitions.
- **Integration role:** Provides structural primitives used in SEV CPU context mapping (`vmcb_seg` ↔ QEMU `SegmentCache`).
- **Risks:** Bit/offset mistakes here propagate silently into guest state corruption or wrong exit handling.
- **Study notes:** Keep handy as a reference while tracing `FLAGS_VMSA_TO_SEGCACHE`/`FLAGS_SEGCACHE_TO_VMSA` and segment copy logic.

## `sources/virtualization-containers/qemu/target/i386/trace-events`
- **Purpose:** Tracepoint declarations for i386 SEV/SNP lifecycle events.
- **Important symbols/configuration:** Events for init, region register/unregister, state transitions, launch phases, secret injection, attestation report, SNP update/finish, reset.
- **Dependencies:** QEMU tracing framework (`docs/devel/tracing.rst` syntax), generated headers consumed by `trace.h`.
- **Integration role:** Observability layer for debugging launch/measurement failures and sequencing issues.
- **Risks:** Sensitive payloads (e.g., base64 blobs/host data) appear in trace outputs; operational environments must control trace access.
- **Study notes:** Correlate event order with state transitions in `sev_set_guest_state()` and VM runstate callbacks.

## `sources/virtualization-containers/qemu/target/i386/trace.h`
- **Purpose:** Thin include wrapper to import generated i386 trace APIs.
- **Important symbols/configuration:** `#include "trace/trace-target_i386.h"`.
- **Dependencies:** Build-time trace code generation.
- **Integration role:** Lets `sev.c` call `trace_kvm_sev_*` helpers without direct generated-path usage.
- **Risks:** Minimal; mostly build integration sensitivity.
- **Study notes:** No logic here; use as include indirection marker.

## `sources/virtualization-containers/qemu/target/i386/xsave_helper.c`
- **Purpose:** Converts and serializes full x86 XSAVE state between `CPUX86State` and raw buffers, including standard↔compacted format transforms (important for certain accelerators like MSHV).
- **Important symbols/configuration:**
  - `x86_cpu_xsave_all_areas()` / `x86_cpu_xrstor_all_areas()` for full save/restore across FP/SSE/AVX/MPX/AVX-512/PKRU/AMX/APX (gated by area availability and build arch).
  - `decompact_xsave_area()` and `compact_xsave_area()` for XSAVEC layout handling, CPUID-driven sizing/offsets/alignment.
  - Uses `xstate_bv`, `xcomp_bv`, guest feature masks (`FEAT_XSAVE_XCR0_*`), host CPUID fallback for unknown components.
- **Dependencies:** `cpu.h` xstate tables (`x86_ext_save_areas`), CPUID helpers (`cpu_x86_cpuid`, `host_cpuid`), error reporting.
- **Integration role:** State compatibility layer between QEMU CPU model and backend-specific XSAVE formats; affects migration/state restore correctness.
- **Risks:**
  - Heavy reliance on CPUID-reported sizes/offsets; host/guest model mismatch can trigger overruns or dropped components.
  - Correctness depends on subtle alignment rules and bitmask filtering.
- **Study notes:** For debugging corruption, inspect `XCOMP_BV` bit 63 semantics first, then verify per-component offsets/sizes from CPUID leaf `0xD` in both guest and host paths.

