# Research: sources/base-system/coreutils/README-package-renamed-to-coreutils

Source group: `group-001139-872d3bddbd37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/.git`
- **Purpose:** Gitlink file indicating this directory is a submodule worktree, not a standalone repo.
- **Important config/symbols:** `gitdir: ../../../.git/modules/sources/base-system/coreutils`.
- **Dependencies:** Parent repository’s `.git/modules/...` layout must exist.
- **Integration role:** Connects this source snapshot to superproject submodule state.
- **Risks / study notes:** Moving/copying this directory without superproject metadata breaks VCS operations.

### `sources/base-system/coreutils/.gitattributes`
- **Purpose:** Git behavior tuning for diffs and whitespace handling.
- **Important config:** `*.texi* diff=texinfo`; `gl/lib/*.diff -whitespace`.
- **Dependencies:** Optional local git config for `diff "texinfo"` `funcname` regex.
- **Integration role:** Improves review quality for Texinfo/docs and imported patch files.
- **Risks / study notes:** If local `diff.texinfo` config is absent, function-context diffs for texi are weaker.

### `sources/base-system/coreutils/.gitignore`
- **Purpose:** Ignore generated build artifacts, autotools outputs, imported gnulib/generated headers, test logs, dist files.
- **Important config:** Extensive root-anchored patterns (`/configure`, `/build-aux/*`, `/lib/*.h`, `/po/*`, `/src/*generated*`, test outputs).
- **Dependencies:** Autotools/gnulib/bootstrap workflows that regenerate many tracked-by-build files.
- **Integration role:** Keeps working tree clean across bootstrap/configure/build/test/dist.
- **Risks / study notes:** Large ignore surface can mask accidentally generated-but-needed files; check `cfg.mk` rules that validate ignore consistency.

### `sources/base-system/coreutils/.gitmodules`
- **Purpose:** Declares gnulib as a git submodule.
- **Important config:** `path = gnulib`, `url = https://git.savannah.gnu.org/git/gnulib.git`.
- **Dependencies:** Git submodule commands, network access unless overridden by local refs.
- **Integration role:** Pins/shareable gnulib integration path used by bootstrap/autogen.
- **Risks / study notes:** Submodule init/update state strongly affects reproducibility and bootstrap success.

### `sources/base-system/coreutils/.mailmap`
- **Purpose:** Canonicalizes contributor names/emails for git logs and generated acknowledgments.
- **Important config:** Many identity mappings and normalization notes.
- **Dependencies:** Git log tooling that honors `.mailmap`.
- **Integration role:** Feeds accurate author attribution (e.g., `THANKS` generation from git history).
- **Risks / study notes:** Incorrect mappings can misattribute contributions; keep synchronized with contributor preference updates.

### `sources/base-system/coreutils/.prev-version`
- **Purpose:** Stores previous release version baseline (`9.11`).
- **Important config:** Single value used in release/changelog stats workflows.
- **Dependencies:** Release scripts/README-release commands that diff `v$oldrel..`.
- **Integration role:** Drives announcement metrics and version-range reporting.
- **Risks / study notes:** Stale value causes incorrect release counts/changelog spans.

### `sources/base-system/coreutils/.vg-suppressions`
- **Purpose:** Valgrind suppression rules for known/irrelevant libc/loader/test artifacts.
- **Important symbols:** Named suppression blocks (`libc_dl_open`, `jm_libc_sigaction`, `utimensat-NULL`, etc.).
- **Dependencies:** Valgrind Memcheck and platform-specific library symbol names.
- **Integration role:** Reduces noise during memory-check test runs.
- **Risks / study notes:** Suppressions can hide real regressions if too broad; many entries are legacy glibc-version specific.

### `sources/base-system/coreutils/.x-update-copyright`
- **Purpose:** Regex whitelist of files targeted by copyright-year update tooling.
- **Important config:** Anchored patterns for key top-level/docs/scripts/tests files.
- **Dependencies:** `update-copyright` gnulib tooling.
- **Integration role:** Controls automated legal-header maintenance scope.
- **Risks / study notes:** Missing files won’t be updated; overbroad patterns can produce unintended churn.

### `sources/base-system/coreutils/AUTHORS`
- **Purpose:** Program-to-author mapping for coreutils binaries.
- **Important symbols:** Lines like `ls: Richard M. Stallman, David MacKenzie`.
- **Dependencies:** Manual maintenance and consistency with program list.
- **Integration role:** Author attribution source for docs/release context.
- **Risks / study notes:** Drift risk when new utilities are added/renamed; includes UTF-8 names.

### `sources/base-system/coreutils/COPYING`
- **Purpose:** Canonical GNU GPL v3 license text distributed with project.
- **Important config:** GPL version 3 terms, “or later” usage guidance in boilerplate examples.
- **Dependencies:** Legal compliance for distribution/modification.
- **Integration role:** Project-wide licensing baseline.
- **Risks / study notes:** Operationally static; legal obligations apply especially to redistribution and corresponding source provisions.

### `sources/base-system/coreutils/HACKING`
- **Purpose:** Detailed contributor workflow and project conventions.
- **Important rules/symbols:** Branch/rebase flow, commit-log format, brace/style rules, tests requirements, FSF assignment note, `make syntax-check`/`distcheck`.
- **Dependencies:** Git, GNU toolchain, project scripts/tests.
- **Integration role:** Maintainer policy document governing patch quality and process.
- **Risks / study notes:** Some version/tool references are historical; core policy points (tests, logs, style, no ChangeLog edits) remain central.

### `sources/base-system/coreutils/Makefile.am`
- **Purpose:** Top-level automake build orchestration (non-recursive includes + subdirs).
- **Important symbols/config:**
  - `SUBDIRS = po . gnulib-tests`
  - Generated artifacts: `m4/cu-progs.m4`, `src/cu-progs.mk`, `src/single-binary.mk`, `.version`
  - Dist hooks: `gen-ChangeLog`, `rm_subst`, tarball prep
  - Integrity checks: `check-ls-dircolors`, `check-git-hook-script-sync`
  - Install behavior: `install-exec-hook` for single-binary symlink/shebang/hardlink mode.
- **Dependencies:** Autoconf/automake, perl/sed/sort, git presence for changelog generation, included `*/local.mk`.
- **Integration role:** Central build graph connecting gnulib, src/doc/man/tests pipelines.
- **Risks / study notes:** Complex shell pipelines and text transforms are brittle across non-GNU environments; single-binary install path is operationally sensitive.

### `sources/base-system/coreutils/README`
- **Purpose:** User-facing package overview, utility list, compatibility notes, bug-reporting guidance.
- **Important config:** Program inventory; POSIX conformance knobs (`POSIXLY_CORRECT`, `_POSIX2_VERSION`); bug-report command examples.
- **Dependencies:** NEWS/INSTALL/README-hacking/HACKING references.
- **Integration role:** Entry-point doc for users and contributors.
- **Risks / study notes:** Program list and instructions can drift if not regenerated/updated with build definitions.

### `sources/base-system/coreutils/README-hacking`
- **Purpose:** Build-from-git and contribution quick guide.
- **Important symbols:** `make -f cfg.mk` pipeline; optional gnulib submodule pull; warning about GCC warnings; patch submission flow.
- **Dependencies:** bootstrap/autotools stack, gnulib, optional vc-dwim.
- **Integration role:** Bridges checkout state to successful developer build and patch submission.
- **Risks / study notes:** Some tooling suggestions (vc-dwim/ChangeLog mention) may reflect broader GNU workflow more than current coreutils “no explicit ChangeLog edits” policy in HACKING.

### `sources/base-system/coreutils/README-install`
- **Purpose:** Coreutils/system-specific build caveats beyond generic `INSTALL`.
- **Important config/issues:** C99 compiler requirement, HP-UX 64-bit header bug patch, vendor `make` incompatibilities, 32-bit `time_t`/Y2038 notes, root-test execution guidance, autotools warnings.
- **Dependencies:** Platform toolchain behavior and shell/make variants.
- **Integration role:** Troubleshooting reference for portability/build failures.
- **Risks / study notes:** Contains legacy platform advice; still useful for diagnosing exotic systems.

### `sources/base-system/coreutils/README-package-renamed-to-coreutils`
- **Purpose:** Historical rename notice (fileutils/textutils/sh-utils -> coreutils).
- **Important config:** Points to project page, FAQ, mailing lists.
- **Dependencies:** External GNU web/list infrastructure.
- **Integration role:** Legacy context for users arriving from old package names.
- **Risks / study notes:** Mostly archival; low operational impact.

### `sources/base-system/coreutils/README-prereq`
- **Purpose:** Developer prerequisite tooling catalog and bootstrap example.
- **Important symbols:** Tool list (autoconf/automake/bison/gettext/git/etc.); sample local-prefix build flow.
- **Dependencies:** Network/package manager/source tarballs.
- **Integration role:** Supports successful `bootstrap`/`configure` in source checkouts.
- **Risks / study notes:** Version examples can age; authoritative minimums are in `bootstrap.conf` `buildreq`.

### `sources/base-system/coreutils/README-release`
- **Purpose:** Maintainer release runbook.
- **Important steps/symbols:** clean master flow, hydra CI check, `./bootstrap`, fs-magic updates, root+expensive tests, `do-release-commit-and-tag`, `make TYPE`, gnupload, signing/verification, announcements, manual update.
- **Dependencies:** CI services, Savannah, GNU upload infra, GPG, kernel headers for fs-magic check.
- **Integration role:** Encodes release governance and reproducibility process.
- **Risks / study notes:** External-service/process dependencies can change; treat as checklist but validate URLs/tooling at release time.

### `sources/base-system/coreutils/README-valgrind`
- **Purpose:** Script-like guide to wrap binaries with valgrind and run tests.
- **Important symbols/config:** Generates `src/vg/*` wrappers; valgrind options (`--leak-check=full`, `--track-fds=yes`, `--num-callers`), optional suppressions file `/tmp/cu-vg`.
- **Dependencies:** `make`, valgrind path, shell tools, test harness.
- **Integration role:** Developer diagnostics workflow for memory issues.
- **Risks / study notes:** Edits suggested for `tests/local.mk` are manual and easy to forget to revert; hardcoded `/usr/bin/valgrind`.

### `sources/base-system/coreutils/THANKS.in`
- **Purpose:** Template for non-commit-author contributor acknowledgments.
- **Important config:** Sorted name/email list; comments explain auto-merging with git authors into generated `THANKS`.
- **Dependencies:** `thanks-gen`, `.mailmap`, git log extraction, UTF-8 locale handling.
- **Integration role:** Input data for `THANKS` generation rule in `Makefile.am`.
- **Risks / study notes:** Very large manually curated list; sorting/duplication hygiene enforced by syntax-check rules in `cfg.mk`.

### `sources/base-system/coreutils/THANKStt.in`
- **Purpose:** Template preamble for translator-team acknowledgments.
- **Important symbols:** Static heading consumed in `THANKS-to-translators` generation.
- **Dependencies:** `po/LINGUAS` and make rule in `Makefile.am`.
- **Integration role:** Forms translator thanks output artifact.
- **Risks / study notes:** Minimal content; depends on translation project data freshness.

### `sources/base-system/coreutils/TODO`
- **Purpose:** Backlog/idea registry for possible future work.
- **Important items:** portability fixes, algorithm improvements, feature ideas, deprecated-option cleanup, test coverage, pending contributions.
- **Dependencies:** Mailing list context and codebase evolution.
- **Integration role:** Opportunity list, not binding roadmap.
- **Risks / study notes:** Explicitly stale in parts; must validate relevance on list archives/issues before implementation.

### `sources/base-system/coreutils/bootstrap`
- **Purpose:** Generated all-in-one bootstrap driver (network pull + local generation phases).
- **Important symbols/config:**
  - Two-phase flow: `autopull` (fetch/update gnulib/translations) + `autogen` (gnulib import, autoreconf, generated files).
  - Core functions: `check_build_prerequisites`, `prepare_GNULIB_SRCDIR`, `upgrade_bootstrap`, `update_po_files`, `symlink_to_dir`.
  - Options/env: `--pull/--gen`, `--bootstrap-sync`, `--no-git`, `GNULIB_SRCDIR`, `GNULIB_REFDIR`, `GNULIB_URL`.
- **Dependencies:** git/autotools/autopoint/libtoolize/gnulib-tool/perl/sed/find/wget/sha1 tools.
- **Integration role:** Critical entrypoint to make a VCS checkout buildable and synchronized with gnulib/gettext assets.
- **Risks / study notes:** Large generated script with portability branches; failures often stem from tool versions, submodule state, or locale/tool behavior differences.

### `sources/base-system/coreutils/bootstrap.conf`
- **Purpose:** Package-specific bootstrap policy/config consumed by `bootstrap`.
- **Important symbols/config:**
  - Massive `gnulib_modules` selection plus `avoided_gnulib_modules`.
  - `gnulib_tool_option_extras` (`--with-tests`, `--symlink`, custom makefile/test base).
  - `buildreq` minimum tool versions.
  - Hooks: `bootstrap_post_import_hook` (regenerate program lists/single-binary mk, copy `tests/init.sh`), `bootstrap_epilogue` (patch po makefile, install git hooks).
- **Dependencies:** gnulib-tool, scripts in `build-aux/`, gettext/autotools stack.
- **Integration role:** Defines imported gnulib surface and reproducible bootstrap outputs.
- **Risks / study notes:** Module list changes can have wide compile/test impact; hook scripts are high-leverage and should be reviewed after gnulib updates.

### `sources/base-system/coreutils/cfg.mk`
- **Purpose:** Project-specific maintainer/syntax-check policy layered onto `maint.mk`.
- **Important symbols/config:**
  - Packaging/release knobs (`XZ_OPT=-8e`, announcement settings, manual URLs).
  - Many `sc_*` lint/invariant checks (style, diagnostics quoting, test hygiene, docs/man consistency, AUTHORS/THANKS consistency, gnulib patch validity, fs magic formatting, etc.).
  - Extensive exemption regexes for known exceptions.
- **Dependencies:** GNU make, git, grep/sed/perl/find, project-generated artifacts, maintainer tooling.
- **Integration role:** Encodes quality gates and repository-wide conventions used by `make syntax-check`/maintainer workflows.
- **Risks / study notes:** Policy density is high; false positives/portability edge cases are managed via exemptions, so edits should include corresponding rule/exemption review.

