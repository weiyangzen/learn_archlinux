# Research: sources/virtualization-containers/qemu/linux-user/riscv/target_errno_defs.h

Source group: `group-036508-b5c4345d8c92`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/linux-user/riscv/Makefile.vdso`
- Purpose: Builds RISC-V linux-user replacement vDSO shared objects (`vdso-32.so`, `vdso-64.so`) for tests/packaging.
- Important symbols/config:
  - Includes `config-target.mak` from test build dir.
  - Shared `LDFLAGS`: `-nostdlib`, `-shared`, SONAME `linux-vdso.so.1`, explicit linker script `vdso.ld`, build-id/hash style.
  - Per-target ABI/ISA flags: `-mabi=ilp32d -march=rv32g` and `-mabi=lp64d -march=rv64g`.
- Dependencies: `vdso.S`, `vdso.ld`, `vdso-asmoffset.h`, host C compiler.
- Integration role: Produces architecture-specific vDSO binaries consumed by linux-user build flow.
- Risks: ABI/ISA flags and offset header must match signal frame layout; mismatch can break `rt_sigreturn` unwind/restore behavior.
- Study notes: The make target is standalone and mirrors Meson flow; useful for validating generated binaries quickly.

### FILE: `sources/virtualization-containers/qemu/linux-user/riscv/cpu_loop.c`
- Purpose: Main exception/syscall dispatch loop for RISC-V linux-user emulation plus main thread CPU init.
- Important symbols/config:
  - `cpu_loop(CPURISCVState *env)` handles trap numbers.
  - `RISCV_EXCP_U_ECALL`: advances `pc`, dispatches `do_syscall`, special-cases `TARGET_NR_riscv_flush_icache` as no-op success.
  - Uses `EF_RISCV_RVE` to select syscall-number register (`xT0` for RVE ABI, else `xA7`).
  - Handles restart/sysreturn/setpc sentinels (`-QEMU_ERESTARTSYS`, `-QEMU_ESIGRETURN`, `-QEMU_ESETPC`).
  - Debug/illegal/breakpoint exceptions mapped to host signal injection.
  - `init_main_thread`: sets `pc`, `sp`, `elf_flags`, enforces RVE CPU vs ELF ABI compatibility.
- Dependencies: core CPU execution APIs, syscall layer, signal layer, semihosting, ELF flags/macros.
- Integration role: Central runtime bridge from translated execution traps into linux-user syscall/signal semantics.
- Risks: Incorrect trap handling or PC update logic causes syscall re-exec bugs; RVE register-path is architecture-sensitive.
- Study notes: `riscv_flush_icache` intentionally bypasses host syscall due to QEMU self-modifying-code detection.

### FILE: `sources/virtualization-containers/qemu/linux-user/riscv/elfload.c`
- Purpose: RISC-V linux-user ELF loader hooks for CPU model selection and `AT_HWCAP`.
- Important symbols/config:
  - `get_elf_cpu_model()` always returns `"max"`.
  - `get_elf_hwcap()` returns masked `misa_ext` bits for `I,M,A,F,D,C,V`.
- Dependencies: `RISCVCPU`, `CPUState`, env `misa_ext`.
- Integration role: Supplies aux-vector capabilities to guest userspace and selects default emulated CPU model.
- Risks: Hardcoded CPU model may over-advertise defaults depending on broader config; hwcap mask omits newer extensions.
- Study notes: HWCAP is intentionally filtered, not raw `misa_ext`.

### FILE: `sources/virtualization-containers/qemu/linux-user/riscv/meson.build`
- Purpose: Meson wiring for generated vDSO include blobs and syscall-number header generation.
- Important symbols/config:
  - `gen_vdso.process('vdso-32.so'/'vdso-64.so', extra_args: ['-r','__vdso_rt_sigreturn'])`.
  - Conditional source-set injection by target width (`TARGET_RISCV32`/`TARGET_RISCV64`).
  - Registers `syscall_nr_generators['riscv']` via `syscallhdr.sh`.
- Dependencies: `gen_vdso` generator, shell script `syscallhdr.sh`, Meson source set `linux_user_ss`.
- Integration role: Connects binary vDSO artifacts and syscall table preprocessing into normal build graph.
- Risks: Generator argument/ABI filter mismatches can produce incorrect syscall constants or vDSO symbol extraction.
- Study notes: `-r __vdso_rt_sigreturn` indicates explicit tracking of signal trampoline symbol.

### FILE: `sources/virtualization-containers/qemu/linux-user/riscv/signal.c`
- Purpose: RISC-V linux-user signal frame construction/restoration and sigtramp setup.
- Important symbols/config:
  - Defines target ABI structs: `target_sigcontext`, `target_ucontext`, `target_rt_sigframe`.
  - Compile-time layout checks via `QEMU_BUILD_BUG_ON` against `vdso-asmoffset.h`.
  - `setup_rt_frame()` builds frame, sets handler args (`a0/a1/a2`), sets `ra=default_rt_sigreturn`.
  - `do_rt_sigreturn()` restores mask/context/altstack and returns `-QEMU_ESIGRETURN`.
  - `setup_sigtramp()` writes two instructions: `li a7, __NR_rt_sigreturn` + `ecall`.
- Dependencies: user memory lock helpers, altstack helpers, CSR read/write, signal mask conversion, tracing.
- Integration role: Ensures guest signal delivery/return ABI compatibility and ties into vDSO sigreturn path.
- Risks: Any structure offset drift corrupts restored CPU/FPU state; bad frame access escalates to forced `SIGSEGV`.
- Study notes: Code explicitly mirrors Linux RISC-V kernel signal logic and relies on strict frame alignment/size.

### FILE: `sources/virtualization-containers/qemu/linux-user/riscv/sockbits.h`
- Purpose: RISC-V socket bit definitions reuse generic linux-user mappings.
- Important symbols/config: single include of `../generic/sockbits.h`.
- Dependencies: generic socket constants layer.
- Integration role: Declares no RISC-V-specific socket flag divergence here.
- Risks: If kernel ABI diverges in future, generic include may become insufficient.
- Study notes: Pure forwarding header.

### FILE: `sources/virtualization-containers/qemu/linux-user/riscv/syscall.tbl`
- Purpose: Canonical syscall number table input for generation of RISC-V syscall constants/handlers.
- Important symbols/config:
  - Multi-ABI rows (`common`, `32`, `64`, `time32`, arch-scoped tags).
  - RISC-V-specific slots include `riscv_hwprobe` (258), `riscv_flush_icache` (259).
  - Contains modern syscalls through `mseal` (462).
- Dependencies: consumed by `syscallhdr.sh`/build generators.
- Integration role: Source-of-truth mapping from syscall numbers to names/entrypoints for linux-user.
- Risks: Staleness or ABI-tag parsing mistakes produce wrong `TARGET_NR_*` values; 32/64 split correctness is critical.
- Study notes: Includes compatibility aliases and reserved ranges; comments encode policy constraints.

### FILE: `sources/virtualization-containers/qemu/linux-user/riscv/syscallhdr.sh`
- Purpose: Converts `syscall.tbl` into C header `#define TARGET_NR_*` entries filtered by ABI.
- Important symbols/config:
  - Inputs: `in`, `out`, ABI filter list, name prefix, optional numeric offset.
  - `grep` by ABI, `sort -n`, emits include guard and macro lines.
  - Guard name is hardcoded with `LINUX_USER_X86_64_...` prefix (likely generic script reuse artifact).
- Dependencies: POSIX shell tools (`grep`, `sort`, `sed`, `tr`, `basename`).
- Integration role: Build-time glue between table format and compile-time syscall-number macros.
- Risks: Guard prefix oddity can confuse maintainers; grep regex/field parsing assumes strict table formatting.
- Study notes: Offset mode supports namespacing syscall number spaces.

### FILE: `sources/virtualization-containers/qemu/linux-user/riscv/target_cpu.h`
- Purpose: RISC-V target CPU helpers for clone/TLS/SP behaviors in linux-user.
- Important symbols/config:
  - `cpu_clone_regs_child`: optional stack replacement; child return value `a0=0`.
  - `cpu_clone_regs_parent`: no-op.
  - `cpu_set_tls`: writes `xTP`.
  - `get_sp_from_cpustate`: returns `xSP`.
- Dependencies: `CPURISCVState` register indexing macros.
- Integration role: Architecture-specific pieces used by generic clone/thread/signal machinery.
- Risks: Register index mistakes directly break process/thread ABI semantics.
- Study notes: Minimal implementation; most logic handled by common code.

### FILE: `sources/virtualization-containers/qemu/linux-user/riscv/target_elf.h`
- Purpose: RISC-V ELF target constants for linux-user.
- Important symbols/config:
  - `ELF_MACHINE = EM_RISCV`.
  - Width-dependent `ELF_CLASS` and `VDSO_HEADER` (`vdso-32.c.inc`/`vdso-64.c.inc`).
  - `HAVE_ELF_HWCAP = 1`.
- Dependencies: target-width compile defines.
- Integration role: Directs ELF loader/build selection and vDSO embedding per target.
- Risks: Wrong width macro selection causes incompatible embedded vDSO data.
- Study notes: Small but central for 32/64 split behavior.

### FILE: `sources/virtualization-containers/qemu/linux-user/riscv/target_errno_defs.h`
- Purpose: RISC-V errno mapping declaration.
- Important symbols/config: includes generic errno defs unchanged.
- Dependencies: `../generic/target_errno_defs.h`.
- Integration role: Signals no arch-specific errno remapping.
- Risks: Future divergence would require local override.
- Study notes: Forwarding shim.

### FILE: `sources/virtualization-containers/qemu/linux-user/riscv/target_fcntl.h`
- Purpose: RISC-V fcntl/open flag definitions.
- Important symbols/config: includes generic `fcntl.h`.
- Dependencies: generic target fcntl mappings.
- Integration role: No RISC-V customization in this layer.
- Risks: Same as other forwarding headers: silent mismatch if kernel ABI diverges.
- Study notes: Intentional reuse.

### FILE: `sources/virtualization-containers/qemu/linux-user/riscv/target_mman.h`
- Purpose: Defines RISC-V mmap base constants before generic memory-management mappings.
- Important symbols/config:
  - `TASK_UNMAPPED_BASE = PAGE_ALIGN((1<<(virt_bits-1))/3)`.
  - `ELF_ET_DYN_BASE = TASK_UNMAPPED_BASE * 2`.
  - Then includes generic `target_mman.h`.
- Dependencies: `TARGET_VIRT_ADDR_SPACE_BITS`, `TARGET_PAGE_ALIGN`.
- Integration role: Influences default guest mmap/PIE load placement in linux-user.
- Risks: Address base math affects ASLR-like layout and collision behavior with guest mappings.
- Study notes: Comment references loongarch formula but applies to RISC-V file.

### FILE: `sources/virtualization-containers/qemu/linux-user/riscv/target_prctl.h`
- Purpose: Placeholder for RISC-V-specific `prctl` support.
- Important symbols/config: comment says no special support required.
- Dependencies: none in file.
- Integration role: Explicitly opts into generic `prctl` handling.
- Risks: Missing hooks if future RISC-V-specific `prctl` ops need emulation.
- Study notes: Marker file.

### FILE: `sources/virtualization-containers/qemu/linux-user/riscv/target_proc.h`
- Purpose: Implements RISC-V `/proc/cpuinfo` content generation for linux-user.
- Important symbols/config:
  - `open_cpuinfo(...)` emits per-online-CPU blocks with `processor`, `hart`, `isa`, `mmu`, `uarch`.
  - ISA string from `riscv_isa_string(cpu)`.
  - MMU string based on config and XLEN: `sv32`, `sv48`, or `none`.
  - `#define HAVE_ARCH_PROC_CPUINFO`.
- Dependencies: `sysconf`, `RISCVCPU` config helpers, GLib `g_free`, `dprintf`.
- Integration role: User-visible proc emulation for guest tools.
- Risks: Hardcoded `sv48` for non-RV32 MMU-enabled cases may be simplification vs actual mode.
- Study notes: Uses host online CPU count, not guest vCPU topology abstraction.

### FILE: `sources/virtualization-containers/qemu/linux-user/riscv/target_resource.h`
- Purpose: Resource limit/usage constants mapping.
- Important symbols/config: includes generic target resource header.
- Dependencies: `../generic/target_resource.h`.
- Integration role: No RISC-V delta.
- Risks: Same forwarding-header caveat.
- Study notes: Thin shim.

### FILE: `sources/virtualization-containers/qemu/linux-user/riscv/target_signal.h`
- Purpose: Signal ABI config wrapper for RISC-V.
- Important symbols/config:
  - Includes generic signal definitions.
  - Sets `TARGET_ARCH_HAS_SIGTRAMP_PAGE 1`.
- Dependencies: generic signal layer.
- Integration role: Enables architecture-specific sigtramp page setup path used in `signal.c`.
- Risks: Sigtramp-page contract must stay consistent with `setup_sigtramp` and vDSO sigreturn symbol.
- Study notes: Key one-line feature flag despite tiny file.

### FILE: `sources/virtualization-containers/qemu/linux-user/riscv/target_structs.h`
- Purpose: Struct mapping inclusion point.
- Important symbols/config: includes generic target structs.
- Dependencies: `../generic/target_structs.h`.
- Integration role: No local struct overrides.
- Risks: None local; depends on generic correctness.
- Study notes: Forwarding header.

### FILE: `sources/virtualization-containers/qemu/linux-user/riscv/target_syscall.h`
- Purpose: RISC-V linux-user syscall ABI constants and uname identity.
- Important symbols/config:
  - `UNAME_MACHINE`: `riscv32` or `riscv64`.
  - `UNAME_MINIMUM_RELEASE`: `5.4.0` (32-bit), `4.15.0` (64-bit).
  - `TARGET_MCL_CURRENT/FUTURE/ONFAULT`.
  - `TARGET_CLONE_BACKWARDS` for clone argument ordering.
- Dependencies: compile-time target width.
- Integration role: Governs syscall argument ABI handling and uname emulation details.
- Risks: Minimum-release strings influence guest feature detection behavior.
- Study notes: Clone ABI macro is critical for correct thread creation semantics.

### FILE: `sources/virtualization-containers/qemu/linux-user/riscv/termbits.h`
- Purpose: Terminal ioctl bit definitions mapping.
- Important symbols/config: includes generic `termbits.h`.
- Dependencies: generic termios compatibility layer.
- Integration role: No RISC-V customization.
- Risks: Potential future divergence.
- Study notes: Thin include.

### FILE: `sources/virtualization-containers/qemu/linux-user/riscv/vdso-32.so`
- Purpose: Built 32-bit ELF vDSO artifact (binary) for linux-user RISC-V.
- Important symbols/config (visible in binary strings):
  - SONAME `linux-vdso.so.1`, version node `LINUX_4.15`.
  - Exports: `__vdso_gettimeofday`, `__vdso_clock_gettime`, `__vdso_clock_getres`, `__vdso_getcpu`, `__vdso_flush_icache`, `__vdso_rt_sigreturn`.
- Dependencies: generated from `vdso.S` + `vdso.ld` + 32-bit ABI flags.
- Integration role: Embedded/served to guest userspace for fast syscall shim and sigreturn trampoline.
- Risks: Binary drift from source or stale checked-in artifact can desync with `signal.c` offsets.
- Study notes: Treat as generated output; source-of-truth is assembly/linker script.

### FILE: `sources/virtualization-containers/qemu/linux-user/riscv/vdso-64.so`
- Purpose: Built 64-bit ELF vDSO artifact (binary) for linux-user RISC-V.
- Important symbols/config (visible in binary strings):
  - Same exported `__vdso_*` set and `LINUX_4.15` symbol versioning.
  - Contains RISC-V ISA attribute string for rv64 baseline profile.
- Dependencies: generated from same sources with RV64 ABI/ISA flags.
- Integration role: RV64 guest vDSO and signal return path.
- Risks: Same generated-artifact consistency concerns as 32-bit variant.
- Study notes: Verify both artifacts when changing `vdso.S`, `vdso.ld`, or offsets.

### FILE: `sources/virtualization-containers/qemu/linux-user/riscv/vdso-asmoffset.h`
- Purpose: Compile-time constants that lock C signal-frame layout to assembly unwind/trampoline expectations.
- Important symbols/config:
  - 32-bit: `sizeof_rt_sigframe=0x2b0`, `offsetof_uc_mcontext=0x120`, `offsetof_freg0=0x80`.
  - 64-bit: `0x340`, `0x130`, `0x100`.
- Dependencies: consumed by `signal.c` build-time assertions and `vdso.S`.
- Integration role: Synchronization contract between C structs and assembly CFI metadata.
- Risks: Any unsynchronized struct change breaks signal unwinding/restoration.
- Study notes: High-sensitivity ABI file; update requires coordinated C+ASM changes.

### FILE: `sources/virtualization-containers/qemu/linux-user/riscv/vdso.S`
- Purpose: RISC-V replacement vDSO assembly implementing selected vdso entrypoints and rt_sigreturn trampoline with unwind metadata.
- Important symbols/config:
  - Macros: `raw_syscall`, `vdso_syscall`, `endf`.
  - Implements `__vdso_gettimeofday` (fallback to `clock_gettime64` path if needed on RV32), `__vdso_clock_gettime`, `__vdso_clock_getres`, `__vdso_getcpu`, `__vdso_flush_icache` (returns 0), `__vdso_rt_sigreturn`.
  - Rich `.cfi_*` directives describe full GPR/FPR restoration offsets for signal frame unwinding.
  - Marker labels `sigreturn_region_start/end`.
- Dependencies: Linux syscall numbers (`asm/unistd.h`), errno, `vdso-asmoffset.h`.
- Integration role: Guest-visible vDSO API + signal-return entrypoint expected by signal frame setup.
- Risks: CFI/register-offset errors are hard to debug and can corrupt stack unwinding/signal return.
- Study notes: `__vdso_flush_icache` intentionally no-op aligns with `cpu_loop.c` behavior.

### FILE: `sources/virtualization-containers/qemu/linux-user/riscv/vdso.ld`
- Purpose: Linker script defining symbol versions, program headers, and section layout for vDSO ELF.
- Important symbols/config:
  - Version script exports only the expected `__vdso_*` symbols under `LINUX_4.15`; all else local.
  - Custom `PHDRS`: `PT_PHDR`, `PT_LOAD`, `PT_DYNAMIC`, `PT_GNU_EH_FRAME`, `PT_NOTE`.
  - Controlled section ordering; `.text` fill pattern specified.
- Dependencies: linked with `vdso.S` via `-T vdso.ld`.
- Integration role: Produces predictable minimal vDSO ABI surface and relocation-friendly image layout.
- Risks: Section/segment policy changes can break loader assumptions or symbol visibility.
- Study notes: Comments stress avoiding fixed prelink address leakage into guest address-space model.

