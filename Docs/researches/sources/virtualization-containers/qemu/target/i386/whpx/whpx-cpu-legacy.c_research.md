# Research: sources/virtualization-containers/qemu/target/i386/whpx/whpx-cpu-legacy.c

Source group: `group-036723-87c7d8b8439c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/i386/whpx/meson.build`
- **Purpose:** Build wiring for i386 WHPX backend sources.
- **Important symbols/config:** `i386_system_ss.add(when: 'CONFIG_WHPX', if_true: files(...))` gates compilation on `CONFIG_WHPX`.
- **Dependencies:** Includes `whpx-all.c`, `whpx-apic.c`, `whpx-cpu-legacy.c` into i386 system softmmu set.
- **Integration role:** Single switch controlling whether WHPX accelerator code is linked into target binary.
- **Risks:** Missing/incorrect `CONFIG_WHPX` handling silently drops backend support at build time.
- **Study notes:** This is the top-level entry point for WHPX code inclusion; use it to confirm feature presence in a given build.

## `sources/virtualization-containers/qemu/target/i386/whpx/trace-events`
- **Purpose:** Defines WHPX-specific tracepoint(s).
- **Important symbols/config:** `whpx_unsupported_msr_access(uint32_t msr, int is_write)`.
- **Dependencies:** Consumed by QEMU trace codegen; referenced from runtime in `whpx-all.c`.
- **Integration role:** Observability for unsupported MSR accesses during VM exits.
- **Risks:** Only one tracepoint here; low visibility for other failure paths unless logs are enabled elsewhere.
- **Study notes:** Useful when diagnosing guest boot/runtime issues tied to MSR behavior and `ignore-unknown-msr` policy.

## `sources/virtualization-containers/qemu/target/i386/whpx/trace.h`
- **Purpose:** Per-directory trace include shim.
- **Important symbols/config:** Includes generated header `trace/trace-target_i386_whpx.h`.
- **Dependencies:** QEMU trace generation pipeline.
- **Integration role:** Lets C files use `trace_whpx_*` calls.
- **Risks:** Build breaks if trace generation/include paths are misconfigured.
- **Study notes:** Minimal wrapper; no runtime logic.

## `sources/virtualization-containers/qemu/target/i386/whpx/whpx-all.c`
- **Purpose:** Core WHPX i386/x86-64 accelerator implementation: vCPU lifecycle, register sync, VM-exit handling, debug/breakpoint flow, CPUID/MSR mediation, partition initialization.
- **Important symbols/config:**
- `whpx_register_names*` arrays define register marshaling contracts with WHPX APIs.
- `whpx_set_registers` / `whpx_get_registers` perform state sync at multiple levels (`WHPXStateLevel` fast/runtime/full).
- `whpx_vcpu_run` is the main run loop and dispatches exit reasons (`MemoryAccess`, `IoPort`, `MsrAccess`, `Cpuid`, `Exception`, etc.).
- `whpx_set_exception_exit_bitmap` controls exception interception (debug + optional #GP for MSR interception).
- Properties via `whpx_arch_accel_class_init`: `ignore-unknown-msr`, `intercept-msr-gp`, `ssd`.
- Capability flags: `whpx_xsave_cap`, `whpx_rdtsc_cap`, `whpx_invpcid_cap`, `is_modern_os`.
- **Dependencies:** Heavy coupling to QEMU CPU/APIC/memory/runstate/debug infrastructure and Windows WHP APIs (`WHv*` dispatch table, partition/vCPU/property calls).
- **Integration role:** Acts as bridge translating QEMU CPU model + event model into WHPX partition/vCPU operations and back.
- **Risks:**
- Error handling is mixed: some failures abort/pause VM, others warn and continue (possible degraded correctness without immediate hard fail).
- Single-step/debug logic relies on TF/INT1 emulation with documented corner cases (flags instructions, exception stepping, guest debugger interference).
- Legacy vs modern WHP API split (`WHv*State` vs legacy calls) increases compatibility complexity.
- Unsupported MSR behavior depends on runtime policy; wrong defaults can mask guest bugs or cause unexpected #GP.
- Frequent register synchronization and emulation paths are sensitive to stale state (`cpu->vcpu_dirty`, exit-context assumptions).
- **Study notes:**
- Start reading from `whpx_accel_init` (partition capability/property setup), then `whpx_init_vcpu`, then `whpx_vcpu_run`.
- For guest-visible behavior issues, focus on `MsrAccess`, `Cpuid`, and `Exception` cases in `whpx_vcpu_run`.
- For performance tuning, inspect feature/property toggles (irqchip mode, synthetic features, separate security domain).

## `sources/virtualization-containers/qemu/target/i386/whpx/whpx-apic.c`
- **Purpose:** WHPX LAPIC/APIC integration layer, including APIC state serialization and MSI interrupt injection.
- **Important symbols/config:**
- `struct whpx_lapic_state` mirrors hypervisor interrupt-controller state layout.
- `whpx_put_apic_state` / `whpx_get_apic_state` translate between `APICCommonState` and WHPX layout.
- `apic_set_base_check` enforces legal xAPIC/x2APIC state transitions.
- `whpx_send_msi` builds `WHV_INTERRUPT_CONTROL` and injects via `WHvRequestInterrupt`.
- Registers type `"whpx-apic"` and hooks class ops (`set_base`, `set_tpr`, `send_msi`, etc.).
- **Dependencies:** QEMU APIC internals, MSI helpers, WHPX interrupt-controller APIs (`WHvSet/GetVirtualProcessorInterruptControllerState2`).
- **Integration role:** Keeps QEMU LAPIC model consistent with WHPX kernel irqchip emulation and handles interrupt delivery path.
- **Risks:**
- Several hard-fail `abort()` calls on APIC state API failure can terminate process.
- Assumes register mapping/layout correctness; mismatch could corrupt interrupt behavior.
- `whpx_apic_external_nmi` and `vapic_base_update` are stubs.
- **Study notes:** Key file when debugging IRQ routing, x2APIC transitions, MSI delivery failures.

## `sources/virtualization-containers/qemu/target/i386/whpx/whpx-cpu-legacy.c`
- **Purpose:** Legacy-WHPX CPUID filtering/emulation helper for older Windows/WHP capability sets.
- **Important symbols/config:**
- `whpx_get_supported_cpuid_legacy` masks host CPUID leaves to a curated supported set.
- `cache_host_xcr0` + `supported_xcr0` determine XSAVE-related exposure from host `xgetbv`.
- Dynamically clears features when unsupported by WHPX (`INVPCID`, `RDTSCP`, `XSAVES`).
- **Dependencies:** Host CPUID/XCR0 helpers (`host_cpuid`, `xgetbv_low`), WHPX capability queries via `whpx_has_*`.
- **Integration role:** Fallback capability surface used when modern WHP CPUID output API is unavailable.
- **Risks:**
- Feature mask drift risk as new CPU features appear; stale filtering can under/over-expose capabilities.
- Incorrect XSAVE/XCR0 handling can break guest SIMD/extended-state expectations.
- **Study notes:** Compare this path with `whpx_get_supported_cpuid` in `whpx-all.c` to understand modern vs legacy behavior differences.

## `sources/virtualization-containers/qemu/target/i386/whpx/whpx-i386.h`
- **Purpose:** Public interface for WHPX i386-specific capability/query helpers.
- **Important symbols/config:** Declares `whpx_get_supported_cpuid`, `whpx_get_supported_msr_feature`, legacy CPUID helper, and capability probes (`whpx_has_xsave/xsaves/rdtscp/invpcid`).
- **Dependencies:** Used by WHPX i386 sources and emulation helpers.
- **Integration role:** Keeps cross-file contracts explicit between core WHPX runtime and legacy/capability modules.
- **Risks:** Header/API drift can cause subtle compile-time or behavior mismatches if implementations change without synchronized declarations.
- **Study notes:** Use as quick map of WHPX feature-query entry points before diving into implementation files.

