# Research: sources/virtualization-containers/qemu/linux-user/gen-vdso-elfn.c.inc

Source group: `group-036482-25eace3a83d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/linux-user/elfload.c`
- **Purpose:** Core Linux-user ELF loader (ported from kernel style), including image mapping, stack/auxv setup, interpreter/VDSO handling, guest-base probing, symbol loading, and optional core-dump generation.
- **Important symbols/config:** `load_elf_binary`, `load_elf_image`, `create_elf_tables`, `probe_guest_base`, `zero_bss`; personality flags (`PER_*`, `ADDR_*`), stack macros (`STACK_GROWS_DOWN`, `STACK_ALIGNMENT`), arch hooks (`HAVE_ELF_*`, `arch_parse_elf_property`), FDPIC support, GNU property parsing.
- **Dependencies:** `loader.h`/`linuxload.c` (`imgsrc_*`), target memory APIs (`target_mmap/mprotect/munmap`), page protection/TB invalidation logic, guest random, interval-tree self map parsing, signal/VDSO hooks, CPU feature checks (e.g., AArch64 BTI).
- **Integration role:** Main execution-path loader called by `loader_exec` via `load_elf_binary`; initializes `image_info` fields consumed later by runtime/syscall/signal layers.
- **Risks:** Complex address-space probing/mapping logic; arch-specific behavior behind many `#ifdef`s; several `FIXME` comments on unchecked copy return values; hard exits on fatal loader errors; property/ABI parsing must track upstream kernel/toolchain evolution.
- **Study notes:** Follow the path `load_elf_binary -> load_elf_image -> create_elf_tables`; separately trace guest-base selection (`pgb_*`) and PT_GNU_PROPERTY/BTI behavior for architecture-specific correctness.

## FILE: `sources/virtualization-containers/qemu/linux-user/errnos.c.inc`
- **Purpose:** Central list of errno symbols used to build host/target errno translation tables.
- **Important symbols/config:** `E(...)` macro entries; conditional inclusion for optional errnos (`EHWPOISON`, `EKEY*`, `ERFKILL`, etc.).
- **Dependencies:** Included by code that defines `E` to generate mappings; depends on host headers exposing each errno macro.
- **Integration role:** Keeps cross-arch errno translation stable in linux-user syscall emulation.
- **Risks:** Drift from kernel/libc errno sets; list must remain sorted and curated as comments require.
- **Study notes:** Inspect include sites to see how `E` expands (enum/table/switch), then validate missing/new errnos per target arches.

## FILE: `sources/virtualization-containers/qemu/linux-user/exit.c`
- **Purpose:** Pre-exit cleanup hook for linux-user.
- **Important symbols/config:** `preexit_cleanup`; optional `__gcov_dump` under `CONFIG_GCOV`.
- **Dependencies:** gdbstub (`gdb_exit`), plugin subsystem (`qemu_plugin_user_exit`), TCG perf (`perf_exit`).
- **Integration role:** Ensures instrumentation/debug/plugin state is flushed before process termination.
- **Risks:** Ordering-sensitive teardown if subsystems have dependencies.
- **Study notes:** Verify all exit paths call this consistently (normal exit, fatal, signal-induced exits).

## FILE: `sources/virtualization-containers/qemu/linux-user/fd-trans.c`
- **Purpose:** Data/address translation layer for fd-backed kernel interfaces (netlink, signalfd, inotify, eventfd/timerfd, packet sockaddr), mainly endian/ABI conversion between host and target.
- **Important symbols/config:** Global registry state (`target_fd_trans`, `target_fd_trans_lock`, `target_fd_max`); per-interface translators (`target_netlink_route_trans`, `target_netlink_audit_trans`, `target_signalfd_trans`, etc.); generic walkers (`*_for_each_nlmsg`, `*_for_each_rtattr`, `*_for_each_nlattr`).
- **Dependencies:** `fd-trans.h`, `signal-common.h`, Linux netlink/inotify/signalfd headers, `tswap*` helpers, QEMU logging (`LOG_UNIMP`).
- **Integration role:** Invoked by syscall/ioctl/socket paths to translate payloads crossing host/guest ABI boundaries.
- **Risks:** High maintenance surface with many manually enumerated attributes/types; kernel API drift can silently degrade behavior (often logged as unimplemented); partial message-type support returns target errno.
- **Study notes:** Focus first on route netlink conversion flow (msg header -> msg body -> nested attrs), then audit “unknown type” logging hotspots for missing coverage.

## FILE: `sources/virtualization-containers/qemu/linux-user/fd-trans.h`
- **Purpose:** Defines fd translation function types, registry structure, and lock-protected registration/lookup helpers.
- **Important symbols/config:** `TargetFdTrans` with `host_to_target_data`, `target_to_host_data`, `target_to_host_addr`; init/prefork/postfork helpers; `fd_trans_register/unregister/dup`.
- **Dependencies:** `QemuMutex`, `QEMU_LOCK_GUARD`, globals implemented in `fd-trans.c`.
- **Integration role:** Shared API used by linux-user syscall/socket layers to attach translators to specific fds.
- **Risks:** Global mutable table; growth strategy is simple chunked realloc (64-entry slices), no shrink/GC; correctness depends on disciplined register/unregister at fd lifecycle points.
- **Study notes:** Track where registrations happen on `open/socket/dup/close` paths to ensure no stale translator pointers.

## FILE: `sources/virtualization-containers/qemu/linux-user/flat.h`
- **Purpose:** Definitions for uClinux bFLT executable format used by the flat binary loader.
- **Important symbols/config:** `struct flat_hdr`, `FLAT_VERSION`, `FLAT_FLAG_*`, old-format compatibility constants (`OLD_FLAT_VERSION`, old relocation types/flags).
- **Dependencies:** target ABI integer types (`abi_ulong`) and `target_flat` logic.
- **Integration role:** Shared format contract consumed by `flatload.c`.
- **Risks:** Legacy format complexity; explicit network-byte-order fields demand strict conversion discipline.
- **Study notes:** Map each header field to its usage in `load_flat_file` (segment sizing, relocation table, stack sizing).

## FILE: `sources/virtualization-containers/qemu/linux-user/flatload.c`
- **Purpose:** Loader for bFLT binaries, including mapping, relocation, stack construction, and `image_info` population.
- **Important symbols/config:** `load_flt_binary`, `load_flat_file`, `calc_reloc`, `old_reloc`; constants `RELOC_FAILED`, `UNLOADED_LIB`; `MAX_SHARED_LIBS` limitation.
- **Dependencies:** `flat.h`, `target_flat.h` relocation helpers, `loader_build_argptr`, `probe_guest_base`, target mmap/user-memory helpers.
- **Integration role:** Alternative execution path selected by `loader_exec` when magic is `bFLT`.
- **Risks:** Explicitly unsupported compressed formats (`FLAT_FLAG_GZIP/GZDATA`); `old_reloc` notes endian concerns; hard abort on some relocation failures; shared-lib support intentionally minimal.
- **Study notes:** Compare new-format relocation path vs old-format path, then inspect stack sizing/alignment choices for ABI correctness.

## FILE: `sources/virtualization-containers/qemu/linux-user/gen-vdso-elfn.c.inc`
- **Purpose:** ELF32/ELF64-shared implementation template used by the VDSO post-processor.
- **Important symbols/config:** `elfN(process)`, `elfN(search_symtab)`, bswap helpers, DYNAMIC-entry validation, relocation emission via `output_reloc`.
- **Dependencies:** Included twice by `gen-vdso.c` with `elf32_`/`elf64_` specialization.
- **Integration role:** Validates and rewrites VDSO metadata into relocatable form for runtime embedding.
- **Risks:** Strict assumptions (single load segment shape, no external deps, no real dynamic relocs) can fail with toolchain/linker changes.
- **Study notes:** Trace validation failures and emitted relocation offsets to understand runtime `load_elf_vdso` patching expectations.

## FILE: `sources/virtualization-containers/qemu/linux-user/gen-vdso.c`
- **Purpose:** Build-time tool that reads a VDSO ELF and emits C arrays (`*_image`, `*_relocs`, `VdsoImageInfo`).
- **Important symbols/config:** CLI options `-o/-p/-r/-s`; `output_reloc`; ELF class/endianness dispatch to `elf32_process`/`elf64_process`.
- **Dependencies:** `gen-vdso-elfn.c.inc`, libc file I/O, `elf.h`.
- **Integration role:** Produces generated source consumed by linux-user runtime (`get_vdso_image_info` path in loader).
- **Risks:** Hard-fails on malformed/unexpected VDSO shape; assumes full file read; correctness tied to architecture symbol naming for sigreturn offsets.
- **Study notes:** Reproduce generation for one target and compare produced reloc list against runtime relocation loop in `load_elf_vdso`.

## FILE: `sources/virtualization-containers/qemu/linux-user/ioctls.h`
- **Purpose:** Declarative ioctl translation table (macro-driven) for linux-user ioctl emulation.
- **Important symbols/config:** `IOCTL`, `IOCTL_SPECIAL`, `IOCTL_IGNORE` entries; thunk type descriptors (`TYPE_*`, `MK_STRUCT`, `MK_PTR`, arrays); many feature-guarded sections.
- **Dependencies:** Consumed by ioctl dispatcher/generator code that expands these entries into lookup/handlers.
- **Integration role:** Core ABI bridge for ioctl command number and payload layout conversion.
- **Risks:** Very large, manually maintained surface; kernel ioctl evolution can introduce mismatches; some entries are explicitly partial or unsupported.
- **Study notes:** For debugging ioctl issues, first locate the specific command entry and whether it uses generic thunking vs special handler.

## FILE: `sources/virtualization-containers/qemu/linux-user/linux_loop.h`
- **Purpose:** Vendored loop-device header compatibility layer for older hosts.
- **Important symbols/config:** `struct loop_info`, `struct loop_info64`, loop flags, crypto IDs, `LOOP_*` ioctl numbers.
- **Dependencies:** Linux kernel type headers (`asm/types.h`, etc.).
- **Integration role:** Stabilizes ioctl structure/constant availability independent of host header age.
- **Risks:** Potential drift from modern kernel API if not updated; ABI fields must match target translation expectations.
- **Study notes:** Cross-check against ioctl table entries for LOOP commands and thunked struct definitions.

## FILE: `sources/virtualization-containers/qemu/linux-user/linuxload.c`
- **Purpose:** Generic loader utilities: exec preparation, argv/env stack pointer table builder, image-source read/mmap abstraction, and top-level format dispatch.
- **Important symbols/config:** `prepare_binprm`, `loader_exec`, `loader_build_argptr`, `imgsrc_read`, `imgsrc_read_alloc`, `imgsrc_mmap`, `memcpy_to_target`.
- **Dependencies:** `loader.h`, target user-memory lock/unlock helpers, ELF/bFLT loaders.
- **Integration role:** Central entry used by `main.c` to load either ELF or bFLT and prepare runtime metadata.
- **Risks:** Mixed error style (negative errno vs fatal exit in some branches); `imgsrc_mmap` has strong assumptions/assertions for in-memory images.
- **Study notes:** Start with `loader_exec` dispatch logic, then inspect `ImageSource` fast-path cache behavior for header/program-header reads.

## FILE: `sources/virtualization-containers/qemu/linux-user/loader.h`
- **Purpose:** Shared loader interface contract for linux-user.
- **Important symbols/config:** `ImageSource`, `linux_binprm`, `VdsoImageInfo`, `BPRM_BUF_SIZE`, loader and arch-hook prototypes.
- **Dependencies:** Used by `linuxload.c`, `elfload.c`, `flatload.c`, and target-specific code implementing hooks (`get_elf_hwcap*`, `arch_parse_elf_property`, core-dump regs copy).
- **Integration role:** Defines cross-module ABI for executable loading pipeline.
- **Risks:** Hook contract fragility (compile-time stubs/fallbacks can hide missing arch implementations until runtime assertions).
- **Study notes:** Track which hooks are mandatory per target vs guarded by `HAVE_*` macros.

## FILE: `sources/virtualization-containers/qemu/linux-user/main.c`
- **Purpose:** Linux-user emulator entrypoint: argument/env parsing, CPU/TCG/bootstrap init, guest VA policy, loader invocation, syscall/signal runtime start.
- **Important symbols/config:** global runtime knobs (`guest_base`, `reserved_va`, `mmap_min_addr`, `guest_stack_size`), `arg_table` option/env mapping, `parse_args`, `fork_start/fork_end`, `main`.
- **Dependencies:** Broad integration across loader, mmap/page subsystems, signal/syscall init, gdbstub, plugins, tracing, perf, crypto/random, CPU loop.
- **Integration role:** Orchestrates full lifecycle from host process startup to guest execution (`cpu_loop`).
- **Risks:** High coupling and global state; subtle correctness around reserved VA selection, binfmt_misc flags (`AT_EXECFD`, `AT_FLAGS_PRESERVE_ARGV0`), and host/target page-size interactions.
- **Study notes:** Read in phases: (1) options/env ingestion, (2) memory/CPU init, (3) `loader_exec` and `image_info` handling, (4) runtime handoff (`syscall_init`, `signal_init`, `cpu_loop`).

