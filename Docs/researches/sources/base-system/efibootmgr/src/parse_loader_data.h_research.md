# Research: sources/base-system/efibootmgr/src/parse_loader_data.h

Source group: `group-001996-22c4d481e8c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/efibootmgr/src/.gitignore`
- **Purpose:** Ignores local build outputs and generated man pages in `src/`.
- **Important symbols/config:** `*.8`, `efibootmgr`, `eficonman`, `efibootnext`, `efibootdump`.
- **Dependencies:** Tied to build artifacts from `Makefile`/`Android.mk`.
- **Integration role:** Keeps source tree clean for VCS during native and Android-style builds.
- **Risks/study notes:** `*.8` ignores all section-8 man pages in this dir, including generated docs you may want to inspect locally.

## `sources/base-system/efibootmgr/src/Android.mk`
- **Purpose:** Android-x86 build recipe for `efibootmgr` executable.
- **Important symbols/config:** `LOCAL_MODULE=efibootmgr`; `LOCAL_STATIC_LIBRARIES=libefivar`; `LOCAL_CFLAGS` includes strict warnings, `EFIBOOTMGR_VERSION`, and `DEFAULT_LOADER="\\elilo.efi"`.
- **Dependencies:** `efi.c`, `efibootmgr.c`, `parse_loader_data.c`, and `../Make.version`.
- **Integration role:** Produces installer-target binary at `$(TARGET_INSTALLER_OUT)/sbin`.
- **Risks/study notes:** Only builds `efibootmgr` (not `efibootdump`/`eficonman`/`efibootnext`); `-Werror` can break build on newer toolchains.

## `sources/base-system/efibootmgr/src/Makefile`
- **Purpose:** Primary native build/install orchestration.
- **Important symbols/config:** `BINTARGETS=efibootmgr efibootdump`; sources grouped per tool; `PKGS=efivar efiboot popt`; targets include man pages.
- **Dependencies:** Includes `../Make.version`, `../Make.rules`, `../Make.defaults`; dependency generation via `Make.deps`.
- **Integration role:** Builds binaries, handles dep files, and installs into `$(sbindir)` and `$(mandir)/man8`.
- **Risks/study notes:** `eficonman`/`efibootnext` recipes exist but are not in `BINTARGETS`; `clean` aggressively removes local outputs.

## `sources/base-system/efibootmgr/src/efi.c`
- **Purpose:** Shared EFI variable/device-path helpers used by CLI tools, especially load option creation.
- **Important symbols/config:** `read_var_names()`, `read_boot_var_names()`, `make_linux_load_option()`, `get_extra_args()`, internal `read_stdin()` and path option mapping.
- **Dependencies:** `efivar`/`efiboot` APIs (`efi_get_next_variable_name`, `efi_generate_*_device_path`, `efi_loadopt_create`, arg encoders), global `opts` from `efibootmgr`.
- **Integration role:** Converts CLI options into binary EFI load options and enumerates Boot#### names.
- **Risks/study notes:** `get_extra_args()` accumulates `needed += off` inside loop (non-obvious sizing behavior); IPv6 netboot path explicitly unimplemented (`ENOSYS`); stdin read capped (~64 KiB).

## `sources/base-system/efibootmgr/src/efi.h`
- **Purpose:** EFI-facing shared definitions and API declarations for this module.
- **Important symbols/config:** load option attribute bitmasks, mirror-variable GUID/name constants, `ADDRESS_RANGE_MIRROR_VARIABLE_DATA`.
- **Dependencies:** `efivar.h` types (`efi_guid_t`), stdint/dirent.
- **Integration role:** Contract between `efi.c` and callers like `efibootmgr.c`.
- **Risks/study notes:** Packed struct layout is firmware-facing; any field/order changes are ABI-sensitive.

## `sources/base-system/efibootmgr/src/efibootdump.8.in`
- **Purpose:** Manpage template for `efibootdump`.
- **Important symbols/config:** options `--guid`, `--file`, positional variable names.
- **Dependencies:** Matches runtime behavior in `efibootdump.c`.
- **Integration role:** User-facing docs for dumping EFI load options from vars/files.
- **Risks/study notes:** Option description line says “accepted by efibootmgr” (likely copy/paste wording issue).

## `sources/base-system/efibootmgr/src/efibootdump.c`
- **Purpose:** CLI to decode and display a single/multiple EFI load options from firmware vars or saved files.
- **Important symbols/config:** `print_boot_entry()`, `main()` popt parsing (`-g`, `-f`, `-v`), `efi_loadopt_*` and `parse_raw_text()`.
- **Dependencies:** `popt`, localization (`gettext`), `efivar`/`efiboot`, `parse_loader_data`.
- **Integration role:** Diagnostic companion to `efibootmgr`; validates and prints option payloads.
- **Risks/study notes:** Uses `alloca()` for file-sized reads and formatted buffers; prints raw optional bytes as printable chars/dots; has a debug-like `printf("%d\n", __LINE__)` on invalid load options.

## `sources/base-system/efibootmgr/src/efibootmgr.8.in`
- **Purpose:** Main manpage template for `efibootmgr`.
- **Important symbols/config:** full option surface (create/delete/order/bootnext/timeout/path modes/mirror/signature listing), examples, `@@DEFAULT_LOADER@@` substitution token.
- **Dependencies:** Should track CLI behavior in `efibootmgr.c`.
- **Integration role:** Canonical operational guidance for UEFI boot manager manipulation.
- **Risks/study notes:** Large interface surface; useful as behavior checklist when auditing code-path parity.

## `sources/base-system/efibootmgr/src/efibootmgr.c`
- **Purpose:** Primary tool implementing Boot/Driver/SysPrep entry management and related EFI variable operations.
- **Important symbols/config:** global `opts`; `var_entry_t`; creation/deletion/order functions (`make_var`, `delete_var`, `set_order`, `add_to_order`, `remove_dupes_from_order`); mirror and signature support.
- **Dependencies:** `efivar`/`efiboot` APIs, `efi.c` helpers, `parse_loader_data`, `list.h`, `error.h`, `getopt_long`.
- **Integration role:** Core orchestrator: parse CLI, read existing entries, mutate firmware variables, then print resulting state.
- **Risks/study notes:** Many `exit()` paths in helper functions; mutates EFI NVRAM directly (high impact); duplicate/legacy compatibility logic for lowercase hex variable names; optional data decoding branches (UCS-2/raw/GUID/shim special-case) are subtle and worth focused tests.

## `sources/base-system/efibootmgr/src/efibootmgr.h`
- **Purpose:** Central option/state struct and constants shared across source files.
- **Important symbols/config:** `efibootmgr_opt_t` fields for path mode, IP/netboot, create/delete/order flags, mirror controls, mode toggles.
- **Dependencies:** consumed by `efibootmgr.c` and `efi.c`.
- **Integration role:** Single source of truth for runtime option state (`extern efibootmgr_opt_t opts`).
- **Risks/study notes:** Bitfields + mixed signed/unsigned ints need careful defaults; changes here ripple broadly.

## `sources/base-system/efibootmgr/src/efibootnext.c`
- **Purpose:** Intended helper to choose a matching boot entry and set `BootNext`.
- **Important symbols/config:** matcher model (`struct matcher`, `match_sense`), popt options for criteria and selection mode (`use-first`, `use-last`, `sorter`).
- **Dependencies:** `popt`, standard C libs.
- **Integration role:** Planned advanced selection frontend around existing EFI boot entries.
- **Risks/study notes:** Provided source appears incomplete/unfinished (control-flow and braces not fully closed, no EFI write path present), so behavior is likely stub-level in this snapshot.

## `sources/base-system/efibootmgr/src/eficonman.c`
- **Purpose:** Console-variable inspector for UEFI `ConIn*`/`ConOut*`/`ErrOut*`.
- **Important symbols/config:** `do_list()` reads known variable names and formats multi-instance device paths.
- **Dependencies:** `efivar`/`efiboot` path helpers, `popt`, localization.
- **Integration role:** Auxiliary diagnostic tool alongside `efibootmgr`.
- **Risks/study notes:** Read-only listing only; error paths use `err()/errx()` (process exits), so partial output is possible on malformed device paths.

## `sources/base-system/efibootmgr/src/error.h`
- **Purpose:** Inline error/warning wrappers that integrate libc-style messaging with efivar error-trace stack.
- **Important symbols/config:** `error()`, `errorx()`, `warning()`, `cond_warning()`, `conditional_error_reporter()`.
- **Dependencies:** global `verbose`, efivar trace APIs (`efi_error_get`, `efi_error_clear`).
- **Integration role:** Uniform diagnostics used across tools.
- **Risks/study notes:** `warning*`/`cond_warning` use `vprintf`/`printf` (stdout) instead of stderr; many wrappers call `exit()`, reducing recoverability.

## `sources/base-system/efibootmgr/src/fix_coverity.h`
- **Purpose:** Build-time compatibility shim to avoid Coverity parser failures around `_Float128` in glibc headers.
- **Important symbols/config:** temporary macro override of `__COVERITY_GCC_VERSION_AT_LEAST`; x86_64/gcc>=7 conditional include hack.
- **Dependencies:** Coverity preprocessor environment and glibc internals (`bits/floatn.h`).
- **Integration role:** Included early in C files to keep static-analysis builds functional.
- **Risks/study notes:** Toolchain-specific hack; potentially fragile across libc/compiler changes.

## `sources/base-system/efibootmgr/src/list.h`
- **Purpose:** Embedded Linux-kernel-style intrusive doubly linked list implementation.
- **Important symbols/config:** `LIST_HEAD`, `list_add`, `list_add_tail`, `list_del`, `list_for_each`, `list_for_each_safe`, `list_entry`.
- **Dependencies:** None beyond standard C struct semantics.
- **Integration role:** Core container for in-memory variable entry tracking in `efibootmgr.c`.
- **Risks/study notes:** No type safety or runtime checks; misuse can silently corrupt list links.

## `sources/base-system/efibootmgr/src/parse_loader_data.c`
- **Purpose:** Parses EFI load-option optional data into displayable text/GUID form.
- **Important symbols/config:** `parse_efi_guid()`, `parse_raw_text()`.
- **Dependencies:** `efi_guid_to_id_guid`, stdio formatting, `efi.h`.
- **Integration role:** Shared formatter used by `efibootmgr`/`efibootdump` display paths.
- **Risks/study notes:** `parse_raw_text()` switches entire output to hex if any byte is non-printable; this is simple but coarse for mixed binary/text payloads.

## `sources/base-system/efibootmgr/src/parse_loader_data.h`
- **Purpose:** Public header for loader-data parser helpers.
- **Important symbols/config:** function prototypes for GUID/raw parsing.
- **Dependencies:** `stdint.h`, `efi.h`.
- **Integration role:** Interface boundary consumed by tools that render optional data.
- **Risks/study notes:** Minimal API; any parser extension will require coordinated updates in callers’ parser-selection logic.

