# Research: sources/virtualization-containers/qemu/target/i386/tcg/system/excp_helper.c

Source group: `group-036721-4feb908c38c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/target/i386/tcg/system/bpt_helper.c`
- **Purpose**: Implements x86 debug-register-driven breakpoints/watchpoints for system TCG, including DR6/DR7 semantics, I/O breakpoints, and #DB delivery.
- **Important symbols/config**:
  - `cpu_x86_update_dr7()`: central DR7 reprogramming path; optimizes enable-bit-only changes.
  - `check_hw_breakpoints()`: computes DR6 hit bits and whether any enabled BP matched.
  - `breakpoint_handler()`: bridges watchpoint/breakpoint hits to `EXCP01_DB`.
  - `helper_get_dr()/helper_set_dr()`: DRx guest access semantics, including `CR4_DE`, `DR7_GD`, reserved-bit checks.
  - `helper_bpt_io()`: port-range overlap check for `DR7_TYPE_IO_RW`, sets DR6 + raises #DB.
- **Dependencies**: `cpu_breakpoint_insert/remove`, `cpu_watchpoint_insert/remove`, CPU exception helpers, `HF_IOBPT_MASK`, DR bit macros from x86 CPU headers.
- **Integration role**: Connects architectural debug state (`env->dr[]`) to QEMU core breakpoint/watchpoint infrastructure and interrupt/exception flow.
- **Risks**:
  - Subtle correctness around delayed #DB is explicitly marked FIXME (`INHIBIT_IRQ`, STI behavior, ICEBP fusion).
  - DR7 optimization path is bit-manipulation heavy; regressions can silently desync installed breakpoints vs DR state.
- **Study notes**: Trace DR7 changes through `cpu_x86_update_dr7()` and confirm when `HF_IOBPT_MASK` is set/cleared; this flag gates I/O breakpoint checks outside this file.

---

### `sources/virtualization-containers/qemu/target/i386/tcg/system/excp_helper.c`
- **Purpose**: Core x86 address translation + TLB fill path for system TCG, including page-walk, protection checks, stage-2 nested translation, and fault synthesis.
- **Important symbols/config**:
  - `mmu_translate()`: full walk for non-PAE/PAE/long mode (+LA57), page sizes, NX/SMEP/SMAP/PKU/PKS logic, A/D bit setting.
  - `ptw_translate()/ptw_ldl()/ptw_ldq()/ptw_setl()`: page-table memory access helpers, with atomic/set-slow fallback.
  - `TranslateFault{exception_index,error_code,cr2,stage2}` + `raise_stage2()`: guest #PF vs SVM nested page fault (NPF) routing.
  - `get_physical_address()`: selects translation mode by `mmu_idx`, `CR0.PG`, nested mode flags.
  - `x86_cpu_tlb_fill()`: installs TLB entry or raises exception/vmexit.
- **Dependencies**: TCG MMU probing (`probe_access_full_mmu`), TLB APIs, x86 paging mode helpers/macros, SVM VMCB writes for nested faults.
- **Integration role**: Hot-path MMU backend for memory accesses/instruction fetches; drives architectural faults and virtualization exits.
- **Risks**:
  - Extremely stateful control flow with restarts (`restart_*`, `restart_all`) is prone to subtle race/ordering bugs.
  - Protection-bit composition across stage1/stage2 + PKU/PKS is easy to regress.
  - Canonical-address checks only in certain paths; wrong `mmu_idx` plumbing can misclassify faults.
- **Study notes**: Validate fault-code generation tables (`PG_ERROR_*`) per access type; nested translation (`MMU_NESTED_IDX`) behavior is key for SVM correctness.

---

### `sources/virtualization-containers/qemu/target/i386/tcg/system/fpu_helper.c`
- **Purpose**: Minimal system-side handling of x87 FERR signaling/IGNNE state.
- **Important symbols/config**:
  - Global `ferr_irq`.
  - `x86_register_ferr_irq()`, `fpu_check_raise_ferr_irq()`.
  - `cpu_set_ignne()/cpu_clear_ignne()` manipulating `HF2_IGNNE_MASK`.
- **Dependencies**: IRQ core (`qemu_irq_raise/lower`), BQL locking, `first_cpu`.
- **Integration role**: Models chipset-visible floating-point error interrupt behavior and IGNNE suppression semantics.
- **Risks**:
  - Uses global IRQ and `first_cpu`; multi-CPU assumptions are implicit.
  - Comment notes modeling simplification (no explicit FERR# pin object), so chipset fidelity is intentionally approximate.
- **Study notes**: Check callers of `cpu_set_ignne()` (port F0h path) to understand full lifecycle of IGNNE and IRQ deassertion.

---

### `sources/virtualization-containers/qemu/target/i386/tcg/system/meson.build`
- **Purpose**: Build wiring for i386 TCG system-only helper sources.
- **Important symbols/config**:
  - `i386_system_ss.add(when: ['CONFIG_TCG', 'CONFIG_SYSTEM_ONLY'], if_true: files(...))`.
  - Includes `tcg-cpu.c`, `smm_helper.c`, `excp_helper.c`, `bpt_helper.c`, `misc_helper.c`, `fpu_helper.c`, `svm_helper.c`, `seg_helper.c`.
- **Dependencies**: Meson feature flags `CONFIG_TCG` and `CONFIG_SYSTEM_ONLY`.
- **Integration role**: Ensures these helpers are compiled only for system emulation with TCG backend.
- **Risks**: Misconfigured file list or conditions can silently drop critical runtime behavior.
- **Study notes**: Good starting point to scope “system TCG x86 helper” surface area.

---

### `sources/virtualization-containers/qemu/target/i386/tcg/system/misc_helper.c`
- **Purpose**: Assorted privileged/system helpers: port I/O ops, CR writes, MSR read/write, TLB/page flush, HLT/MWAIT/MONITOR behavior.
- **Important symbols/config**:
  - Port helpers: `helper_out{b,w,l}` / `helper_in{b,w,l}` to `address_space_io`.
  - `helper_write_crN()`: CR0/3/4/8 update paths + SVM intercept/error checks.
  - `helper_wrmsr()/helper_rdmsr()`: large MSR switch tables, feature-gated fields, APIC MSR bridging.
  - `helper_hlt()`, `helper_mwait()`, `helper_monitor()`.
- **Dependencies**: APIC APIs, TLB flush, SVM intercept helpers, memory/address-space APIs, BQL for APIC accesses.
- **Integration role**: Implements many architecturally visible privileged instructions for system emulation.
- **Risks**:
  - Large MSR switch is high-maintenance; unknown MSRs often silently ignored (`/* XXX: exception? */`).
  - Some behaviors are marked incomplete/approximate (`mwait` comment).
  - Feature-bit gating is correctness-critical (e.g., EFER update mask, CR4 reserved bits).
- **Study notes**: Map each MSR case to architectural docs/tests; unknown/default handling policy is a likely compatibility lever.

---

### `sources/virtualization-containers/qemu/target/i386/tcg/system/seg_helper.c`
- **Purpose**: System control-flow/interrupt/segmentation helpers: `SYSCALL`, interrupt dispatch, halt resume logic, I/O permission bitmap checks.
- **Important symbols/config**:
  - `helper_syscall()`: 32/64-bit syscall entry setup via STAR/LSTAR/CSTAR/FMAsk behavior.
  - `x86_cpu_do_interrupt()`, `x86_cpu_exec_interrupt()`, `x86_cpu_exec_halt()`.
  - `handle_even_inj()` writes SVM event injection fields in VMCB.
  - `helper_check_io()`: TSS I/O bitmap permission enforcement.
- **Dependencies**: APIC polling/interrupt paths, SVM intercept machinery, descriptor/segment loaders, physical VMCB accessors.
- **Integration role**: Main glue from pending interrupt flags and exception state to actual architectural delivery.
- **Risks**:
  - Interrupt ordering/determinism is delicate; code intentionally services one request per call for icount determinism.
  - TSS bitmap bounds/type checks must stay strict to avoid privilege escapes.
- **Study notes**: Follow `x86_cpu_pending_interrupt()` caller chain to see how this file participates in the CPU run loop.

---

### `sources/virtualization-containers/qemu/target/i386/tcg/system/smm_helper.c`
- **Purpose**: Enter/exit System Management Mode: save CPU state to SMRAM on SMI, restore on RSM for 32-bit and 64-bit formats.
- **Important symbols/config**:
  - Save paths: `sm_state_init_32()`, `sm_state_init_64()`.
  - Restore paths: `rsm_load_regs_32()`, `rsm_load_regs_64()`.
  - Control: `do_smm_enter()`, `helper_rsm()`.
  - Uses `env->smbase + 0x8000` save state area, revision ID handling.
- **Dependencies**: Physical memory read/write helpers, CR/DR/segment update helpers, logging, CPUID long-mode capability bits.
- **Integration role**: Implements architectural SMM transitions and state image layout used by firmware/guest.
- **Risks**:
  - Magic offsets are spec-derived and brittle; any mismatch breaks firmware compatibility.
  - Comment flags ambiguity around offset `0x7ed0` (BNDCFGS vs reserved), indicating spec/documentation tension.
- **Study notes**: Cross-check save/restore offsets pairwise; they must stay perfectly symmetric per mode.

---

### `sources/virtualization-containers/qemu/target/i386/tcg/system/svm_helper.c`
- **Purpose**: AMD SVM virtualization instruction/emulation core (`VMRUN`, `VMLOAD`, `VMSAVE`, `STGI/CLGI`) and vmexit/intercept handling.
- **Important symbols/config**:
  - Segment state serializers: `svm_save_seg()`, `svm_load_seg()`, `svm_load_seg_cache()`.
  - `helper_vmrun()`: validates VMCB/controls, saves host to HSAVE, loads guest, configures intercepts/NPT/TSC offset/event injection.
  - `cpu_svm_check_intercept_param()` + `cpu_svm_has_intercept()`: intercept bitmap/MSRPM/IOPM enforcement.
  - `cpu_vmexit()` and `do_vmexit()`: guest->host transition and state restoration.
  - Virtual GIF/vmload-vmsave helpers (`virtual_gif_enabled`, `virtual_vm_load_save_enabled`).
- **Dependencies**: VMCB struct layout/macros, CR/DR/segment helpers, TLB flush APIs, nested MMU index, logging and cpu loop exit.
- **Integration role**: Central SVM execution state machine integrating CPU core, MMU, interrupts, and control intercepts.
- **Risks**:
  - Very high complexity with many architectural invariants; invalid-state checks are numerous but still partial (`FIXME` notes remain).
  - Security/correctness sensitive: bad intercept filtering (MSRPM/IOPM) can leak privileged operations.
  - Host/guest state restoration ordering is critical (CR/EFER/segments/flags).
- **Study notes**: Build a transition diagram (`VMRUN` -> guest -> `cpu_vmexit` -> `do_vmexit`) and annotate which fields live in HSAVE vs VMCB control/save areas.

---

### `sources/virtualization-containers/qemu/target/i386/tcg/system/tcg-cpu.c`
- **Purpose**: TCG system-emulation-specific CPU realization and memory address-space setup.
- **Important symbols/config**:
  - `tcg_cpu_realizefn()`: constructs `cpu_as_root` container, aliases system memory (`cpu_as_mem`), initializes MEM and SMM address spaces.
  - `tcg_cpu_machine_done()`: late-resolves `/machine/smram` and overlays it into CPU root AS with higher priority.
- **Dependencies**: QOM object path resolution, memory region APIs, `cpu_address_space_init`, machine-init notifier.
- **Integration role**: Provides foundational memory topology needed by x86 system helpers (notably SMM SMRAM overlay).
- **Risks**:
  - Realize order is explicitly critical; reordering can break feature defaults (`ucode_rev`, `phys_bits`) or vCPU init assumptions.
  - Optional `/machine/smram` path means behavior depends on machine wiring.
- **Study notes**: Understand region priority layering (`cpu_as_mem` priority 0 vs SMRAM overlay priority 1) to reason about SMM memory visibility.

