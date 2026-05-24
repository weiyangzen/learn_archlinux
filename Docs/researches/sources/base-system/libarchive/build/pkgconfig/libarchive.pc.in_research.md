# Research: sources/base-system/libarchive/build/pkgconfig/libarchive.pc.in

Source group: `group-003602-b042429d3356`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/libarchive/build/pkgconfig/libarchive.pc.in`

**Purpose**
- Template for generating `libarchive.pc` (pkg-config metadata) at build/install time.
- Exposes compile/link flags and dependency info so downstream projects can consume `libarchive` correctly.

**Important symbols / configuration**
- `prefix`, `exec_prefix`, `libdir`, `includedir`: substituted install paths (`@...@` placeholders filled by configure/build system).
- `Name`, `Description`, `Version`: package identity metadata (`Version` from `@VERSION@`).
- `Cflags: -I${includedir}`: public header include path.
- `Cflags.private: -DLIBARCHIVE_STATIC`: extra compile define intended for static-link consumers.
- `Libs: -L${libdir} -larchive`: public linker flags for normal use.
- `Libs.private: @LIBS@`: additional link libs needed when statically linking.
- `Requires.private: @LIBSREQUIRED@`: private pkg-config dependency chain (static/private resolution).

**Dependencies**
- Build-time substitution depends on configure variables/macros for paths, version, and private deps.
- Runtime/tooling dependency on `pkg-config` consumers honoring `Libs.private` / `Requires.private`.

**Integration role**
- Sits at packaging boundary between `libarchive` build outputs and external consumers.
- Helps prevent under-linking in static builds while keeping dynamic-link interface minimal.

**Risks / gotchas**
- Incorrect `@LIBS@` or `@LIBSREQUIRED@` expansion can break static linking or produce missing symbols.
- Wrong `prefix/libdir/includedir` substitution causes unusable compiler/linker flags.
- `Cflags.private` support varies by tooling/workflows; some consumers may ignore it.

**Study notes**
- Verify generated `libarchive.pc` after configure/install (especially private deps) in target distro/toolchain.
- Compare dynamic vs static `pkg-config --libs libarchive` behavior to confirm expected dependency exposure.


