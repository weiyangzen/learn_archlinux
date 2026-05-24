# Research: sources/base-system/tar/gnulib.modules

Source group: `group-009189-75afcb6fed4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/tar/NEWS`
- **Purpose:** Canonical user-visible change log across releases; main signal for behavior/CLI/security changes.
- **Important symbols/config:** Current dev version is `1.35.90 (git)`; highlights new reproducibility options `--set-mtime-command` and `--set-mtime-format`; many extraction safety and correctness fixes.
- **Dependencies:** References runtime behavior tied to libc/kernel features (e.g., `strptime(3)`, symlink handling, file descriptor limits).
- **Integration role:** Release notes for maintainers, packagers, downstream docs/tests, and migration checks between tar versions.
- **Risks:** Very long historical file; easy to miss recent incompatible behavior changes (e.g., transform-empty-name skip, `--one-top-level=DIR` relative-path enforcement).
- **Study notes:** Prioritize `1.35.90` + `1.35` sections first for current behavior; use older entries mainly for regression archaeology.

## FILE: `sources/base-system/tar/README`
- **Purpose:** Top-level user/build intro for GNU tar distribution.
- **Important symbols/config:** Documents configure-time vars like `DEFAULT_ARCHIVE_FORMAT`, `DEFAULT_ARCHIVE`, `DEFAULT_BLOCKING`, `DEFAULT_RMT_DIR`, `--with-rmt`, `--enable-backup-scripts`, `--disable-largefile`.
- **Dependencies:** External tools/programs (`gzip`, `bzip2`, `rmt`, compiler/linker/toolchain expectations).
- **Integration role:** Bridges users from source checkout to `INSTALL`, `NEWS`, and feature expectations.
- **Risks:** Contains historical/dated guidance (old URLs, older compiler caveats, future plans like paxutils merge), so not all statements reflect current status.
- **Study notes:** Treat as orientation + legacy compatibility notes; verify current behavior in `NEWS`, `configure.ac`, and build scripts.

## FILE: `sources/base-system/tar/README-alpha`
- **Purpose:** Minimal marker that this tree/version is pre-release.
- **Important symbols/config:** Explicit “not ready for production use”; bug channel `bug-tar@gnu.org`.
- **Dependencies:** None beyond project process.
- **Integration role:** Release-state guardrail for testers/packagers.
- **Risks:** Easy to overlook in automation; could package or deploy unstable snapshots.
- **Study notes:** Use as policy signal, not technical reference.

## FILE: `sources/base-system/tar/README-hacking`
- **Purpose:** Contributor/developer workflow for Git builds.
- **Important symbols/config:** Required tooling list; `./bootstrap` flow; `--pull` vs `--gen`; testing via Autotest (`tests/testsuite.at`).
- **Dependencies:** Autoconf/Automake/Bison/M4/Gettext/Git/Gzip/Texinfo/Wget, plus gnulib/paxutils and Translation Project downloads.
- **Integration role:** Onboarding and reproducible contributor setup for non-release builds.
- **Risks:** “latest stable” requirement can reduce reproducibility across environments; network/bootstrap coupling may fail offline.
- **Study notes:** Pair with actual `bootstrap` and `bootstrap.conf` for authoritative behavior.

## FILE: `sources/base-system/tar/THANKS`
- **Purpose:** Historical acknowledgments of contributors/reporters.
- **Important symbols/config:** Large sorted name/email list; points to `AUTHORS` and `ChangeLog` for details.
- **Dependencies:** None code-wise.
- **Integration role:** Project provenance/community record.
- **Risks:** Stale contact data; privacy/compliance concerns if redistributed in some contexts.
- **Study notes:** Not useful for runtime/build logic; only for attribution context.

## FILE: `sources/base-system/tar/TODO`
- **Purpose:** Maintainer backlog and feature ideas.
- **Important symbols/config:** Items include sub-second timestamp restore, symlink attribute restore, archive-type checks for `--append`, interoperability, tests, streaming workflow ideas.
- **Dependencies:** Mentions OS APIs (`lutimes`, `lchmod`) and pax interoperability needs.
- **Integration role:** Design intent and unresolved technical debt map.
- **Risks:** Some items may already be done or superseded; cannot be treated as current roadmap without verification.
- **Study notes:** Cross-check each TODO against `NEWS` before planning implementation.

## FILE: `sources/base-system/tar/acinclude.m4`
- **Purpose:** Project-specific Autoconf macros.
- **Important symbols/config:**  
  - `TAR_COMPR_PROGRAM(name, default)` defines `--with-<name>=PROG` and a compile-time `*_PROGRAM` macro.  
  - `TAR_HEADERS_ATTR_XATTR_H` probes xattr headers/functions/libs and defines `HAVE_XATTRS`.
- **Dependencies:** Autoconf/Automake m4, linker lookup in `libattr`, xattr syscall/library availability.
- **Integration role:** Extends `configure.ac` with compressor and Linux xattr feature detection.
- **Risks:** Feature detection may vary across distros/platforms; partial xattr support can create subtle build/runtime mismatches.
- **Study notes:** Track resulting `config.h` defines when debugging compression/xattr behavior.

## FILE: `sources/base-system/tar/bootstrap`
- **Purpose:** Generated top-level bootstrap orchestrator (network pull + local generation).
- **Important symbols/config:** Two-phase model (`--pull`, `--gen`), self-upgrade (`--bootstrap-sync`), gnulib source selection (`GNULIB_SRCDIR`, `GNULIB_REFDIR`, `GNULIB_URL`), prerequisite/version checks, gettext `.po` update flow.
- **Dependencies:** Shell toolchain, git, autotools, gnulib, gettext/autopoint, libtoolize, optional translation network access.
- **Integration role:** Core developer entrypoint to materialize generated build files and imported gnulib/paxutils assets.
- **Risks:** Marked “DO NOT EDIT! GENERATED AUTOMATICALLY!”; local edits are fragile and can be overwritten. Network and submodule state are common failure points.
- **Study notes:** For project-specific behavior, read `bootstrap.conf` hooks rather than editing this file directly.

## FILE: `sources/base-system/tar/bootstrap.conf`
- **Purpose:** Tar-specific customization layer consumed by `bootstrap`.
- **Important symbols/config:** Sets `source_base=gnu`, `gnulib_name=libgnu`; defines avoided gnulib modules; extends `XGETTEXT_OPTIONS`; reads optional local `.bootstrap`; hooks:
  - `bootstrap_post_pull_hook`: initializes/updates git submodules.
  - `bootstrap_post_import_hook`: imports paxutils DISTFILES, creates placeholder `ChangeLog`, generates `m4/paxutils.m4`.
- **Dependencies:** `paxutils` submodule layout (`DISTFILES` manifests), git submodule availability.
- **Integration role:** Encodes how GNU tar composes gnulib + paxutils into this tree.
- **Risks:** Build/bootstrap breaks if paxutils submodule missing/out-of-sync; symlink strategy may be problematic on some filesystems.
- **Study notes:** This is the main file to inspect when bootstrap output diverges from upstream gnulib defaults.

## FILE: `sources/base-system/tar/configure.ac`
- **Purpose:** Primary Autoconf configuration spec for GNU tar.
- **Important symbols/config:**  
  - `AC_INIT([GNU tar], [1.35.90], [bug-tar@gnu.org])`  
  - Autotools setup, gnulib init (`gl_EARLY`, `gl_INIT`), paxutils macro call `tar_PAXUTILS`.  
  - Feature toggles/probes: POSIX ACLs, xattrs, iconv, compressors, remote shell path, default archive format/device/blocking/quoting style, warning policy (`--enable-gcc-warnings`), backup scripts.
  - Output targets: top Makefile plus `doc/`, `gnu/`, `lib/`, `po/`, `scripts/`, `rmt/`, `src/`, tests config.
- **Dependencies:** Autoconf 2.71+, automake, gnulib macros/modules, gettext 0.21, platform headers/libs (`acl`, `attr`, iconv, etc.).
- **Integration role:** Single source of truth for portability decisions and compile-time behavior.
- **Risks:** Dense portability logic; environment-variable overrides can silently alter defaults; feature probes may differ across hosts.
- **Study notes:** When diagnosing build differences, inspect `config.log` in tandem with this file’s checks and `acinclude.m4` macros.

## FILE: `sources/base-system/tar/directory`
- **Purpose:** GNU package metadata entry (catalog/registry style), not runtime code.
- **Important symbols/config:** Descriptive fields (`%%name`, `%%category`, `%%programs`, `%%repository`, `%%version`, maintainers, docs, license).
- **Dependencies:** None operational.
- **Integration role:** Historical distribution metadata.
- **Risks:** Clearly stale (e.g., old release/version/repository pointers from 2004-era metadata), so unreliable for current operational decisions.
- **Study notes:** Treat as archival info only.

## FILE: `sources/base-system/tar/gnulib.modules`
- **Purpose:** Declarative list of gnulib modules imported for tar.
- **Important symbols/config:** Large module set covering portability, parsing, filesystem ops, ACL/SELinux helpers, i18n, diagnostics, time/Y2038 (`year2038-recommended`), etc.
- **Dependencies:** Consumed by bootstrap/gnulib-tool; resolved with additional avoid/exclude rules in `bootstrap.conf`.
- **Integration role:** Defines the portability/runtime utility substrate tar builds upon (`libgnu`).
- **Risks:** Module list drift can introduce ABI/behavior/toolchain changes indirectly; debugging may require tracing into gnulib-generated files.
- **Study notes:** Read alongside `bootstrap.conf` (`avoided_gnulib_modules`) and generated `gnu/` contents to understand effective dependency surface.

