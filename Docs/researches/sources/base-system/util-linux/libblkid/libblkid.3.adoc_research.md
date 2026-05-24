# Research: sources/base-system/util-linux/libblkid/libblkid.3.adoc

Source group: `group-009241-70cbcb47bb28`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/libblkid/COPYING`

**Purpose**  
Defines the licensing terms for `libblkid`: LGPL-2.1-or-later.

**Important symbols/configuration**  
Text references authoritative full license at `../Documentation/licenses/COPYING.LGPL-2.1-or-later`.

**Dependencies**  
No code/build dependency; legal dependency on bundled license text location.

**Integration role**  
Included in release artifacts (see `Makemodule.am`), ensuring downstream consumers receive library license terms.

**Risks**  
License mismatch risk if packaging omits the referenced full license file or if metadata elsewhere declares a conflicting license string.

**Study notes**  
Treat this as policy input for redistribution/compliance checks, not implementation behavior.

---

## `sources/base-system/util-linux/libblkid/Makemodule.am`

**Purpose**  
Automake fragment wiring `libblkid` submodules, docs, pkg-config file, manpage, and extra distribution files.

**Important symbols/configuration**  
`BUILD_LIBBLKID`, `ENABLE_GTK_DOC`, `SUBDIRS += libblkid/docs`, `pkgconfig_DATA += libblkid/blkid.pc`, `MANPAGES += libblkid/libblkid.3`, `EXTRA_DIST += libblkid/COPYING`.

**Dependencies**  
Includes `libblkid/src/Makemodule.am` and `libblkid/samples/Makemodule.am`; conditional doc build depends on GTK-doc enablement.

**Integration role**  
Bridges top-level Automake build to libblkid’s code/docs/install outputs and ensures metadata/manpage are shipped.

**Risks**  
Feature-flag drift between Automake and Meson paths can cause inconsistent install contents (docs/pkg-config/manpages).

**Study notes**  
Compare with `meson.build` to audit parity during dual-build-system maintenance.

---

## `sources/base-system/util-linux/libblkid/blkid.pc.in`

**Purpose**  
Template for generating `blkid.pc` pkg-config metadata for consumers.

**Important symbols/configuration**  
Substitutions: `@prefix@`, `@exec_prefix@`, `@usrlib_execdir@`, `@includedir@`, `@LIBBLKID_VERSION@`; exported flags: `Cflags: -I${includedir}/blkid`, `Libs: -L${libdir} -lblkid`.

**Dependencies**  
Depends on configure-time variable substitution from build system.

**Integration role**  
Primary integration contract for external build systems (`pkg-config --cflags --libs blkid`).

**Risks**  
Incorrect `libdir` or version substitution breaks downstream linking/discovery; path mistakes can silently misconfigure cross-builds.

**Study notes**  
Validate generated `.pc` against Meson `pkgconfig.generate(...)` output to ensure equivalent fields.

---

## `sources/base-system/util-linux/libblkid/libblkid.3.adoc`

**Purpose**  
AsciiDoc source for `libblkid(3)` API/library behavior documentation.

**Important symbols/configuration**  
Documents high-level cache behavior (`BLKID_FILE`), config override (`BLKID_CONF`), probing/tag flags like `BLKID_SUBLKS_*`, and key exported tags (`TYPE`, `UUID`, `LABEL`, `FSSIZE`, etc.).

**Dependencies**  
Includes shared manpage fragments: `man-common/bugreports.adoc`, `man-common/footer-lib.adoc`, optional translation include.

**Integration role**  
Developer-facing contract for usage model, environment variables, and expected probe/tag semantics.

**Risks**  
Doc/code drift: if tag support or behavior changes in source but manpage is not updated, integrators may rely on stale semantics.

**Study notes**  
Useful map for tracing runtime behavior to source areas: cache/config/probe/superblocks/topology modules in `meson.build` source list.

---

## `sources/base-system/util-linux/libblkid/meson.build`

**Purpose**  
Meson build definition for generating headers, compiling/linking shared+static `blkid`, exporting dependency objects, and publishing pkg-config data.

**Important symbols/configuration**  
`build_libblkid` gate; generated header via `configure_file(src/blkid.h.in -> blkid.h)`; version defs (`LIBBLKID_*`); source inventories (`lib_blkid_sources`); Linux-conditional topology sources; symbol version script (`src/libblkid.sym`) via linker arg probe; `both_libraries('blkid', ...)`; `declare_dependency`; `pkgconfig.generate`; optional `meson.override_dependency('blkid', ...)`.

**Dependencies**  
Internal: `list_h`, `dir_include`, `lib_common`, `lib_econf`; platform feature checks `have_dirfd`/`have_ddfd`; compiler/linker capability for `--version-script`.

**Integration role**  
Canonical Meson integration point consumed by parent build; exposes `blkid_dep`/`blkid_static_dep` for internal linking and pkg-config for external consumers.

**Risks**  
Large static source list increases maintenance burden and omission risk when new probe modules are added.  
Conditional link-script usage can produce differing exported-symbol behavior across toolchains.  
Hard error when neither `dirfd` nor `ddfd` exists enforces portability boundary that may fail on niche platforms.

**Study notes**  
This file is the best index of libblkid architecture slices: core (`cache/config/probe`), partition scanners, superblock signatures, and topology backends.  
Parity-check with `Makemodule.am` is important in mixed build environments.

