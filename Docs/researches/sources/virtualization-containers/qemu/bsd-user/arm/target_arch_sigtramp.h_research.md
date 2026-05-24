# Research: sources/virtualization-containers/qemu/bsd-user/arm/target_arch_sigtramp.h

Source group: `group-036090-980c3b4aedde`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/bsd-user/arm/signal.c`

- **Purpose:** ARM/FreeBSD user-mode signal ABI bridge: builds signal frames, saves/restores CPU/VFP context, and prepares sigreturn path.
- **Important symbols/configuration:**
  - `set_sigtramp_args()`: sets handler call ABI (`r0/r1/r2/r5`, `pc`, `sp`, `lr`) and Thumb bit from handler LSB.
  - `get_vfpcontext()`: serializes 32 VFP D regs + `fpscr` into `sf_vfp`; records `mc_vfp_size/mc_vfp_ptr`.
  - `get_mcontext()`: snapshots GPRs/CPSR; optionally clears return (`TARGET_MC_GET_CLEAR_RET`); zeroes VFP pointer/size per FreeBSD behavior.
  - `setup_sigframe_arch()`: composes full frame (`mcontext` + VFP blob).
  - `set_mcontext()`: validates CPSR/user-mode constraints, restores GPRs/PC, optionally loads VFP from user pointer, writes CPSR user/exec bits.
  - `get_ucontext_sigreturn()`: maps sigframe address to ucontext pointer.
- **Dependencies:**
  - `CPUARMState`, CPSR helpers (`cpsr_read/cpsr_write`), VFP helpers (`aa32_vfp_dreg`, `vfp_get_fpscr`, `vfp_set_fpscr`).
  - Target ABI structs from `target_arch_signal.h`.
  - User memory helpers (`lock_user`, `__get_user`, `unlock_user`, `memcpy_to_target` path indirectly via tramp setup elsewhere).
- **Integration role:** Core architecture hooks used by bsd-user signal delivery and `sigreturn`; couples trap/syscall layer to FreeBSD ARM signal frame format.
- **Risks:**
  - Endianness/size handling: mostly swapped writes; VFP restore path reads `fpscr` via `__get_user` without explicit `tswap32` in this file.
  - Strict CPSR validation may reject borderline user contexts.
  - Pointer arithmetic for `mc_vfp_ptr` relies on frame layout assumptions.
  - `unlock_user(..., sizeof(target_ucontext_t))` size argument appears unrelated to `sizeof(*vfp)`; worth verifying intent.
- **Study notes:** Compare against referenced FreeBSD `exec_machdep.c`/`machdep.c` to confirm exact VFP swap semantics and unlock-size contract.

---

## `sources/virtualization-containers/qemu/bsd-user/arm/target.h`

- **Purpose:** Tiny ARM target-common hook for argument register pairing policy.
- **Important symbols/configuration:** `regpairs_aligned()` returns `true` (EABI 64-bit arg “lumping” alignment).
- **Dependencies:** None beyond shared headers including this target hook.
- **Integration role:** Influences syscall argument marshaling logic in common bsd-user code.
- **Risks:** If ABI expectation differs for specific binaries/ABIs, argument decoding can break.
- **Study notes:** Locate all callsites of `regpairs_aligned()` to see concrete effect on vararg/syscall packing.

---

## `sources/virtualization-containers/qemu/bsd-user/arm/target_arch.h`

- **Purpose:** ARM bsd-user arch interface declarations (TLS accessors).
- **Important symbols/configuration:** `target_cpu_set_tls()`, `target_cpu_get_tls()`.
- **Dependencies:** `qemu.h`, `target/arm/cpu-features.h`, `CPUARMState`.
- **Integration role:** Shared contract used by sysarch emulation and CPU-specific implementation file.
- **Risks:** Minimal; header/API drift would break sysarch path.
- **Study notes:** Pair with `target_arch_cpu.c` and `target_arch_sysarch.h` for end-to-end TLS flow.

---

## `sources/virtualization-containers/qemu/bsd-user/arm/target_arch_cpu.c`

- **Purpose:** Implements ARM TLS register read/write for FreeBSD `sysarch` operations.
- **Important symbols/configuration:**
  - `target_cpu_set_tls()`: writes secure (`tpidrurw_s/tpidruro_s`) or normal (`tpidr_el[0]/tpidrro_el[0]`) CP15 slots.
  - `target_cpu_get_tls()`: reads secure or normal read-only TLS slot.
  - Branching via `access_secure_reg(env)`.
- **Dependencies:** ARM CPU state layout (`env->cp15.*`), secure-reg access helper.
- **Integration role:** Backend for `ARM_SET_TP`/`ARM_GET_TP` in sysarch emulation.
- **Risks:** Using read-only slot for set/get may diverge from some runtime assumptions; secure/non-secure split correctness depends on `access_secure_reg()`.
- **Study notes:** Validate against FreeBSD ARM TLS ABI expectations (which TP register userspace expects).

---

## `sources/virtualization-containers/qemu/bsd-user/arm/target_arch_cpu.h`

- **Purpose:** Inline ARM CPU init/loop/clone/reset logic for bsd-user execution.
- **Important symbols/configuration:**
  - `target_cpu_init()`: loads CPSR + GPRs from `target_pt_regs`.
  - `target_cpu_loop()`: main trap dispatcher handling UDEF/SWI/abort/debug/atomic/etc.
  - SWI path decodes FreeBSD syscall conventions (`syscall`, `__syscall`, default), calls `do_freebsd_syscall`, sets carry + return value semantics, handles `EJUSTRETURN`/`ERESTART`.
  - Abort path maps FSR classes to `SIGBUS`/`SIGSEGV` codes.
  - `target_cpu_clone_regs()`: child gets `r0=0`, optional new SP.
- **Dependencies:**
  - CPU exec APIs (`cpu_exec*`, `qemu_process_cpu_events`), signal helpers (`force_sig_fault`, `process_pending_signals`).
  - FreeBSD syscall constants and helper functions/macros (`TARGET_FREEBSD_NR_*`, `get_user_s32`).
- **Integration role:** Central user-mode ARM runtime loop connecting translated execution, syscall emulation, and host signal injection.
- **Risks:**
  - Syscall argument extraction from stack is fragile to ABI mismatch or bad user SP.
  - FSR decoding assumes no LPAE in user-only path comment; misconfiguration could misclassify faults.
  - Error threshold `-515` convention must stay aligned with errno model.
- **Study notes:** High-value file for behavioral debugging; trace SWI decode and fault mapping first when guest behavior diverges.

---

## `sources/virtualization-containers/qemu/bsd-user/arm/target_arch_elf.h`

- **Purpose:** ARM ELF personality for bsd-user: loader constants, arch checks, and ELF auxv HWCAP/HWCAP2 synthesis.
- **Important symbols/configuration:**
  - ELF identity macros (`ELFCLASS32`, `ELFDATA2LSB`, `EM_ARM`), `ELF_ET_DYN_LOAD_ADDR=0x500000`.
  - `ELF_HWCAP`/`ELF_HWCAP2` backed by `get_elf_hwcap()`/`get_elf_hwcap2()`.
  - Feature mapping macros `GET_FEATURE`/`GET_FEATURE_ID`.
  - Enumerated ARM HWCAP/HWCAP2 bit definitions.
- **Dependencies:** `thread_cpu`, `ARM_CPU()`, `arm_feature()`, `cpu_isar_feature()`, ARM feature IDs.
- **Integration role:** Determines what guest userspace “sees” in auxv; impacts libc/runtime dispatch and instruction selection.
- **Risks:**
  - Incorrect feature bits can trigger unsupported code paths or missed optimizations.
  - Static assumptions (always SWP/HALF/THUMB/FAST_MULT) may not match all emulated CPUs.
- **Study notes:** Cross-check against Linux/FreeBSD expected HWCAP semantics for ARMv7 userland compatibility.

---

## `sources/virtualization-containers/qemu/bsd-user/arm/target_arch_reg.h`

- **Purpose:** FreeBSD ARM register structure definitions and copy-out helper.
- **Important symbols/configuration:**
  - `target_reg_t`, `target_fp_reg_t`, `target_fpreg_t`.
  - `target_copy_regs()`: copies CPU state into `target_reg_t` with swapping.
- **Dependencies:** `CPUARMState`, `cpsr_read`, `tswapal`.
- **Integration role:** Used where ptrace/core-dump/status APIs require FreeBSD register layout.
- **Risks:** `target_copy_regs()` maps `regs->r[i] = env->regs[i + 1]` (skips `r0`), which may be intentional for this struct or an off-by-one risk.
- **Study notes:** Verify mapping against FreeBSD `sys/arm/include/reg.h` to confirm whether `r[0]` should represent `r0` or `r1`.

---

## `sources/virtualization-containers/qemu/bsd-user/arm/target_arch_signal.h`

- **Purpose:** ARM signal ABI constants and context/frame struct definitions.
- **Important symbols/configuration:**
  - Register index macros (`TARGET_REG_*`, `TARGET__NGREG=17`).
  - Signal trampoline sizing: `TARGET_INSN_SIZE=4`, `TARGET_SZSIGCODE=9*4`.
  - Stack size defaults: `TARGET_MINSIGSTKSZ`, `TARGET_SIGSTKSZ`.
  - `target_mcontext_vfp_t`, `target_mcontext_t`, `target_sigframe`.
  - `TARGET_SIGSTACK_ALIGN=8`.
- **Dependencies:** `cpu.h`, `target_os_ucontext.h`, ABI types.
- **Integration role:** Shared ABI contract for signal setup/restoration (`signal.c`, sigtramp builder).
- **Risks:** Structure size/layout drift breaks guest ABI and `mc_vfp_ptr` offset logic.
- **Study notes:** Keep synchronized with FreeBSD ARM ucontext/mcontext definitions.

---

## `sources/virtualization-containers/qemu/bsd-user/arm/target_arch_sigtramp.h`

- **Purpose:** Emits ARM sigtrampoline machine code into guest memory.
- **Important symbols/configuration:**
  - `setup_sigtramp(offset, sigf_uc, sys_sigreturn)` writes 9 instructions/words.
  - Code sequence: build `r0=sp+SIGF_UC`, invoke `sigreturn` via `swi`, fallback `exit`, infinite branch.
  - `G_STATIC_ASSERT(sizeof(sigtramp_code)==TARGET_SZSIGCODE)`.
  - Byte-order fixup with `tswap32s()` before `memcpy_to_target()`.
- **Dependencies:** syscall numbers (`TARGET_FREEBSD_NR_exit`), target memory copy routine, signal-frame offset constant input.
- **Integration role:** Required for user-space signal handler return path when `lr` points to trampoline.
- **Risks:** Immediate encoding limits (offset/add literal assumptions), wrong syscall numbers, or endianness mistakes can break all signal returns.
- **Study notes:** Useful to disassemble generated blob during debugging to verify expected ARM opcodes in guest memory.

---

## `sources/virtualization-containers/qemu/bsd-user/arm/target_arch_sysarch.h`

- **Purpose:** ARM `sysarch()` emulation dispatch + logging formatter.
- **Important symbols/configuration:**
  - `do_freebsd_arch_sysarch()`: handles `SYNC_ICACHE`, `DRAIN_WRITEBUF` as no-op; `SET_TP`/`GET_TP` via TLS helpers; default `-EINVAL`.
  - `do_freebsd_arch_print_sysarch()`: textual syscall trace output.
- **Dependencies:** `target_syscall.h` op constants, TLS APIs from `target_arch.h`, `gemu_log`.
- **Integration role:** Arch-specific extension point for generic syscall layer.
- **Risks:** No-op cache ops may hide guest expectations; unknown op logging string looks slightly malformed (`UNKNOWN OP: ... )` formatting).
- **Study notes:** Check whether any real workloads rely on stronger icache/writebuf semantics in emulation.

---

## `sources/virtualization-containers/qemu/bsd-user/arm/target_arch_thread.h`

- **Purpose:** Thread/process startup register setup helpers for ARM FreeBSD ABI.
- **Important symbols/configuration:**
  - `target_thread_set_upcall()`: aligns stack to 8 bytes, sets `sp/pc/r0`, user mode + Thumb bit from entry LSB.
  - `target_thread_init()`: zeroes pt_regs, sets CPSR/PC/SP/LR from image info; documents `r0/r1/r2` startup semantics and `ps_strings` limitation.
- **Dependencies:** `CPUARMState`, `target_pt_regs`, `image_info`, `cpsr_write`.
- **Integration role:** Used in exec/thread creation paths to establish initial guest CPU context.
- **Risks:** Wrong alignment/mode/Thumb handling causes immediate crashes at startup; `ps_strings` unsupported may affect process-title tooling behavior.
- **Study notes:** Confirm LR initialization choice vs FreeBSD crt expectations for both static and dynamic binaries.

---

## `sources/virtualization-containers/qemu/bsd-user/arm/target_arch_vmparam.h`

- **Purpose:** ARM virtual memory/process limit constants and small ABI helpers.
- **Important symbols/configuration:**
  - Size limits (`TARGET_MAXTSIZ`, `TARGET_MAXDSIZ`, stack limits, grow size).
  - Address-space markers (`TARGET_RESERVED_VA`, `TARGET_VM_MAXUSER_ADDRESS`, `TARGET_USRSTACK`).
  - Helpers: `get_sp_from_cpustate()` and `set_second_rval()` (`r1`).
- **Dependencies:** `cpu.h`, `CPUARMState`.
- **Integration role:** Feeds loader/syscall/runtime assumptions (stack top, resource defaults, syscall return register pair).
- **Risks:** Hardcoded address/limit values must match expected FreeBSD ARM userspace model; mismatches can impact mmap/stack behavior.
- **Study notes:** Compare constants with target FreeBSD version headers for drift.

---

## `sources/virtualization-containers/qemu/bsd-user/arm/target_syscall.h`

- **Purpose:** ARM syscall ABI register frame and architecture-specific syscall constants.
- **Important symbols/configuration:**
  - `struct target_pt_regs { abi_long uregs[17]; }` + register aliases (`ARM_r0..ARM_cpsr`).
  - `ARM_SYSCALL_BASE = 0`.
  - FreeBSD ARM `sysarch` op constants (`SYNC_ICACHE`, `DRAIN_WRITEBUF`, `SET_TP`, `GET_TP`).
  - Machine identity strings: `TARGET_HW_MACHINE="arm"`, `TARGET_HW_MACHINE_ARCH="armv7"`.
- **Dependencies:** ABI scalar typedefs from broader bsd-user headers.
- **Integration role:** Shared syscall/trap/register contract consumed by init, cpu loop, and sysarch handlers.
- **Risks:** Constant mismatches break syscall decoding and uname-like machine reporting.
- **Study notes:** This header anchors many cross-file assumptions; treat changes as ABI-sensitive.

