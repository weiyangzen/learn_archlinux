# Research: sources/base-system/file/RELEASE-PROCEDURE

Source group: `group-002049-c4b931b3b3b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/file/.cvsignore`
- **Purpose:** Legacy CVS ignore list for generated Autotools/build artifacts and transient outputs.
- **Important symbols/config:** Entries like `configure`, `config.h`, `libtool`, `Makefile`, `.libs`, tarballs, and cache files indicate full in-tree Autotools workflow.
- **Dependencies:** Tied to `autoconf/automake/libtool` generation steps.
- **Integration role:** Confirms this tree has long CVS heritage and still supports generated-file churn in source dir.
- **Risks:** Overlap/conflict with modern `.gitignore` can hide accidental edits to generated files; also includes `.git`/`.gitignore` ignores that are odd in Git-era workflows.
- **Study notes:** Use this mainly as historical context; `.gitignore` is the active ignore control for current development.

### `sources/base-system/file/.git`
- **Purpose:** Git submodule/worktree pointer file (`gitdir: ../../../.git/modules/sources/base-system/file`).
- **Important symbols/config:** Externalized `.git` directory path.
- **Dependencies:** Depends on parent repository’s `.git/modules/...` layout.
- **Integration role:** Indicates this directory is tracked as a nested Git module in the larger repo.
- **Risks:** Copying this directory standalone breaks Git metadata; tools expecting full `.git/` dir may fail.
- **Study notes:** Treat edits here as upstream-subtree work; check parent repo submodule semantics before rebases/updates.

### `sources/base-system/file/.gitignore`
- **Purpose:** Git ignore rules for build products, generated docs, compiled magic DB, and test binaries.
- **Important symbols/config:** Ignores generated Autotools files, `doc/*.1/*.3/*.4`, `magic/magic.mgc`, `src/file`, `tests/test`.
- **Dependencies:** Mirrors Autotools outputs and project directory structure.
- **Integration role:** Keeps repo clean across local builds/tests and generated manpages.
- **Risks:** Generated-but-important outputs can be missed in reviews; cross-check when debugging packaging artifacts.
- **Study notes:** Compare with `.cvsignore` to understand migration from CVS to Git and what outputs are expected.

### `sources/base-system/file/.travis.yml`
- **Purpose:** Legacy CI recipe for Linux/macOS, gcc/clang matrix.
- **Important symbols/config:** Runs `autoreconf -f -i`, `./configure --disable-silent-rules`, `make -j4`, `make -C tests check`.
- **Dependencies:** Requires automake, libtool, make, python, zlib dev headers (apt path shown).
- **Integration role:** Encodes canonical bootstrap/build/test path still echoed in developer docs.
- **Risks:** Travis target is old and likely stale; package names/tool versions may drift from modern CI.
- **Study notes:** Treat as historical “known-good build sequence,” not authoritative CI status.

### `sources/base-system/file/AUTHORS`
- **Purpose:** Defers authorship attribution to `COPYING`.
- **Important symbols/config:** Single-line pointer.
- **Dependencies:** `COPYING` must remain present for attribution.
- **Integration role:** Minimal placeholder reducing duplicated metadata.
- **Risks:** Tooling expecting explicit author list may treat this as incomplete.
- **Study notes:** Use `COPYING`/`README.md`/`ChangeLog` for contributor history instead.

### `sources/base-system/file/COPYING`
- **Purpose:** Project license text (BSD-2-Clause style permissive license with warranty disclaimer).
- **Important symbols/config:** Redistribution conditions for source/binary and liability disclaimer.
- **Dependencies:** Must be distributed with source/binary packaging.
- **Integration role:** Governs legal reuse for `file` and `libmagic`.
- **Risks:** Packaging/compliance risk if omitted; “no export provision” line is historical/legal context and may need downstream policy review.
- **Study notes:** Confirm downstream distro metadata maps to this license correctly.

### `sources/base-system/file/ChangeLog`
- **Purpose:** Primary historical change ledger across releases (security, portability, format support, bugfixes).
- **Important symbols/config:** Recent entries show `5.47` release, Landlock support, integer overflow hardening, regex/decompression/ELF/CDF fixes.
- **Dependencies:** Reflects interactions with `src/`, magic rules, fuzzing findings, and release process.
- **Integration role:** Canonical chronology for regression archaeology and feature provenance.
- **Risks:** Very large/manual log can lag reality; mixed granularity makes automated mining noisy.
- **Study notes:** For root-cause analysis, locate date/PR in ChangeLog first, then inspect matching source commits/tags.

### `sources/base-system/file/DESCRIPT.ION`
- **Purpose:** DOS-style directory description metadata (for 4DOS/Total Commander ecosystem).
- **Important symbols/config:** Human-readable one-line descriptions of top-level files/dirs.
- **Dependencies:** No build dependency; compatibility metadata for alternate file managers.
- **Integration role:** Supplemental project map, especially for non-Unix users/tools.
- **Risks:** Easy to become stale versus actual tree evolution.
- **Study notes:** Useful quick orientation, but trust README/configure files for authoritative behavior.

### `sources/base-system/file/INSTALL`
- **Purpose:** Standard GNU Autotools installation manual template.
- **Important symbols/config:** `./configure; make; make install`, `DESTDIR`, `--prefix`, cross-compilation flags, VPATH builds.
- **Dependencies:** Generic to Autoconf/Automake conventions rather than project-specific logic.
- **Integration role:** Baseline install guidance for downstream builders/packagers.
- **Risks:** Some options described may not be fully implemented by this specific package.
- **Study notes:** Use alongside `README.DEVELOPER` and `configure --help` for project-accurate instructions.

### `sources/base-system/file/MAINT`
- **Purpose:** Maintainer policy + high-level runtime control-flow overview.
- **Important symbols/config:** Documents call chain: `file.c -> magic.c -> fsmagic/compress/is_tar/softmagic/ascmagic/readelf`.
- **Dependencies:** References core source modules and libmagic orchestration.
- **Integration role:** Valuable architecture map for onboarding and debugging classification pipeline.
- **Risks:** Contains outdated process guidance (“CVS”, no redistributing modified versions) and may not reflect modern contribution norms.
- **Study notes:** Keep the control-flow sketch; treat process policy as historical unless echoed in current docs.

### `sources/base-system/file/Makefile.am`
- **Purpose:** Top-level Automake manifest and install directives.
- **Important symbols/config:** `SUBDIRS = src magic tests doc python`; installs `libmagic.pc` via `pkgconfigexec_DATA`.
- **Dependencies:** Automake/libtool toolchain; subdir Makefile.am files.
- **Integration role:** Defines build traversal order and packaging of pkg-config metadata.
- **Risks:** Subdir ordering can affect generated artifacts/tests; changes can break dist/release targets.
- **Study notes:** Entry point for understanding top-level build graph and installation classes (`install-exec` vs `install-data`).

### `sources/base-system/file/NEWS`
- **Purpose:** Redirects release notes to `ChangeLog`.
- **Important symbols/config:** Single-line “See ChangeLog.”
- **Dependencies:** Requires ChangeLog maintenance discipline.
- **Integration role:** Keeps single source of truth for release history.
- **Risks:** Some distro workflows expect condensed NEWS summaries; this file provides none.
- **Study notes:** Always parse `ChangeLog` directly for release highlights.

### `sources/base-system/file/README.DEVELOPER`
- **Purpose:** Contributor bootstrap instructions.
- **Important symbols/config:** Canonical dev loop: `autoreconf -f -i`, `make distclean`, `./configure --disable-silent-rules`, `make`, `make -C tests check`.
- **Dependencies:** autoconf/automake/libtool, compiler, zlib headers; platform package hints.
- **Integration role:** Practical “how to build from checkout” complement to generic `INSTALL`.
- **Risks:** Version references (autoconf/libtool) may lag modern environments.
- **Study notes:** Use this as first-run recipe when reproducing build/test issues locally.

### `sources/base-system/file/README.md`
- **Purpose:** Main project overview for `file(1)` and `libmagic(3)`, with ecosystem links and module index.
- **Important symbols/config:** States release line (`5.x`), key architecture notes, and per-source-file responsibilities.
- **Dependencies:** References external infra: bug tracker, mailing list, fuzzing issues, test framework.
- **Integration role:** Best high-level map of subsystem boundaries and project conventions (magic entry guidelines).
- **Risks:** Some references are legacy (`travis`, `ftp`, historical files like `patchlevel.h` mention).
- **Study notes:** Use module list + MAINT flow together to map static and runtime architecture.

### `sources/base-system/file/RELEASE-PROCEDURE`
- **Purpose:** Maintainer checklist for publishing a new release.
- **Important symbols/config:** Steps include bump `configure.ac`, update `ChangeLog`, run tests, tag (`FILEx_yy`), `make distcheck`, sign tarball, update bugs.astron.com.
- **Dependencies:** CVS-era steps, GPG, release infrastructure (FTP + bug tracker workflow).
- **Integration role:** Encodes source-of-truth release ritual and traceability expectations.
- **Risks:** Contains legacy assumptions (CVS terminology, manual bug tracker operations) that may diverge from current GitHub-first practice.
- **Study notes:** Keep as historical process baseline; verify against current maintainer workflow before automation.

### `sources/base-system/file/TODO`
- **Purpose:** Long-term/refactor ideas; directs active TODO tracking to `doc/file.man`.
- **Important symbols/config:** Proposals around simplifying apprentice logic, buffer API redesign, grouped-rule matching, negative-offset handling.
- **Dependencies:** Closely tied to `softmagic/apprentice/buffer` internals.
- **Integration role:** Captures architectural debt and speculative redesign paths.
- **Risks:** Ideas are intentionally non-committed; implementing directly without current maintainer alignment is risky.
- **Study notes:** Useful for identifying pain points that may explain current complexity in `struct buffer` and recursive magic handling.

### `sources/base-system/file/acinclude.m4`
- **Purpose:** Custom Autoconf macros extending platform capability detection.
- **Important symbols/config:** `AC_STRUCT_TIMEZONE_DAYLIGHT`, `AC_STRUCT_OPTION_GETOPT_H`; probes for `tm_zone`, `tm_isdst`, `tzname`, `daylight`, `struct option`.
- **Dependencies:** Included by `configure.ac` macro processing; impacts generated `config.h` defines.
- **Integration role:** Ensures portability for time/locale/getopt behaviors across divergent libc/platforms.
- **Risks:** Autoconf macro logic is brittle across tool versions; mis-detection can cause subtle runtime/timezone behavior issues.
- **Study notes:** When platform bugs involve time/getopt symbols, inspect resulting `config.h` macros from these checks first.

### `sources/base-system/file/configure.ac`
- **Purpose:** Central build-configuration script source (Autoconf input) for `file` 5.47.
- **Important symbols/config:** Feature toggles for ELF/core, compression libs (`zlib/bz2/xz/zstd/lz/lrzip`), sandboxing (`libseccomp`, `landlock`), warnings, man section split, replacement funcs, final sanity checks, generated Makefiles.
- **Dependencies:** Autoconf/Automake/Libtool, many system headers/libs, custom macros from `acinclude.m4`, `m4/visibility.m4`.
- **Integration role:** Decides portability surface, enabled functionality, and compile-time macros that gate major code paths.
- **Risks:** High coupling and conditional complexity; auto/yes/no semantics can produce environment-specific feature drift; strict `--enable-*` combinations can hard-fail builds.
- **Study notes:** For any behavior discrepancy across systems, start by diffing `config.log` and `config.h` outputs from this script.

### `sources/base-system/file/libmagic.pc.in`
- **Purpose:** Template for pkg-config metadata of `libmagic`.
- **Important symbols/config:** `Name`, `Version=@VERSION@`, `Libs: -lmagic`, `Libs.private: @LIBS@`, `Cflags: -I${includedir}`.
- **Dependencies:** Substituted by `configure` into `libmagic.pc`; consumed by downstream build systems.
- **Integration role:** Primary integration contract for external projects linking against libmagic.
- **Risks:** `Libs.private` accuracy is important for static linking; wrong dependency propagation causes link failures.
- **Study notes:** Validate generated `libmagic.pc` in packaging pipelines, especially when optional compression/sandbox libs are toggled.

