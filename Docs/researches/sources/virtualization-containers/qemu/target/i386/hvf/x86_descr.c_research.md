# Research: sources/virtualization-containers/qemu/target/i386/hvf/x86_descr.c

Source group: `group-036712-836a644941f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/target/i386/hvf/README.md`
- **Purpose**: Provenance note for QEMU’s x86 HVF backend; states it was adapted from Veertu `vdhh` plus QEMU-specific refactors.
- **Important points**: Mentions CPU state/layout adaptation, `address_space_rw` API migration, removal of `apic_page`/Hyper-V parts, and looser BQL use.
- **Dependencies**: Historical dependency on Veertu codebase and QEMU internal CPU/memory APIs.
- **Integration role**: Context file for maintainers reviewing behavior differences vs upstream/original HVF code.
- **Risks / study notes**: “More relaxed bql_lock” is a concurrency hotspot to audit when debugging racey VM-exit/state issues.

---

### `sources/virtualization-containers/qemu/target/i386/hvf/hvf-cpu.c`
- **Purpose**: Registers/initializes HVF-specific x86 CPU accel class and per-CPU initialization hooks.
- **Important symbols/config**:
  - `hvf_cpu_max_instance_init`: sets CPUID min levels from `hvf_get_supported_cpuid`.
  - `hvf_cpu_xsave_init`: one-time XSAVE layout offsets from CPUID leaf `0xD`.
  - `hvf_cpu_instance_init`: host CPU init + max-features init + XSAVE init.
  - `hvf_cpu_accel_type_info`: type registration for `ACCEL_CPU_NAME("hvf")`.
- **Dependencies**: `host-cpu` helpers, QEMU type system, `hvf_get_supported_cpuid`, global `x86_ext_save_areas`.
- **Integration role**: Entry point connecting generic QEMU x86 CPU model with HVF-specific capability filtering/layout.
- **Risks / study notes**: `assert(esa->size == sz)` can hard-abort on unexpected host/definition mismatch; XSAVE init is static-guarded and global, so cross-CPU consistency assumptions matter.

---

### `sources/virtualization-containers/qemu/target/i386/hvf/hvf-i386.h`
- **Purpose**: Public HVF i386 interface declarations used across backend files.
- **Important symbols/config**: `hvf_get_supported_cpuid`, `hvf_handle_io`, MSR simulation hooks, `hvf_inject_interrupt`.
- **Dependencies**: `CPUState` / `CPUArchState` types from QEMU x86 core.
- **Integration role**: Lightweight contract boundary between VM-exit core (`hvf.c`) and helper modules (`x86_cpuid.c`, interrupt path).
- **Risks / study notes**: Minimal API surface; most behavior hidden in C files, so call-site assumptions must be traced carefully.

---

### `sources/virtualization-containers/qemu/target/i386/hvf/hvf.c`
- **Purpose**: Core HVF execution engine for x86: vCPU init, VMCS control setup, VM-exit dispatch/emulation, run loop.
- **Important symbols/config**:
  - Init path: `hvf_arch_init_vcpu`, VMX capability reads, VMCS control programming (`PIN/PROC/PROC2/ENTRY`), native MSR passthrough enable.
  - Runtime loop: `hvf_arch_vcpu_exec` (`hv_vcpu_run_until` + `hvf_handle_vmexit`).
  - Exit handlers: I/O, EPT faults, CPUID, XSETBV, MSR access, CR access, task switch, triple fault, interrupt windows.
  - Migration guard: `invtsc_mig_blocker` when `CPUID_APM_INVTSC` is exposed.
- **Dependencies**: Apple Hypervisor.framework (`hv.h`, `hv_vmx.h`), QEMU APIC/interrupt/memory subsystems, x86 emulator/decoder modules, VMCS constants/helpers.
- **Integration role**: Main glue between HVF kernel API and QEMU device/CPU emulation semantics.
- **Risks / study notes**:
  - Many `abort()` paths (capability read failures, unexpected vector types, some MSRs), which can terminate process instead of graceful failure.
  - Debug features explicitly unsupported (`-ENOSYS` breakpoints).
  - `hvf_arch_get_default/max_ipa_bit_size` are `g_assert_not_reached()` (dead/unimplemented hooks).
  - EPT/MMIO handling relies on decode+emulate fallback; correctness depends on emulator coverage.
  - CPUID virtualization intentionally leaves hypervisor signature empty for `0x40000000`.

---

### `sources/virtualization-containers/qemu/target/i386/hvf/meson.build`
- **Purpose**: Build wiring for x86 HVF sources.
- **Important symbols/config**: Adds files to `i386_system_ss` only when `[hvf, 'CONFIG_HVF']` is true.
- **Dependencies**: Meson conditionals and global `hvf` feature option.
- **Integration role**: Compile-time gate for backend inclusion on supported targets.
- **Risks / study notes**: Missing file in this list breaks HVF backend link; this list defines effective module boundary.

---

### `sources/virtualization-containers/qemu/target/i386/hvf/panic.h`
- **Purpose**: Simple panic/assertion macros used by legacy HVF code.
- **Important symbols/config**: `VM_PANIC`, `VM_PANIC_ON`, `VM_PANIC_EX`, `VM_PANIC_ON_EX` (`printf` + `abort`).
- **Dependencies**: libc `printf`, `abort`.
- **Integration role**: Fast-fail mechanism in lower-level task/descriptor paths.
- **Risks / study notes**: Not integrated with QEMU error/reporting framework; abrupt process abort may be harsh for production use.

---

### `sources/virtualization-containers/qemu/target/i386/hvf/vmcs.h`
- **Purpose**: VMCS field encodings, exit reasons, bit masks, and control constants for VMX/HVF interactions.
- **Important symbols/config**:
  - Field encodings (`VMCS_GUEST_*`, `VMCS_HOST_*`, control/read-only areas).
  - Exit reasons (`EXIT_REASON_*`) and qualification bit macros.
  - Interrupt/vectoring/interruptibility masks.
  - Control bits for pin/procbased/procbased2.
- **Dependencies**: Intel VMX model, Hypervisor.framework VMX APIs.
- **Integration role**: Shared constant layer for all VMCS reads/writes and VM-exit decoding.
- **Risks / study notes**: Critical correctness surface; any wrong encoding/mask gives silent misbehavior. Good candidate for cross-check against Intel SDM/HVF headers when upgrading.

---

### `sources/virtualization-containers/qemu/target/i386/hvf/vmx.h`
- **Purpose**: Inline VMX/HVF helper primitives for register/VMCS access and CR/interruptibility mode transitions.
- **Important symbols/config**:
  - Accessors: `rreg/wreg`, `rvmcs/wvmcs`, `cap2ctrl`.
  - Mode/state helpers: `enter_long_mode`, `exit_long_mode`, `macvm_set_cr0`, `macvm_set_cr4`, `macvm_set_rip`.
  - Interruptibility helpers: `vmx_set/clear_nmi_blocking`, window-exiting controls.
- **Dependencies**: Hypervisor.framework calls, VMCS constants, QEMU memory API (`address_space_read`) for PDPTE loading.
- **Integration role**: Low-level abstraction used everywhere (`hvf.c`, segment/task code, register sync).
- **Risks / study notes**:
  - `rvmcs/wvmcs` do not check return codes.
  - `macvm_set_rip` has explicit `BUG` comment regarding overlap semantics.
  - CR transitions include TLB invalidation and LMA/LME logic; subtle bugs here affect paging/long mode correctness.

---

### `sources/virtualization-containers/qemu/target/i386/hvf/x86.c`
- **Purpose**: x86 mode/descriptor helper functions used by instruction emulation and task-switch logic.
- **Important symbols/config**:
  - Descriptor read/write: `x86_read_segment_descriptor`, `x86_write_segment_descriptor`, `x86_read_call_gate`.
  - Mode checks: protected/real/v8086/long/paging/PAE.
  - Address linearization: `linear_addr`, `linear_addr_size`, `linear_rip`.
- **Dependencies**: VMCS via `rvmcs`, memory helpers (`x86_read_mem_priv`/`x86_write_mem_priv`), segment descriptor utilities.
- **Integration role**: Supplies architectural queries required during VM-exit emulation fallback.
- **Risks / study notes**:
  - `x86_is_la57` hardcoded `false` (no 5-level paging support path here).
  - Descriptor limit checks are sensitive; boundary behavior should be validated against architectural rules.

---

### `sources/virtualization-containers/qemu/target/i386/hvf/x86_cpuid.c`
- **Purpose**: HVF-specific CPUID filtering/exposure policy based on host capabilities and HVF VMX capabilities.
- **Important symbols/config**:
  - `cache_host_xcr0` and `supported_xcr0`.
  - `hvf_get_supported_cpuid(func, idx, reg)` leaf-by-leaf masking.
  - Special handling for leaves `0`, `1`, `6`, `7`, `0xD`, `0x80000001`, `0x80000007`.
- **Dependencies**: host CPUID (`host_cpuid`), OSXSAVE state (`xgetbv_low`), HVF capability reads (`hv_vmx_read_capability`), QEMU CPUID bit macros.
- **Integration role**: Central capability gate used by CPU init and CPUID VM-exit handling.
- **Risks / study notes**:
  - Security/compat correctness depends on conservative masking.
  - Unsupported leaves return `0` in this helper; callers must preserve behavior expectations.
  - INVPCID/RDTSCP/XSAVES exposure depends on both CPUID and VMX capability checks.

---

### `sources/virtualization-containers/qemu/target/i386/hvf/x86_descr.c`
- **Purpose**: Conversion and access helpers between VMCS segment representation and x86 descriptor structures.
- **Important symbols/config**:
  - `vmx_segment_fields[]` maps `X86Seg` to VMCS selector/base/limit/ar fields.
  - Read/write helpers for segment selector/base/limit/ar and full descriptors.
  - Conversion helpers: `x86_segment_descriptor_to_vmx`, `vmx_segment_to_x86_descriptor`.
- **Dependencies**: VMCS access helpers (`rvmcs/wvmcs`), descriptor bit helpers (`x86_segment_base/limit` etc).
- **Integration role**: Used by register sync and task-switch paths to keep VMCS and QEMU descriptor semantics aligned.
- **Risks / study notes**: Access-rights packing/unpacking is bit-sensitive; descriptor bugs often manifest as ring/mode faults later.

---

### `sources/virtualization-containers/qemu/target/i386/hvf/x86_descr.h`
- **Purpose**: Interface header for VMX segment descriptor utilities.
- **Important symbols/config**: `vmx_segment` struct and APIs for reading/writing segments and converting descriptor formats.
- **Dependencies**: `emulate/x86.h` for `CPUState`, `X86Seg`, descriptor types.
- **Integration role**: Shared contract between `x86_descr.c`, `x86hvf.c`, `x86_task.c`, and VM-exit emulation helpers.
- **Risks / study notes**: Declares `vmx_write_segment_base` but implementation is not in the provided file set; verify elsewhere during full-codebase audit.

---

### `sources/virtualization-containers/qemu/target/i386/hvf/x86_task.c`
- **Purpose**: Implements (partial) hardware task-switch emulation for VM exits.
- **Important symbols/config**:
  - TSS state transfer: `save_state_to_tss32`, `load_state_from_tss32`, `task_switch_32`.
  - Main handler: `vmx_handle_task_switch(...)`.
  - Busy-bit/NT handling and TR descriptor update.
- **Dependencies**: Descriptor/memory helpers, VMCS access, register load/store (`hvf_load_regs` / `hvf_store_regs`), APIC/QEMU CPU structures.
- **Integration role**: Called from `hvf_handle_vmexit` on `EXIT_REASON_TASK_SWITCH`.
- **Risks / study notes**:
  - Explicit TODO; only 32-bit TSS path implemented, 16-bit path panics.
  - Uses panic/abort on some faults (`VM_PANIC("emulate_ts")`), not full architectural exception path.
  - Gate validation logic is limited; correctness for corner cases should be tested with legacy OS guests.

---

### `sources/virtualization-containers/qemu/target/i386/hvf/x86_task.h`
- **Purpose**: Public declaration for task-switch handler.
- **Important symbols/config**: `vmx_handle_task_switch(...)`.
- **Dependencies**: x86 selector/event types.
- **Integration role**: Small API used by VM-exit dispatcher.
- **Risks / study notes**: Single-function surface; behavior complexity is entirely in implementation file.

---

### `sources/virtualization-containers/qemu/target/i386/hvf/x86hvf.c`
- **Purpose**: Synchronization layer between QEMU `CPUX86State` and HVF vCPU state (regs, segments, MSRs, XSAVE), plus interrupt injection/event processing helpers.
- **Important symbols/config**:
  - Segment conversion: `hvf_set_segment`, `hvf_get_segment`, `hvf_put_segments`, `hvf_get_segments`.
  - XSAVE/MSR sync: `hvf_put_xsave/get_xsave`, `hvf_put_msrs/get_msrs`.
  - Full sync entry points: `hvf_arch_put_registers`, `hvf_arch_get_registers`.
  - Interrupt flow: `hvf_inject_interrupts`, `hvf_process_events`, `vmx_clear_int_window_exiting`.
- **Dependencies**: Hypervisor.framework reg/MSR/FP APIs, VMCS helpers, APIC/pic interrupt functions, QEMU CPU interrupt flags.
- **Integration role**: Core state marshalling used before/after guest execution and for event reinjection.
- **Risks / study notes**:
  - Writes DR0..DR7 directly; hardware/debug semantics may diverge from full emulation expectations.
  - Interrupt injection depends on precise `env` bookkeeping from VM-exit path; stale flags can cause missed/repeated injection.
  - Some MSR flows mix native MSR support and software handling; trap configuration must stay consistent.

---

### `sources/virtualization-containers/qemu/target/i386/hvf/x86hvf.h`
- **Purpose**: Header exposing HVF x86 state-sync and interrupt/event APIs.
- **Important symbols/config**: register load/store, XSAVE/MSR sync, interrupt injection/processing, TPR/int-window helpers.
- **Dependencies**: `cpu.h`, `x86_descr.h`.
- **Integration role**: Shared interface used by `hvf.c` and task/descriptor modules.
- **Risks / study notes**: Thin declaration layer; keep in sync with implementation when adding new synchronization fields.

