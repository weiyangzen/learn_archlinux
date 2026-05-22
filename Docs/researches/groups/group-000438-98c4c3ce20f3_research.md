# Group Research Trace: group-000438-98c4c3ce20f3

## Scope summary
This group covers the Arch Linux `glibc` packaging subtree metadata, build recipe, install hooks, locale tooling, licensing annotations, imported SystemTap probe headers, and a focused patch stack for Linux header compatibility plus resolver CVE hardening/tests.

Key themes identified:
- Split-package toolchain packaging (`glibc`, `lib32-glibc`, `glibc-locales`) with architecture-conditional behavior.
- Patch-driven stabilization for Linux 7.0+ `sys/mount.h` macro interactions.
- Security backports for resolver `ns_sprintrrf` (CVE-2026-5435 and CVE-2026-6238) with dedicated regression test addition.
- Operational post-install scripts for locale and iconv cache maintenance.
- Mixed licensing/provenance managed via `REUSE.toml`.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/packages/glibc/.SRCINFO_research.md`
- `Docs/researches/sources/arch-packaging/packages/glibc/.git_research.md`
- `Docs/researches/sources/arch-packaging/packages/glibc/.nvchecker.toml_research.md`
- `Docs/researches/sources/arch-packaging/packages/glibc/0001-Linux-Only-define-OPEN_TREE_-macros-in-sys-mount.h-i.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/glibc/0001-include-isolate-__O_CLOEXEC-flag-for-sys-mount.h-and.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/glibc/0001-resolv-Check-for-inet_ntop-failure-in-ns_sprintrrf.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/glibc/0002-Linux-Only-define-OPEN_TREE_-macros-in-sys-mount.h-i.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/glibc/0002-resolv-Remove-incorrect-parts-of-TSIG-handling-from-.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/glibc/0003-resolv-Fix-buffer-overreads-in-ns_sprintrrf-CVE-2026.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/glibc/0004-resolv-Add-test-case-tst-ns_sprintrr-bug-34033-bug-3.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/glibc/LICENSE_research.md`
- `Docs/researches/sources/arch-packaging/packages/glibc/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/packages/glibc/REUSE.toml_research.md`
- `Docs/researches/sources/arch-packaging/packages/glibc/glibc.install_research.md`
- `Docs/researches/sources/arch-packaging/packages/glibc/lib32-glibc.conf_research.md`
- `Docs/researches/sources/arch-packaging/packages/glibc/lib32-glibc.install_research.md`
- `Docs/researches/sources/arch-packaging/packages/glibc/locale-gen_research.md`
- `Docs/researches/sources/arch-packaging/packages/glibc/locale.gen.txt_research.md`
- `Docs/researches/sources/arch-packaging/packages/glibc/sdt-config.h_research.md`
- `Docs/researches/sources/arch-packaging/packages/glibc/sdt.h_research.md`
