# Folder Research: sources/arch-packaging/packages/glibc

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 20
- Recursive files: 26
- Direct child folders: 2

## Direct Child Folders

- `sources/arch-packaging/packages/glibc/LICENSES`
- `sources/arch-packaging/packages/glibc/keys`

## Direct File Signals

### `sources/arch-packaging/packages/glibc/.SRCINFO`

- Status: `OK`
- Machine-readable package metadata for Arch packaging tools. It mirrors `PKGBUILD` outputs for `glibc`, `lib32-glibc`, and `glibc-locales`.
- - `pkgbase=glibc`, `pkgver=2.43+r22+g8362e8ce10b2`, `pkgrel=2`.

### `sources/arch-packaging/packages/glibc/.git`

- Status: `OK`
- Git submodule/worktree pointer file. It maps this directory to its actual git metadata location.
- - Single entry: `gitdir: ../../../../.git/modules/sources/arch-packaging/packages/glibc`.

### `sources/arch-packaging/packages/glibc/.nvchecker.toml`

- Status: `OK`
- Version-tracking configuration for nvchecker to discover upstream glibc releases/tags.
- - `[glibc]` section uses `source = "git"` and upstream `git = "https://sourceware.org/git/glibc.git"`.

### `sources/arch-packaging/packages/glibc/0001-Linux-Only-define-OPEN_TREE_-macros-in-sys-mount.h-i.patch`

- Status: `OK`
- Backport/fix for glibc `sys/mount.h` to avoid unconditional redefinition of `OPEN_TREE_*` macros (bug 33921) when kernel headers already define them.
- - Targets `sysdeps/unix/sysv/linux/sys/mount.h`.

### `sources/arch-packaging/packages/glibc/0001-include-isolate-__O_CLOEXEC-flag-for-sys-mount.h-and.patch`

- Status: `OK`
- First patch of a two-patch series to decouple `<sys/mount.h>` from `<fcntl.h>` by isolating `__O_CLOEXEC` into dedicated `bits/cloexec.h` headers.
- - Adds `bits/cloexec.h` for generic Linux and arch variants (`alpha`, `hppa`, `sparc`).

### `sources/arch-packaging/packages/glibc/0001-resolv-Check-for-inet_ntop-failure-in-ns_sprintrrf.patch`

- Status: `OK`
- Resolver robustness patch: ensures `ns_sprintrrf` checks `inet_ntop` return values and fails cleanly on conversion errors.
- - File touched: `resolv/ns_print.c`.

### `sources/arch-packaging/packages/glibc/0002-Linux-Only-define-OPEN_TREE_-macros-in-sys-mount.h-i.patch`

- Status: `OK`
- Second patch in the mount/cloexec series to finalize conditional `OPEN_TREE_*` definitions after prior header refactoring.
- - Edits `sysdeps/unix/sysv/linux/sys/mount.h`.

### `sources/arch-packaging/packages/glibc/0002-resolv-Remove-incorrect-parts-of-TSIG-handling-from-.patch`

- Status: `OK`
- Security hardening in resolver text formatting: removes incorrect TSIG parsing/printing logic from deprecated `ns_sprintrrf` (CVE-2026-5435, bug 34033).
- - File touched: `resolv/ns_print.c` in `case ns_t_tsig`.

### `sources/arch-packaging/packages/glibc/0003-resolv-Fix-buffer-overreads-in-ns_sprintrrf-CVE-2026.patch`

- Status: `OK`
- CVE fix patch adding strict RDATA bounds checks in `ns_sprintrrf` to prevent overreads (CVE-2026-6238, bug 34069).
- - File touched: `resolv/ns_print.c`.

### `sources/arch-packaging/packages/glibc/0004-resolv-Add-test-case-tst-ns_sprintrr-bug-34033-bug-3.patch`

- Status: `OK`
- Adds dedicated resolver regression test `tst-ns_sprintrr` to cover buffer overreads and output truncation behavior for `ns_sprintrr`/`ns_sprintrrf`.
- - Updates `resolv/Makefile` to include and link `tst-ns_sprintrr`.

### `sources/arch-packaging/packages/glibc/LICENSE`

- Status: `OK`
- Repository-level license text for Arch packaging contributions in this package directory.
- - Uses permissive 0BSD-like wording:

### `sources/arch-packaging/packages/glibc/PKGBUILD`

- Status: `OK`
- Primary Arch packaging script for building and splitting `glibc`, `lib32-glibc`, and `glibc-locales` from an upstream git commit with local patches.
- - Package identity:

### `sources/arch-packaging/packages/glibc/REUSE.toml`

- Status: `OK`
- REUSE compliance mapping that assigns SPDX copyright and license metadata to file globs.
- - `version = 1`.

### `sources/arch-packaging/packages/glibc/glibc.install`

- Status: `OK`
- Post-upgrade hook script for the main `glibc` package.
- - Defines `post_upgrade()` that runs:

### `sources/arch-packaging/packages/glibc/lib32-glibc.conf`

- Status: `OK`
- Adds `/usr/lib32` to dynamic linker configuration search paths.
- - Single line: `/usr/lib32`.

### `sources/arch-packaging/packages/glibc/lib32-glibc.install`

- Status: `OK`
- Lifecycle hooks for `lib32-glibc` cache management.
- - `post_install()` delegates to `post_upgrade()`.

### `sources/arch-packaging/packages/glibc/locale-gen`

- Status: `OK`
- Shell utility to generate locales listed in `/etc/locale.gen` into `/usr/lib/locale`.
- - Key paths:

### `sources/arch-packaging/packages/glibc/locale.gen.txt`

- Status: `OK`
- Template header for `/etc/locale.gen`, documenting locale generation format and data sources.
- - Describes required line format: `<locale> <charset>`.

### `sources/arch-packaging/packages/glibc/sdt-config.h`

- Status: `OK`
- Configuration header for SystemTap static probe macros (`sys/sdt.h`) indicating assembler feature support.
- - Defines `_SDT_ASM_SECTION_AUTOGROUP_SUPPORT 1`.

### `sources/arch-packaging/packages/glibc/sdt.h`

- Status: `OK`
- Public-domain SystemTap static probe macro header (`<sys/sdt.h>`) used by user-space code to emit probe nop sites and note metadata.
- - Main macro families:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
