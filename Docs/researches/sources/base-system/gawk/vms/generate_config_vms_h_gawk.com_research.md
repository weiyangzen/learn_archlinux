# Research: sources/base-system/gawk/vms/generate_config_vms_h_gawk.com

Source group: `group-002192-35e46f42c98a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/gawk/vms/gawk_release_note_start.txt`
- **Purpose:** Human-facing release/install note for the OpenVMS GAWK package and PCSI transition context.
- **Important config/symbols:** `GNV$GNU`, `SYS$POSIX_ROOT`, `BIN`, required `gnv$startup.com`, DECC feature defaults, extension path `gnv$gnu:[usr.lib.gawk]`.
- **Dependencies:** OpenVMS/GNV packaging conventions, PCSI producer naming, CRTL/RMS behavior, SourceForge GNV/VMS-Ports docs.
- **Integration role:** Operational contract for admins installing/upgrading kit; explains why startup ordering and directory layout matter.
- **Risks:** Documents known destructive uninstall bugs in old GNV kits and mount-point bug (`[vms$common.gnv]`), manual recovery needed in some cases.
- **Study notes:** Treat this as deployment policy and incident playbook, not code spec.

## FILE: `sources/base-system/gawk/vms/gawk_verb.com`
- **Purpose:** Generates `gawk_verb.cld` from `gawk.cld` for command table usage.
- **Important symbols/config:** Rewrites `image gawk` to `image gnv$gnu:[usr.bin]gnv$gawk`.
- **Dependencies:** DCL file I/O, `f$locate`, CLD syntax.
- **Integration role:** Bridges build-time CLD and install-time command definition requirements.
- **Risks:** String match is literal; if source CLD formatting changes, rewrite may miss.
- **Study notes:** Small transform script; verify produced CLD when command verb behavior changes.

## FILE: `sources/base-system/gawk/vms/gawkmisc.vms`
- **Purpose:** VMS-specific OS glue for core gawk runtime (argv/name handling, file/path behaviors, I/O capability checks).
- **Important symbols/config:** `gawk_name`, `os_arg_fixup`, `optimal_bufsize`, `files_are_same`, logical translation via `SYS$TRNLNM`; constants `DEFPATH`, `DEFLIBPATH`, `ENVSEP`.
- **Dependencies:** VMS services `SYS$GETDVIW`, `SYS$FILESCAN`, `SYS$TRNLNM`; CRTL/stat/isatty behavior.
- **Integration role:** Normalizes executable naming/path semantics and runtime behavior so portable gawk code can operate on VMS.
- **Risks:** Complex path heuristics; subtle failures with EFS/CRTL/RMS edge cases and mixed UNIX/VMS path forms.
- **Study notes:** `gawk_name()` is high-value for debugging invocation mismatches and test failures.

## FILE: `sources/base-system/gawk/vms/generate_config_vms_h_gawk.com`
- **Purpose:** Produces VMS overlay config header (`config_vms.h`) and compatibility shims.
- **Important symbols/config:** Defines/undefines around `HAVE_*`, `DEFPATH`, `PIPES_SIMULATED`, `SHLIBEXT`, exit mapping via `vms_exit`, hide/restore of conflicting identifiers before includes.
- **Dependencies:** CRTL version macros (`__CRTL_VER`, `__DECC_VER`, `__VMS_VER`), VMS headers, redirected include model.
- **Integration role:** Central compile-time compatibility layer allowing GNU/autoconf assumptions to run on OpenVMS.
- **Risks:** Dense generated text with many conditional hacks; malformed emitted lines or stale feature assumptions can break builds/runtime.
- **Study notes:** This is effectively policy code for platform adaptation; diff generated header between toolchain versions.

## FILE: `sources/base-system/gawk/vms/gnv_gawk_startup.com`
- **Purpose:** Startup procedure ensuring `GNV$GNU` is defined correctly at boot/system startup.
- **Important symbols/config:** Fallbacks for legacy `GNU:` and older destination file/logical naming (`GNV$PCSI_DESTINATION`, `GNV_PCSI_DESTINATION`).
- **Dependencies:** System logical name table, architecture-specific startup fragments.
- **Integration role:** Ensures gawk and related binaries resolve into correct GNV tree before use.
- **Risks:** Transition-era branching is fragile; wrong destination mapping can split filesystem roots.
- **Study notes:** Needed early in startup chain before gawk use; aligns with release note warnings.

## FILE: `sources/base-system/gawk/vms/inttypes.h`
- **Purpose:** Supplies missing/incorrect `inttypes` pieces for GNULIB/OpenVMS.
- **Important symbols/config:** `PRI*MAX` format macros, VAX fallback integer typedefs.
- **Dependencies:** `__DECC_VER`, `__CRTL_VER`, `__VAX`, fake include path strategy.
- **Integration role:** Stabilizes format specifier and integer type availability across old/new CRTL.
- **Risks:** Typo risk present (`unit16_t` appears instead of `uint16_t`) and macro drift across compilers.
- **Study notes:** Verify against compiler-provided headers to avoid duplicate/conflicting typedefs.

## FILE: `sources/base-system/gawk/vms/make_pcsi_gawk_kit_name.com`
- **Purpose:** Computes PCSI kit/version naming and exports logicals for downstream packaging steps.
- **Important symbols/config:** `GNV_PCSI_PRODUCER`, `GNV_PCSI_PRODUCER_FULL_NAME`, parsed `PACKAGE_VERSION`, optional `VMS_ECO_LEVEL`, outputs `GNV_PCSI_KITNAME` and `GNV_PCSI_FILENAME_BASE`.
- **Dependencies:** `config.h`, optional `[.vms]vms_eco_level.h`, system arch detection.
- **Integration role:** Naming authority for product/package identifiers used by kit build/publish scripts.
- **Risks:** Strict string parsing of `config.h`; nonstandard version strings can produce invalid kit names.
- **Study notes:** Critical for reproducible kit naming; test with pre-release and ECO variants.

## FILE: `sources/base-system/gawk/vms/math.h`
- **Purpose:** VMS shim for math behavior needed by GNULIB, mainly VAX `copysign`.
- **Important symbols/config:** `vms_copysign`, macro override `#define copysign vms_copysign`.
- **Dependencies:** `<vms_fake_path/math.h>`, VAX-only condition.
- **Integration role:** Avoids missing libc symbol issues on VAX.
- **Risks:** Macro override can surprise third-party code expecting function symbol semantics.
- **Study notes:** Minimal wrapper; safe focus area when floating-point portability issues appear.

## FILE: `sources/base-system/gawk/vms/pcsi_gawk_file_list.txt`
- **Purpose:** Declarative manifest for kit staging/install content (dirs/files/optional links).
- **Important symbols/config:** Ordered format: links, dirs, files; includes binaries, extensions, docs, manpages, startup scripts.
- **Dependencies:** Consumed by staging/build scripts (`stage_gawk_install.com`, PCSI desc/text generation).
- **Integration role:** Single inventory source for what ships.
- **Risks:** Commented-out link/info/man7 entries indicate partial packaging; manifest drift causes missing artifacts.
- **Study notes:** Validate this list whenever adding/removing installed files.

## FILE: `sources/base-system/gawk/vms/pcsi_product_gawk.com`
- **Purpose:** End-to-end kit build driver: compile (if needed), stage, generate metadata, package `.pcsi`, optional zip.
- **Important symbols/config:** Requires `GNV_PCSI_PRODUCER`, `GNV_PCSI_PRODUCER_FULL_NAME`, `STAGE_ROOT`; calls multiple helper scripts.
- **Dependencies:** MMK/MMS, previously generated artifacts, PCSI `product package` command.
- **Integration role:** Main packaging pipeline orchestrator.
- **Risks:** Sensitive to helper script outputs and naming; possible variable typo (`m_dir`) in source list assembly.
- **Study notes:** Best entry point for reproducing full kit build.

## FILE: `sources/base-system/gawk/vms/posix-cc.sh`
- **Purpose:** Wrapper around VMS `c89` to make configure tests interpret compile/link failures correctly.
- **Important symbols/config:** Checks generated map file for `LINK-W-USEUNDEF`; forces exit failure when unresolved symbols appear.
- **Dependencies:** `c89`, map-file location behavior on VMS POSIX shell.
- **Integration role:** Build-system adapter to reduce false positives in autoconf checks.
- **Risks:** Shell test uses `if [ x -ne 0 ]` literal instead of variable comparison; likely bug.
- **Study notes:** High leverage for configure reliability; test wrapper behavior directly.

## FILE: `sources/base-system/gawk/vms/redirect.h`
- **Purpose:** Macro redirection layer mapping generic calls to VMS or GNU substitutes.
- **Important symbols/config:** Remaps `getopt`, regex, `strftime`, `strcasecmp`, `gettimeofday`, and VMS-specific wrappers (`vms_open`, `vms_popen`, etc.).
- **Dependencies:** Included from `config/custom/awk.h` paths; compile-time flags `VMS_POSIX`, `IN_CONFIG_H`, `VMS_V7`.
- **Integration role:** Core compatibility switchboard between portable source and VMS implementations.
- **Risks:** Global macro remaps can create hidden ABI/API coupling and include-order fragility.
- **Study notes:** Read alongside `vms_misc.c`, `vms_args.c`, and generated config header.

## FILE: `sources/base-system/gawk/vms/remove_old_gawk.com`
- **Purpose:** Cleanup/migration script replacing legacy `awk/gawk` binaries with links to `gnv$...` images.
- **Important symbols/config:** Iterates old utility names, manipulates aliases in `[bin]` and `[usr.bin]`.
- **Dependencies:** VMS file/link semantics (`set file/enter`, `set file/remove`, FID comparisons).
- **Integration role:** Post-install hygiene for transition from older kit layouts.
- **Risks:** Potential path/variable errors (`[user.bin]` looks suspicious; `old_gawk_fid` handling is inconsistent).
- **Study notes:** Should be validated in a disposable test tree before production cleanup.

## FILE: `sources/base-system/gawk/vms/stage_gawk_install.com`
- **Purpose:** Stages/removes deliverables into `new_gnu:[...]` for testing and packaging.
- **Important symbols/config:** Reads `pcsi_gawk_file_list.txt`, routes each file class to staged destination, builds aliases for `gnv$` binaries.
- **Dependencies:** Build outputs in root/`.vms`/`.doc`/`.awklib` trees, VAX/arch-specific handling.
- **Integration role:** Materialization step between build artifacts and PCSI packaging input.
- **Risks:** Heuristic routing by directory/type strings is brittle; VAX name mangling fallbacks are fragile.
- **Study notes:** Key place to inspect when staged tree misses docs/extensions/aliases.

## FILE: `sources/base-system/gawk/vms/stdint.h`
- **Purpose:** Supplies `stdint` compatibility typedefs/macros for older OpenVMS compilers/CRTL.
- **Important symbols/config:** Defines fixed-width types, `INT*_MAX/MIN`, `UINT*_MAX`, pointer/signal limits, `INTMAX_C`/`UINTMAX_C`.
- **Dependencies:** `vms/inttypes.h`, `vms/bitypes.h`, compiler version guards.
- **Integration role:** Foundation for gnulib/gawk integer assumptions on legacy environments.
- **Risks:** Multiple apparent typos (`__DECC_VERSION` vs `__DECC_VER`, `UNIT8_MAX`, `UNIT64_MAX`) could break correctness.
- **Study notes:** Audit against C99 stdint contract before trusting numeric limits.

## FILE: `sources/base-system/gawk/vms/stdio.h`
- **Purpose:** stdio shim for broken/unavailable unlocked stdio behavior and filename/tempdir conventions.
- **Important symbols/config:** `vms_feof_unlocked`, `vms_ferror_unlocked`, optional macro overrides based on `__FP_OPTIMIZATIONS`/`__FP_LOCKING`; `FILENAME_MAX=4096`, `P_tmpdir="/tmp"`.
- **Dependencies:** `vms_fake_path/stdio.h`, internal `FILE` layout fields.
- **Integration role:** Keeps gnulib assumptions consistent with VMS CRTL quirks.
- **Risks:** Macros dereference implementation-private `FILE` internals; potential mismatch across libc versions.
- **Study notes:** Validate with compiler/CRTL upgrades, especially structure layout assumptions.

## FILE: `sources/base-system/gawk/vms/unixlib.h`
- **Purpose:** Minimal substitute for old VAX `unixlib.h` declarations.
- **Important symbols/config:** `environ` declaration variants, legacy Unix-emulation prototypes (`getenv`, `getcwd`, uid/gid APIs).
- **Dependencies:** VAXC/GNUC mode differences.
- **Integration role:** Enables older toolchains to compile code expecting unixlib symbols.
- **Risks:** K&R-style declarations and type looseness can conflict with modern headers.
- **Study notes:** Mostly legacy scaffolding; confine use to old compiler paths.

## FILE: `sources/base-system/gawk/vms/varargs.h`
- **Purpose:** Old-style varargs compatibility for GNU C on VAX.
- **Important symbols/config:** Defines `va_list`, `va_start`, `va_arg`, VMS compatibility helpers `va_count`, `va_start_1`.
- **Dependencies:** Compiler detection (`__GNUC__`) and VAX architecture macros.
- **Integration role:** Supports pre-ANSI varargs consumers in legacy build paths.
- **Risks:** Non-ANSI varargs is fragile and ABI-sensitive.
- **Study notes:** Legacy-only; avoid extending unless targeting old VAX compiler ecosystems.

## FILE: `sources/base-system/gawk/vms/vms.h`
- **Purpose:** Central VMS system-service declarations, constants, helper types/macros.
- **Important symbols/config:** `Itm` item-list struct, `vmswork/vmsfail`, descriptor helper macro, declarations for CLI/LNM/SPAWN/QIO functions.
- **Dependencies:** VMS headers (`iodef`, `clidef`, `fscndef`, `psldef`, `descrip`, `stsdef`).
- **Integration role:** Shared substrate for all VMS-specific C modules.
- **Risks:** Manual fallback constants can diverge from system definitions.
- **Study notes:** Start here to understand service-call signatures used across `vms_*.c`.

## FILE: `sources/base-system/gawk/vms/vms_args.c`
- **Purpose:** Emulates shell-like argv processing under DCL: redirection, wildcard expansion, argument rebuilding.
- **Important symbols/config:** `vms_arg_fixup`, `vms_expand_wildcards`, `vms_define`, handling for `2>&1`, `1>&2`, `>$`, `>+`.
- **Dependencies:** `LIB$FIND_FILE`, `SYS$CRELNM`, stdio reopening with RMS options, optional DCL parser handoff (`vms_gawk`).
- **Integration role:** Critical pre-main normalization when running under DCL.
- **Risks:** Complex command semantics; multiple fatal paths and compatibility assumptions with shell-vs-DCL detection.
- **Study notes:** Primary area for user-facing CLI behavior discrepancies on VMS.

## FILE: `sources/base-system/gawk/vms/vms_cli.c`
- **Purpose:** Thin wrappers over `CLI$` routines and command retrieval/parse flow.
- **Important symbols/config:** `Cli_Present`, `Cli_Get_Value`, `Cli_Parse_Command`.
- **Dependencies:** `CLI$PRESENT`, `CLI$GET_VALUE`, `CLI$DCL_PARSE`, `SYS$CLI`, `SYS$FILESCAN`, condition handler setup.
- **Integration role:** Backend service layer used by `vms_gawk.c` for native DCL parsing.
- **Risks:** Uses undocumented `$CLI` service path; behavior may vary by OS version.
- **Study notes:** Keep paired mental model with command table definitions (`gawk.cld`/`gawk_verb.cld`).

## FILE: `sources/base-system/gawk/vms/vms_crtl_init.c`
- **Purpose:** `LIB$INITIALIZE` module setting CRTL feature defaults and process logicals for GNV/UNIX-like behavior.
- **Important symbols/config:** `set_coe`, `set_feature_default`, `GNV$UNIX_SHELL`, `GNV$GNU` -> `SYS$POSIX_ROOT`, auto-`BIN` definition; many `DECC$*` toggles.
- **Dependencies:** DECC feature APIs (non-VAX), logical name system services (all), compile-time mode macros.
- **Integration role:** Early runtime environment conditioning before main program logic.
- **Risks:** Global behavior changes can affect semantics/perf; wrong shell-mode detection leads to path/filename mode mismatches.
- **Study notes:** Essential for diagnosing “works in shell, fails in DCL” class issues.

## FILE: `sources/base-system/gawk/vms/vms_fwrite.c`
- **Purpose:** Faster terminal `fwrite` implementation and `fclose` tracking for VMS tty performance quirks.
- **Important symbols/config:** `tty_fwrite`, async QIO writes, CR/LF handling macros, channel cache, `NO_TTY_FWRITE`.
- **Dependencies:** VMS QIO services (`SYS$ASSIGN`, `SYS$QIO`, `SYS$SYNCH`, `LIB$GET_EF`), stdio internals.
- **Integration role:** Runtime output performance/behavior layer, especially interactive terminal output.
- **Risks:** Mixing with other stdio ops can desynchronize; complex handling for binary/NUL data and record formats.
- **Study notes:** Investigate here for odd tty flushing or newline behavior.

## FILE: `sources/base-system/gawk/vms/vms_gawk.c`
- **Purpose:** Converts native DCL command syntax into GNU-style argv for gawk main.
- **Important symbols/config:** `vms_gawk`, usage/status handling, qualifier-to-option mapping (`/lint`, `/traditional`, `/profile`, `/input`, `/commands`, etc.).
- **Dependencies:** `Cli_*` wrappers, command table symbol `GAWK_CMD`, `v_add_arg`.
- **Integration role:** Native command UX bridge so gawk can be invoked as true DCL verb.
- **Risks:** Loses relative order between some options (`-e` vs `-f` note in comments), and has strict mutual-exclusion checks.
- **Study notes:** Use this file to map VMS qualifiers to resulting GNU CLI behavior.

## FILE: `sources/base-system/gawk/vms/vms_misc.c`
- **Purpose:** Replacement/augmentation for missing or incompatible VMS CRTL functions.
- **Important symbols/config:** `vms_strerror`, `vms_strdup`, `unlink`, `vms_open`, `vms_devopen`, `vms_gettimeofday`, legacy `tzset/getpgrp`, VAX stat/fstat workarounds.
- **Dependencies:** RMS/FAB/NAM services, CRTL behavior, optional VAX-specific code paths.
- **Integration role:** Core libc adaptation layer underpinning file/time/device semantics.
- **Risks:** Heavy behavior overrides around open/stat; subtle side effects for record formats and directory/device detection.
- **Study notes:** High-priority for debugging file handling, errno mapping, and path/device corner cases.

## FILE: `sources/base-system/gawk/vms/vms_popen.c`
- **Purpose:** Pipe emulation for VMS; either hard-fail stubs or temporary-file simulation with `LIB$SPAWN`.
- **Important symbols/config:** `popen/pclose`, `vms_execute`, logical-name push/pop to protect `SYS$INPUT/SYS$OUTPUT` handling, `PIPES_SIMULATED`.
- **Dependencies:** `LIB$SPAWN`, logical name services (`SYS$TRNLNM`, `SYS$DELLNM`, `SYS$CRELNM/CRELOG`), temp files.
- **Integration role:** Enables gawk features expecting pipes/fork-like behavior in a non-POSIX environment.
- **Risks:** Not true streaming pipes; interleaving semantics differ and can surprise programs.
- **Study notes:** Understand this limitation before interpreting behavior of commands using `|`-like workflows.

## FILE: `sources/base-system/gawk/vms/vms_printf.c`
- **Purpose:** Wrapper functions rewriting unsupported format specifiers before `printf` family calls.
- **Important symbols/config:** `vms_reformat` currently converts `%z` to `%l`; wrappers `vms_printf`, `vms_sprintf`, `vms_fprintf`.
- **Dependencies:** stdarg/stdio/string from `vms_fake_path`.
- **Integration role:** Compatibility shim for newer format usage on older OpenVMS libc.
- **Risks:** Implementation issues likely: allocates `malloc(format_len)` without room for NUL; uses `vprintf/vsprintf/vfprintf` instead of `v*printf` variants.
- **Study notes:** This file needs careful correctness review before production use.

## FILE: `sources/base-system/gawk/vms/vms_sort.com`
- **Purpose:** Tiny wrapper to run `sort` using `sys$command` as input.
- **Important symbols/config:** `define/user sys$input sys$command:`.
- **Dependencies:** VMS `sort` command.
- **Integration role:** Utility helper for build/process scripts expecting stdin-driven sort behavior.
- **Risks:** Minimal; context-dependent behavior if `sys$input` already manipulated.
- **Study notes:** Straightforward compatibility convenience script.

## FILE: `sources/base-system/gawk/vms/vmsbuild.com`
- **Purpose:** Main VMS build script compiling gawk and VMS support objects, generating config/command artifacts, linking executable.
- **Important symbols/config:** Compiler mode selection (`DECC`/`VAXC`/`GNUC`), include/defines (`GAWK,HAVE_CONFIG_H`), explicit object list in `gawk.opt`.
- **Dependencies:** Generated `config.h`, yacc/bison outputs (`awkgram.c`, `command.c`), VMS helper scripts, linker options.
- **Integration role:** Primary manual/native build entrypoint outside MMS automation.
- **Risks:** Long hand-maintained compile/link list is drift-prone; legacy compiler branches may bit-rot.
- **Study notes:** Use as canonical map of required VMS objects and link-time composition.

