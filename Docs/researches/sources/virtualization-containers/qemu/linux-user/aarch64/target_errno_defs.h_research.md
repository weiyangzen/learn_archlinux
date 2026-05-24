# Research: sources/virtualization-containers/qemu/linux-user/aarch64/target_errno_defs.h

Source group: `group-036485-b6b6c8c9be4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/linux-user/aarch64/Makefile.vdso`
- **Purpose:** Builds AArch64 linux-user vDSO shared objects for both endiannesses (`vdso-be.so`, `vdso-le.so`).
- **Important symbols/config:** `LDFLAGS` enforces freestanding shared object (`-nostdlib -shared`), SONAME `linux-vdso.so.1`, fixed max page size, custom linker script `vdso.ld`; separate compile flags `-mbig-endian` / `-mlittle-endian`.
- **Dependencies:** Includes target config (`config-target.mak`), consumes `vdso.S` + `vdso.ld`.
- **Integration role:** Feeds artifacts later converted into C includes in Meson flow.
- **Risks:** Toolchain/linker behavior differences can break strict layout assumptions used by signal trampoline/vDSO ABI.
- **Study notes:** Compare with `meson.build` path to understand dual build systems (TCG tests include vs Meson pipeline).

## FILE: `sources/virtualization-containers/qemu/linux-user/aarch64/cpu_loop.c`
- **Purpose:** Core AArch64 linux-user execution loop and trap/exception-to-signal mediation.
- **Important symbols/config:** `signal_for_exception()`, `cpu_loop()`, `init_main_thread()`; heavy mapping from ESR EC/FSC to `SIGSEGV/SIGBUS/SIGILL`; syscall trap `EXCP_SWI`; async MTE check via `tfsr_el[0]`.
- **Dependencies:** `target/arm/syndrome.h`, CPU feature checks, semihosting, syscall dispatcher, signal subsystem.
- **Integration role:** Central runtime bridge: translated guest exceptions/syscalls -> host-side emulation behavior + guest-visible Linux signal semantics.
- **Risks:** `g_assert_not_reached()` for unexpected EC/FSC means abort on unmapped syndrome classes; behavior drift risk as ARM exception space evolves.
- **Study notes:** Track how ESR is staged (`esr_el[1]`) here and consumed in `signal.c` ESR context record.

## FILE: `sources/virtualization-containers/qemu/linux-user/aarch64/elfload.c`
- **Purpose:** AArch64 ELF personality hooks: CPU model string, HWCAP/HWCAP2 reporting, GNU property parse, core-reg dump layout.
- **Important symbols/config:** Massive `ARM_HWCAP_*` / `ARM_HWCAP2_*` bit enums; `get_elf_hwcap()`, `get_elf_hwcap2()`, `elf_hwcap_str()`, `elf_hwcap2_str()`, `arch_parse_elf_property()`, `elf_core_copy_regs()`.
- **Dependencies:** `cpu_isar_feature()` gating from ARM CPU features; ELF loader/core-dump interfaces.
- **Integration role:** Controls what guest userland sees in auxv/coredumps; affects libc feature dispatch and runtime probing.
- **Risks:** If feature-bit tables diverge from kernel ABI, guest software may enable wrong code paths; string tables include many bits not necessarily currently emitted.
- **Study notes:** `GNU_PROPERTY_AARCH64_FEATURE_1_AND` is stored in `info->note_flags` for later BTI handling, not fully acted on here.

## FILE: `sources/virtualization-containers/qemu/linux-user/aarch64/gcs-internal.h`
- **Purpose:** Small helper layer mapping QEMU GCS control-register bits to Linux shadow-stack `prctl` mode flags.
- **Important symbols/config:** Fallback `PR_SHADOW_STACK_*` defines; `gcs_get_el0_mode()`, `gcs_set_el0_mode()`.
- **Dependencies:** Uses `CPUArchState.cp15.gcscr_el[0]` and GCS bit macros (`GCSCR_*`/`GCSCRE0_*`).
- **Integration role:** Shared by `signal.c` and `target_prctl.h` for consistent mode translation.
- **Risks:** Mode translation is lossy if kernel ABI expands and local fallback constants lag.
- **Study notes:** Write path always seeds `GCSCRE0_NTR`, so “mode set” also implies base non-trapping register policy.

## FILE: `sources/virtualization-containers/qemu/linux-user/aarch64/meson.build`
- **Purpose:** Meson wiring for AArch64 linux-user extras.
- **Important symbols/config:** Generates both vDSO include blobs with `gen_vdso.process`; always adds both and selects via preprocessor later; adds `mte_user_helper.c`; registers `syscallhdr.sh` generator for syscall number headers.
- **Dependencies:** `gen_vdso`, shell tool, `syscallhdr.sh`, target source set `linux_user_ss`.
- **Integration role:** Build-time orchestration joining vDSO binary artifacts and syscall table pipeline.
- **Risks:** Comment highlights Meson boolean quirk with `TARGET_BIG_ENDIAN`; workaround depends on compile-time `#if` selection being correct.
- **Study notes:** Generated outputs are architecture-specific headers like `*_nr.h`, consumed via `syscall_nr.h`.

## FILE: `sources/virtualization-containers/qemu/linux-user/aarch64/mte_user_helper.c`
- **Purpose:** Helper to map prctl MTE tag-check mode bits to SCTLR_EL1 `TCF0`.
- **Important symbols/config:** `arm_set_mte_tcf0()`; mode preference logic picks SYNC before ASYNC and never exposes ASYMM.
- **Dependencies:** `deposit64`, `PR_MTE_TCF_*` definitions, CPU state CP15 SCTLR.
- **Integration role:** Called from tagged-address prctl handler in `target_prctl.h`.
- **Risks:** Behavior intentionally differs from full kernel configurability (`mte_tcf_preferred` not implemented).
- **Study notes:** Good focal point for user-visible MTE semantics differences in linux-user mode.

## FILE: `sources/virtualization-containers/qemu/linux-user/aarch64/mte_user_helper.h`
- **Purpose:** MTE prctl constants fallback + helper declaration.
- **Important symbols/config:** `PR_MTE_TCF_*`, `PR_MTE_TAG_*`, `arm_set_mte_tcf0()`.
- **Dependencies:** `user/abitypes.h`, `CPUArchState`.
- **Integration role:** Shared ABI constants layer for tagged-address control.
- **Risks:** Header guard in snippet appears malformed (`AARCH64_MTE USER_HELPER_H` contains a space); if literal in source, preprocessing would fail.
- **Study notes:** Docstring clarifies ASYMM cannot be selected via this helper implementation.

## FILE: `sources/virtualization-containers/qemu/linux-user/aarch64/signal.c`
- **Purpose:** AArch64 linux-user signal frame setup/restore, including advanced extension contexts (FPSIMD/SVE/SME/GCS).
- **Important symbols/config:** `target_setup_frame()`, `target_restore_sigframe()`, `do_rt_sigreturn()`, `setup_sigtramp()`; context magic constants (`TARGET_*_MAGIC`), variable-length record layout logic, extra-context overflow handling.
- **Dependencies:** Signal core helpers, CPU feature probes, GCS helpers, user memory access helpers, trace hooks.
- **Integration role:** Implements guest-visible Linux RT signal ABI and unwinding/trampoline behavior.
- **Risks:** Complex parsing of chained context records; malformed or unexpected records intentionally fault to `SIGSEGV`; tight ABI/layout coupling (alignment, marker ordering, byte-stream endianness) is fragile.
- **Study notes:** ESR is saved only when populated by `cpu_loop`; SVE can overwrite FPSIMD restore; GCS restore enforces lock semantics and stack capability validation.

## FILE: `sources/virtualization-containers/qemu/linux-user/aarch64/sockbits.h`
- **Purpose:** Architecture include shim.
- **Important symbols/config:** Direct include of generic socket bit definitions.
- **Dependencies:** `../generic/sockbits.h`.
- **Integration role:** Keeps per-arch include graph uniform while reusing generic ABI constants.
- **Risks:** None local; inherits generic correctness.
- **Study notes:** No AArch64 overrides here.

## FILE: `sources/virtualization-containers/qemu/linux-user/aarch64/syscall_64.tbl`
- **Purpose:** Canonical syscall-number table input used for generating AArch64 syscall number headers.
- **Important symbols/config:** Columns encode nr/ABI class/name/entry/compat; includes time32/time64 variants and architecture-specific reserved slots.
- **Dependencies:** Consumed by `syscallhdr.sh` generator.
- **Integration role:** Defines guest syscall number ABI surface seen by linux-user emulation.
- **Risks:** Any mismatch with upstream kernel numbering breaks syscall dispatch compatibility; table maintenance is high-churn.
- **Study notes:** Includes newer entries (e.g., `map_shadow_stack`, `mseal`) indicating modern syscall coverage.

## FILE: `sources/virtualization-containers/qemu/linux-user/aarch64/syscall_nr.h`
- **Purpose:** Thin include redirect to generated syscall numbers.
- **Important symbols/config:** `#include "syscall_64_nr.h"`.
- **Dependencies:** Build-generated header from table + script.
- **Integration role:** Stable include point for architecture syscall constants.
- **Risks:** Build-order dependency: missing generated header causes compile failure.
- **Study notes:** Check generator args in Meson for ABI filter/prefix behavior.

## FILE: `sources/virtualization-containers/qemu/linux-user/aarch64/syscallhdr.sh`
- **Purpose:** Generates `TARGET_NR_*` macro header from syscall table with ABI filtering and optional offset/prefix.
- **Important symbols/config:** Regex filter on ABI set, numeric sort, include-guard synthesis from output filename, offset-aware macro emission.
- **Dependencies:** POSIX shell tools (`grep`, `sort`, `basename`, `sed`, `tr`).
- **Integration role:** Build-time translator from kernel-style tables to QEMU target syscall constants.
- **Risks:** Parsing depends on whitespace/column stability of `.tbl` format; non-POSIX tool differences may affect reproducibility.
- **Study notes:** `my_abis` builds regex alternation from comma-separated ABI list.

## FILE: `sources/virtualization-containers/qemu/linux-user/aarch64/target_cpu.h`
- **Purpose:** AArch64 linux-user CPU ABI hooks for clone/TLS/SP access.
- **Important symbols/config:** `cpu_clone_regs_child()`, `cpu_clone_regs_parent()`, `cpu_set_tls()`, `get_sp_from_cpustate()`.
- **Dependencies:** `CPUARMState` register layout and CP15 TPIDR registers.
- **Integration role:** Called by generic linux-user process/thread management paths.
- **Risks:** TLS semantics must match Linux ABI exactly (`TPIDR_EL0`, clearing `TPIDR2_EL0` on `CLONE_SETTLS`).
- **Study notes:** Parent clone hook is intentionally empty for this ABI.

## FILE: `sources/virtualization-containers/qemu/linux-user/aarch64/target_elf.h`
- **Purpose:** Declares AArch64 ELF target traits and vDSO include selection.
- **Important symbols/config:** `ELF_MACHINE`, `ELF_CLASS`, `HAVE_ELF_*` feature toggles, `target_elf_gregset_t`, endian-based `VDSO_HEADER`.
- **Dependencies:** `target_ptrace.h` for register struct.
- **Integration role:** Compile-time contract between generic ELF loader/core-dump code and this arch.
- **Risks:** Wrong `VDSO_HEADER` selection would silently mismatch endianness behavior.
- **Study notes:** Explicitly mirrors Linux `elf_gregset_t` sizing model via `target_user_pt_regs`.

## FILE: `sources/virtualization-containers/qemu/linux-user/aarch64/target_errno_defs.h`
- **Purpose:** AArch64 errno definition shim.
- **Important symbols/config:** Includes generic target errno set.
- **Dependencies:** `../generic/target_errno_defs.h`.
- **Integration role:** Placeholder for arch-specific divergence (none here).
- **Risks:** None local.
- **Study notes:** Confirms AArch64 uses generic errno mapping in this tree.

## FILE: `sources/virtualization-containers/qemu/linux-user/aarch64/target_fcntl.h`
- **Purpose:** AArch64-specific file-open flag values layered over generic fcntl definitions.
- **Important symbols/config:** `TARGET_O_DIRECTORY`, `TARGET_O_NOFOLLOW`, `TARGET_O_DIRECT`, `TARGET_O_LARGEFILE`.
- **Dependencies:** `../generic/fcntl.h`.
- **Integration role:** Ensures guest flag numerics map correctly in syscall translation.
- **Risks:** Numeric drift from kernel UAPI would affect `open*` behavior.
- **Study notes:** Only a small override set; rest delegated to generic header.

## FILE: `sources/virtualization-containers/qemu/linux-user/aarch64/target_flat.h`
- **Purpose:** Arch shim for flat-binary related target definitions.
- **Important symbols/config:** Includes generic implementation.
- **Dependencies:** `../generic/target_flat.h`.
- **Integration role:** Keeps include layout consistent.
- **Risks:** None local.
- **Study notes:** No AArch64-specific flat format customization.

## FILE: `sources/virtualization-containers/qemu/linux-user/aarch64/target_mman.h`
- **Purpose:** AArch64 memory-management ABI constants.
- **Important symbols/config:** `TARGET_PROT_BTI`, `TARGET_PROT_MTE`, `TASK_UNMAPPED_BASE`, `ELF_ET_DYN_BASE`.
- **Dependencies:** Generic `target_mman.h` plus page-size macros.
- **Integration role:** Drives mmap/protection semantics and default address-space placement for guest mappings.
- **Risks:** Address-base constants assume 48-bit VA model; unusual host/guest VA constraints may expose edge cases.
- **Study notes:** Comments derive constants from Linux arm64 kernel formulas.

## FILE: `sources/virtualization-containers/qemu/linux-user/aarch64/target_prctl.h`
- **Purpose:** Implements AArch64-specific `prctl` handlers (SVE/SME VL, PAC key reset, MTE tagged address control, GCS shadow stack).
- **Important symbols/config:** `do_prctl_*` family; feature-gated behavior via `cpu_isar_feature`; GCS allocation helpers (`gcs_alloc`, `gcs_new_stack`).
- **Dependencies:** CPU feature layer, MTE helper, GCS helper, random API, mmap path, task state locks/flags.
- **Integration role:** Translates Linux prctl ABI into emulated register/state transitions.
- **Risks:** Some semantic gaps vs kernel (no ONEXEC/INHERIT for VL, limited GCS protection in linux-user, PAC reset can fail due to crypto backend).
- **Study notes:** Several handlers rely on “syscall entry clears PSTATE.SM”; correctness depends on trap entry path honoring that invariant.

## FILE: `sources/virtualization-containers/qemu/linux-user/aarch64/target_proc.h`
- **Purpose:** Reuses ARM shared procfs-related target definitions.
- **Important symbols/config:** Includes `../arm/target_proc.h`.
- **Dependencies:** ARM common layer.
- **Integration role:** Avoids duplication for proc-format compatibility logic.
- **Risks:** Shared ARM header changes can affect AArch64 unexpectedly.
- **Study notes:** This is an explicit cross-arch reuse point (AArch64 piggybacks on ARM proc support).

## FILE: `sources/virtualization-containers/qemu/linux-user/aarch64/target_ptrace.h`
- **Purpose:** Defines AArch64 `ptrace` general register struct matching Linux UAPI.
- **Important symbols/config:** `struct target_user_pt_regs` with 31 GPRs + `sp/pc/pstate`.
- **Dependencies:** Used by ELF/core and ptrace-related paths.
- **Integration role:** ABI struct contract for register export/import.
- **Risks:** Layout mismatch would break debugger/core interoperability.
- **Study notes:** Minimal by design; extension register sets handled elsewhere.

## FILE: `sources/virtualization-containers/qemu/linux-user/aarch64/target_resource.h`
- **Purpose:** Resource-limit ABI shim.
- **Important symbols/config:** Includes generic target resource definitions.
- **Dependencies:** `../generic/target_resource.h`.
- **Integration role:** Standard include endpoint.
- **Risks:** None local.
- **Study notes:** No AArch64-specific `rlimit` overrides.

## FILE: `sources/virtualization-containers/qemu/linux-user/aarch64/target_signal.h`
- **Purpose:** AArch64 signal ABI constants/capabilities.
- **Important symbols/config:** `TARGET_SA_RESTORER`; AArch64-specific `SEGV_MTEAERR/MTESERR/CPERR`; flags enabling arch frame setup + sigtramp page.
- **Dependencies:** Generic signal header.
- **Integration role:** Governs behavior toggles used by signal delivery code paths.
- **Risks:** Codes must match kernel/glibc expectations for diagnostics/handlers.
- **Study notes:** Pairs directly with `signal.c` advanced frame implementation.

## FILE: `sources/virtualization-containers/qemu/linux-user/aarch64/target_structs.h`
- **Purpose:** Struct-definition shim to generic target structs.
- **Important symbols/config:** Includes `../generic/target_structs.h`.
- **Dependencies:** Generic ABI struct layer.
- **Integration role:** Maintains architecture include contract.
- **Risks:** None local.
- **Study notes:** No extra AArch64 structures declared here.

## FILE: `sources/virtualization-containers/qemu/linux-user/aarch64/target_syscall.h`
- **Purpose:** AArch64 syscall ABI metadata/constants.
- **Important symbols/config:** `UNAME_MACHINE` (`aarch64`/`aarch64_be`), minimum release string, `TARGET_CLONE_BACKWARDS`, `TARGET_MCL_*`.
- **Dependencies:** Compile-time endianness.
- **Integration role:** Used by generic syscall emulation for uname/clone/mlock semantics.
- **Risks:** ABI flags (e.g., clone argument order) are critical; wrong values break process creation semantics.
- **Study notes:** Minimum kernel release pinned to `3.8.0` for guest uname behavior.

## FILE: `sources/virtualization-containers/qemu/linux-user/aarch64/termbits.h`
- **Purpose:** Terminal ioctl/termios ABI shim.
- **Important symbols/config:** Includes generic termbits.
- **Dependencies:** `../generic/termbits.h`.
- **Integration role:** Standard arch include hook.
- **Risks:** None local.
- **Study notes:** AArch64 does not override generic term bit layout here.

## FILE: `sources/virtualization-containers/qemu/linux-user/aarch64/vdso-be.so`
- **Purpose:** Built big-endian vDSO shared object artifact.
- **Important symbols/config:** Binary contains exported `__kernel_gettimeofday`, `__kernel_clock_gettime`, `__kernel_clock_getres`, `__kernel_rt_sigreturn`, SONAME `linux-vdso.so.1`, version `LINUX_2.6.39`.
- **Dependencies:** Generated from `vdso.S` + `vdso.ld` under BE compile flags.
- **Integration role:** Included as generated C blob for BE target builds.
- **Risks:** Binary artifact drift vs sources if regeneration is skipped.
- **Study notes:** Treat as derived file; prefer auditing `vdso.S`/`vdso.ld` for logic.

## FILE: `sources/virtualization-containers/qemu/linux-user/aarch64/vdso-le.so`
- **Purpose:** Built little-endian vDSO shared object artifact.
- **Important symbols/config:** Same exported kernel helper symbols/version contract as BE variant.
- **Dependencies:** Generated from `vdso.S` + `vdso.ld` under LE compile flags.
- **Integration role:** Included as generated C blob for standard AArch64 linux-user builds.
- **Risks:** Same generated-binary maintenance risk as BE artifact.
- **Study notes:** Most runtime deployments likely use this path (`TARGET_BIG_ENDIAN` usually false).

## FILE: `sources/virtualization-containers/qemu/linux-user/aarch64/vdso.S`
- **Purpose:** Assembly implementation of replacement AArch64 vDSO entry points.
- **Important symbols/config:** GNU property note for BTI/PAC default bits; macro-generated syscall wrappers; custom `__kernel_rt_sigreturn` sequence with exact region markers `sigreturn_region_start/end`.
- **Dependencies:** AArch64 syscall numbers from `<asm/unistd.h>`, linker script symbol/version export.
- **Integration role:** Provides guest-callable helper functions and sigreturn trampoline behavior expected by userland/unwinders.
- **Risks:** Comments note unwind fragility; instruction sequence for `rt_sigreturn` must remain exact for fallback unwinder behavior.
- **Study notes:** BTI intentionally omitted for `__kernel_rt_sigreturn` because control arrives via `RET`, not indirect branch call-site.

## FILE: `sources/virtualization-containers/qemu/linux-user/aarch64/vdso.ld`
- **Purpose:** Linker script controlling vDSO symbol versioning and segment/section layout.
- **Important symbols/config:** `LINUX_2.6.39` version script exports only four `__kernel_*` symbols; explicit `PHDRS`; ordered sections including notes/dynamic/symbol tables and text fill value.
- **Dependencies:** Used by vDSO build link step (`-T vdso.ld`).
- **Integration role:** Ensures produced `.so` matches ABI/layout expectations and supports post-link relocation handling.
- **Risks:** Layout choices are tightly coupled to runtime relocation/protection assumptions; linker differences can alter output unexpectedly.
- **Study notes:** Script intentionally keeps initially writable relocation-affected regions, then expects runtime to enforce read-only afterward.

