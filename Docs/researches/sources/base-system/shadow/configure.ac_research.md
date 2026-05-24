# Research: sources/base-system/shadow/configure.ac

Source group: `group-004421-852d58e5d05b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/.editorconfig`
- Purpose: Minimal editor policy for C sources.
- Important symbols/configuration: `root = true`; `[*.{c,h}] indent_style = tab`.
- Dependencies: Consumed by EditorConfig-aware editors/IDEs only.
- Integration role: Enforces tab-indentation consistency in C headers/sources across contributors.
- Risks: Very narrow scope; non-C files have no style guidance, so formatting drift is possible elsewhere.
- Study notes: Confirms project intentionally prefers tabs in core C code.

## FILE: `sources/base-system/shadow/.git`
- Purpose: Git indirection file for submodule/worktree layout.
- Important symbols/configuration: `gitdir: ../../../.git/modules/sources/base-system/shadow`.
- Dependencies: Parent repository’s `.git/modules/...` structure.
- Integration role: Binds this directory to its own Git metadata inside the superproject.
- Risks: Moving/copying this directory outside parent repo breaks VCS operations.
- Study notes: Treat this folder as a Git submodule checkout, not a standalone repo clone.

## FILE: `sources/base-system/shadow/.gitignore`
- Purpose: Ignore generated build artifacts, autotools outputs, packaging outputs, and test artifacts.
- Important symbols/configuration: Patterns for objects/libs (`*.o`, `lib*.a`), autotools files (`configure`, `Makefile.in`, `autom4te.cache`), gettext/po generated files, Python test artifacts (`.venv`, `__pycache__`, `tests/system/artifacts`).
- Dependencies: Build system (autotools/gettext/libtool), test tooling.
- Integration role: Keeps source tree clean and prevents committing generated/transient files.
- Risks: Broad patterns can hide accidentally important files if naming overlaps.
- Study notes: Useful map of generated files and build pipeline outputs.

## FILE: `sources/base-system/shadow/AUTHORS.md`
- Purpose: Maintainer/contributor attribution and release-signing key references.
- Important symbols/configuration: Maintainer timeline; key file paths under `keys/` with fingerprints.
- Dependencies: `keys/` directory (not shown here), release process using signed tags/tarballs.
- Integration role: Trust metadata for provenance and contributor history.
- Risks: “List may be incomplete”; maintainer “now” wording can stale without updates.
- Study notes: High-value for verifying release signatures and ownership history.

## FILE: `sources/base-system/shadow/COPYING`
- Purpose: Project license declaration and default licensing policy.
- Important symbols/configuration: SPDX `BSD-3-Clause`; rule that files may override via SPDX header or custom license text.
- Dependencies: Per-file SPDX headers in source tree.
- Integration role: Legal baseline for redistribution/modification and compliance.
- Risks: Mixed-licensing model requires per-file checks; assuming global BSD for every file can be wrong.
- Study notes: Compliance workflows must inspect file-level SPDX, not only this top-level file.

## FILE: `sources/base-system/shadow/Makefile.am`
- Purpose: Top-level automake orchestration for subdirectories and distribution hooks.
- Important symbols/configuration: `SUBDIRS` includes `lib`, optional `libsubid`, `src po doc etc tests/unit`, optional `man`; `CLEANFILES`; custom `dist-hook` that rewrites test directory layout in dist tarball.
- Dependencies: Automake/autoconf/libtool toolchain; conditionals `ENABLE_SUBIDS`, `ENABLE_REGENERATE_MAN`.
- Integration role: Defines build traversal order and packaging-time tarball transformations.
- Risks: `dist-hook` directory renames are fragile; failures can silently produce malformed release tarballs.
- Study notes: Dist packaging behavior is nontrivial and should be tested with `make distcheck`.

## FILE: `sources/base-system/shadow/NEWS`
- Purpose: Long-form historical changelog across many releases.
- Important symbols/configuration: Tracks security fixes (many CVEs), PAM/SELinux/audit shifts, CLI behavior changes, option additions/removals, i18n/manpage updates.
- Dependencies: Reflects behavior of many components (`su`, `login`, `passwd`, `useradd`, etc.) and external stacks (PAM, libc, SELinux, nscd).
- Integration role: Primary historical source for regressions, compatibility breaks, and security evolution.
- Risks: Extremely long and partially legacy; top section includes an old “UNRELEASED” block, so chronology interpretation needs care.
- Study notes: Best used as forensic reference; pair with tagged release diffs for precise behavior at a given version.

## FILE: `sources/base-system/shadow/README`
- Purpose: Project overview, links, contribution entry points.
- Important symbols/configuration: Describes core tools (`pwconv`, `useradd`, `groupmod`, etc.); upstream URLs; contact channels; points to `STABLE.md` and contribution docs.
- Dependencies: External web resources and internal docs under `doc/contributions/`.
- Integration role: Onboarding document for users/contributors.
- Risks: Link targets or communication channels may age.
- Study notes: Content is functionally duplicated by `README.md`.

## FILE: `sources/base-system/shadow/README.md`
- Purpose: Markdown-formatted primary README with same content as `README`.
- Important symbols/configuration: Same project intro, links, contacts, contributions guidance.
- Dependencies: Same as `README`.
- Integration role: Likely canonical display file for Git hosting UIs.
- Risks: Duplication with `README` can diverge if only one is updated.
- Study notes: Prefer one source of truth or keep sync checks to avoid drift.

## FILE: `sources/base-system/shadow/SECURITY.md`
- Purpose: Security support and vulnerability reporting policy.
- Important symbols/configuration: “Only latest release is supported”; responsible contacts + key fingerprints.
- Dependencies: Maintainer availability and key validity.
- Integration role: Defines disclosure path for security issues.
- Risks: Narrow support window may leave downstream stable consumers unsupported upstream.
- Study notes: Important for triage SOPs and coordinated disclosure routing.

## FILE: `sources/base-system/shadow/STABLE.md`
- Purpose: Documents maintained stable branch(es) and where to get code/tarballs.
- Important symbols/configuration: Lists `4.15.x` stable branch with primary/mirror Git and tarball URLs.
- Dependencies: External mirrors and maintainer-hosted infrastructure.
- Integration role: Guides consumers needing maintenance branch instead of mainline.
- Risks: Branch list can become stale if not updated for newer supported series.
- Study notes: Cross-check with release tags and SECURITY policy when selecting deployment baseline.

## FILE: `sources/base-system/shadow/acinclude.m4`
- Purpose: Custom autoconf macros for XML catalog detection and validation.
- Important symbols/configuration: `JH_PATH_XML_CATALOG`, `JH_CHECK_XML_CATALOG`; `--with-xml-catalog`; `XMLCATALOG`, `XML_CATALOG_FILE`; failure behavior via `AC_MSG_ERROR`.
- Dependencies: `xmlcatalog` executable and local XML catalog entries (DocBook DTD/XSL URIs).
- Integration role: Enables manpage regeneration checks when DocBook tooling is requested.
- Risks: Uses `AC_RUN_LOG` command execution at configure-time; missing catalog entries hard-fail man regeneration path.
- Study notes: This is a portability chokepoint for documentation builds.

## FILE: `sources/base-system/shadow/autogen.sh`
- Purpose: Bootstrap script for developers to regenerate autotools files and run `configure` with strict defaults.
- Important symbols/configuration: `autoreconf -v -f --install`; aggressive `CFLAGS` with many `-Werror=*`; configure defaults include `--enable-lastlog --disable-logind --enable-man --enable-maintainer-mode --enable-shared --without-libpam --with-selinux`.
- Dependencies: Autotools stack and full build deps for selected options.
- Integration role: Standardized maintainer/developer setup path for local builds.
- Risks: Strict `-Werror` may break on compiler/version differences; option set differs from distro builds (notably PAM disabled, logind disabled).
- Study notes: Good reference for upstream “strict build” expectations, but not necessarily production packaging defaults.

## FILE: `sources/base-system/shadow/configure.ac`
- Purpose: Central build-configuration logic for feature detection, options, conditionals, and generated makefiles.
- Important symbols/configuration: Version `4.19.0`; ABI vars for `libsubid`; extensive `--enable/--with` feature flags (PAM, SELinux, audit, ACL, attr, btrfs, subids, lastlog, logind, su, nscd/sssd, bcrypt/yescrypt, fcaps, vendordir, syslog); many `AC_DEFINE`/`AM_CONDITIONAL` outputs.
- Dependencies: Autoconf/automake/libtool/gettext/pkg-config; optional system libs (`libpam`, `libselinux`, `libsemanage`, `libaudit`, `libacl`, `libcrypt`, `libbsd`, `libsystemd`, `libtcb`, `cmocka`, `econf`).
- Integration role: Governs compile-time capability matrix and which subdirs/features are built; emits final feature summary.
- Risks: High complexity and many conditional paths increase combinatorial build/test surface; hard errors for missing requested deps can surprise packagers; security-relevant behavior depends on compile-time choices (PAM vs non-PAM, syslog, su build).
- Study notes: This is the highest-value file for understanding platform support, attack surface toggles, and packaging policy knobs.

