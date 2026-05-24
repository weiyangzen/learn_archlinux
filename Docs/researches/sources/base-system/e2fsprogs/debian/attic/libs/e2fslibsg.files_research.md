# Research: sources/base-system/e2fsprogs/debian/attic/libs/e2fslibsg.files

Source group: `group-001498-1931888db7e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/debian/attic/libs/comerr2g.files`
- Purpose: Debian file list for the `comerr2g` binary package; selects runtime shared objects for `libcom_err`.
- Important symbols/config:  
  - `lib/libcom_err.so.?.*` captures fully versioned SONAME files.  
  - `lib/libcom_err.so.?` captures major-version symlink.
- Dependencies: Indirectly tied to debhelper `dh_movefiles`/`dh_install` flow in `rules`; package metadata is in `control`.
- Integration role: Defines the exact runtime library payload split out from the main build into `comerr2g`.
- Risks: Glob patterns assume one-digit SONAME major (`?`); multi-digit majors would not match cleanly.
- Study notes: Classic Debian `.files` split pattern used before modern `debian/*.install` conventions.

## `sources/base-system/e2fsprogs/debian/attic/libs/control`
- Purpose: Multi-binary Debian control manifest for legacy e2fsprogs packaging (`e2fsprogs`, `comerr2g`, `ss2g`, `e2fslibsg`, and `-dev` packages).
- Important symbols/config:
  - `Essential: yes` on `e2fsprogs`.
  - Heavy use of `Conflicts`/`Provides` for transition handling (`ext2fs2g`, `uuid1g`, etc.).
  - `Depends: ${shlibs:Depends}` and `${libcdev:Depends}` indicate substitution from build tooling.
  - `Standards-Version: 2.4.0.0` shows this is very old Debian policy era.
- Dependencies: Runtime packages depend on shared-lib dependency resolution; dev packages depend on corresponding runtime libs and libc dev package.
- Integration role: Governs binary package boundaries and upgrade/transition behavior for split libraries.
- Risks:
  - Legacy package names (`*g` suffix) and old conflict rules can be fragile in modern repos.
  - Transitional/conflict constraints are version-sensitive and easy to break during refactors.
- Study notes: Descriptions document library intent: `libcomerr` for error handling, `libss` for command parser generation, `libe2p/libuuid/libext2fs` developer usage.

## `sources/base-system/e2fsprogs/debian/attic/libs/e2fslibsg.files`
- Purpose: File list for `e2fslibsg` runtime shared-library package.
- Important symbols/config:
  - `lib/*.so.?.*` and `lib/*.so.?` include versioned shared objects and SONAME links for multiple libs.
  - `usr/doc/e2fslibsg/*` includes package doc payload.
- Dependencies: Depends on prior staged install into `debian/tmp` and doc/symlink setup in `rules`.
- Integration role: Broadly captures all runtime `.so` artifacts intended for the consolidated e2fs library runtime package.
- Risks:
  - Broad wildcard may accidentally include unintended libraries if build output layout changes.
  - Same one-digit-major assumption via `?`.
- Study notes: This package appears to aggregate several runtime libs that later ecosystems often split more granularly.

## `sources/base-system/e2fsprogs/debian/attic/libs/rules`
- Purpose: Full legacy `debian/rules` makefile driving configure/build/install/package split for multiple binary packages.
- Important symbols/config:
  - Version extraction: `MAIN_VERSION` from changelog; `COMERR_VERSION`/`SS_VERSION` from `Makefile.in`; majors via `$(word 1,$(subst ., ,...))`.
  - Build config: `../configure --enable-elf-shlibs --enable-dynamic-e2fsck --with-ccopts=...`.
  - Arch-specific branch for `alpha` sets `LIBC-DEV=libc6.1-dev`; otherwise `libc6-dev`.
  - Uses older debhelper flow (`dh_movefiles`, explicit manpage installs, manual substvars writes).
  - Generates package versions for sublibs with `dh_gencontrol ... -v$(LIB_VERSION)-$(MAIN_VERSION)`.
- Dependencies:
  - Toolchain: `make`, `dpkg`, `debhelper` (old behavior assumptions), `texi2html`, `sed`.
  - Source tree layout assumptions (`lib/et`, `lib/ss`, `doc`, `misc/findsuper`).
- Integration role:
  - Central orchestrator for splitting runtime/dev/doc assets across `e2fsprogs`, `e2fslibsg`, `comerr*`, `ss*`.
  - Adjusts helper scripts (`compile_et`, `mk_cmds`) to use installed support paths.
- Risks:
  - Strong coupling to old debhelper semantics and directory conventions.
  - Manual cleanup (`rmdir ...`) and manual man/doc handling can fail with layout drift.
  - Version parsing from `Makefile.in` is brittle if upstream build files change format.
- Study notes:
  - Good reference for historical Debian multi-binary packaging patterns and SONAME-driven package naming.
  - `LD_LIBRARY_PATH=$(builddir)/lib:/lib:/usr/lib dh_shlibdeps` shows explicit local-lib resolution during dependency scan.

## `sources/base-system/e2fsprogs/debian/attic/libs/ss2g.files`
- Purpose: File list for `ss2g` runtime package containing `libss`.
- Important symbols/config:
  - `lib/libss.so.?.*` for fully versioned shared library.
  - `lib/libss.so.?` for SONAME symlink.
- Dependencies: Consumed by debhelper file-moving step; metadata and relationships defined in `control`.
- Integration role: Isolates `libss` runtime shared library from the main package and dev package.
- Risks: Same single-character SONAME-major glob limitation as other `.files` manifests.
- Study notes: Mirrors `comerr2g.files` pattern, indicating consistent split policy for auxiliary runtime libs.

