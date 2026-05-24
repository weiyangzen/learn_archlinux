# Research: sources/security/gnupg/COPYING.LGPL21

Source group: `group-026406-aa0120b9cb84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnupg/.git`
- **Purpose:** Declares this directory as a Git submodule working tree by pointing to the real Git dir (`../../../.git/modules/sources/security/gnupg`).
- **Important symbols/config:** Single `gitdir:` pointer; no code/config logic beyond submodule linkage.
- **Dependencies:** Parent repository must have initialized submodule metadata under `.git/modules/...`.
- **Integration role:** Enables independent history/state for `sources/security/gnupg` while embedded in a larger repo.
- **Risks:** Broken relative path if repo layout changes or submodule not initialized.
- **Study notes:** Treat this as repository plumbing, not project source.

## FILE: `sources/security/gnupg/.git-blame-ignore-revs`
- **Purpose:** Lists commits to ignore in `git blame` (formatting/spelling-only churn).
- **Important symbols/config:** Three commit hashes with comments (`indent`, `doc` cleanup).
- **Dependencies:** Git tooling that supports `blame.ignoreRevsFile`.
- **Integration role:** Improves author tracing fidelity by hiding non-semantic refactors.
- **Risks:** Overuse can hide meaningful edits if commit selection is sloppy.
- **Study notes:** Good signal that project distinguishes mechanical vs semantic history.

## FILE: `sources/security/gnupg/.gitignore`
- **Purpose:** Excludes generated build/test/release artifacts from version control.
- **Important symbols/config:** Extensive ignore list for Autotools outputs (`configure`, `Makefile.in`, `config.*`), binaries across modules (`g10/gpg2`, `agent/gpg-agent`, etc.), test fixtures/stamps, and release metadata (`/VERSION`, `swdb.lst*`).
- **Dependencies:** Mirrors Autotools + multi-component GnuPG build layout.
- **Integration role:** Keeps source tree clean across in-tree and out-of-tree builds and test runs.
- **Risks:** Missing patterns can leak artifacts into commits; overly broad patterns can hide intended files.
- **Study notes:** The ignore surface maps major subsystems and produced executables.

## FILE: `sources/security/gnupg/ABOUT-NLS`
- **Purpose:** Generic GNU gettext/NLS guidance for maintainers, installers, users, and translators.
- **Important symbols/config:** `--with-included-gettext`, `--disable-nls`, `LINGUAS`, `LANG`, `LANGUAGE`; translation team workflow via translationproject.org.
- **Dependencies:** GNU gettext/libintl ecosystem and locale environment variables.
- **Integration role:** Documents internationalization policy and operational setup for message catalogs.
- **Risks:** Matrix and some guidance are historically dated (explicitly references 2007 snapshot).
- **Study notes:** Useful for packaging/localization behavior, not for cryptographic/runtime logic.

## FILE: `sources/security/gnupg/AUTHORS`
- **Purpose:** Canonical ownership, contributor attribution, assignment/DCO status, and licensing overview.
- **Important symbols/config:** Project metadata (homepage, bug/security contact), FSF assignment lists, DCO message IDs, third-party code attribution, multi-license notice.
- **Dependencies:** Legal/process dependencies (FSF assignment legacy, DCO records).
- **Integration role:** Compliance anchor for provenance and contributor legal status.
- **Risks:** Must stay current for legal clarity; stale ownership records can complicate redistribution/compliance audits.
- **Study notes:** Confirms mixed-license repository with specific file-level exceptions.

## FILE: `sources/security/gnupg/COPYING`
- **Purpose:** Full GNU GPL v3 license text (primary project license baseline).
- **Important symbols/config:** GPLv3 terms on source conveyance, installation info, anti-tivoization, patent clauses, disclaimer.
- **Dependencies:** Governs files marked GPLv3+.
- **Integration role:** Legal contract for distribution/modification of core code.
- **Risks:** Misapplying this globally without checking per-file exceptions can cause licensing mistakes.
- **Study notes:** Pair with `AUTHORS` and other `COPYING.*` files for actual per-file obligations.

## FILE: `sources/security/gnupg/COPYING.CC0`
- **Purpose:** CC0 1.0 public-domain dedication text for a small subset of files.
- **Important symbols/config:** Waiver + fallback license model; explicit patent/trademark non-waiver.
- **Dependencies:** Applies only where file headers indicate CC0 usage.
- **Integration role:** Enables unrestricted reuse for selected assets/data.
- **Risks:** Assuming CC0 applies repo-wide would be incorrect.
- **Study notes:** Cross-check file headers or project notes before reusing content under CC0 assumptions.

## FILE: `sources/security/gnupg/COPYING.GPL2`
- **Purpose:** GNU GPL v2 text for legacy/mixed-license components.
- **Important symbols/config:** GPLv2 terms around source distribution, derivative work conditions, no warranty.
- **Dependencies:** Relevant for files explicitly marked GPLv2 (or GPLv2+).
- **Integration role:** Preserves compatibility with older imported code.
- **Risks:** GPLv2/GPLv3 compatibility nuances matter in redistribution/linking decisions.
- **Study notes:** Do not collapse to single-license mental model; this repo is intentionally multi-license.

## FILE: `sources/security/gnupg/COPYING.LGPL21`
- **Purpose:** LGPL v2.1 text for a few library-style components.
- **Important symbols/config:** Relinking requirements, combined works, object code/source obligations.
- **Dependencies:** Applies to files/components explicitly tagged LGPL-2.1.
- **Integration role:** Allows broader linking scenarios for designated library code.
- **Risks:** Static linking and object-file offer obligations are easy to mishandle.
- **Study notes:** Relevant mainly when redistributing binaries that include LGPL-covered parts.

## FILE: `sources/security/gnupg/COPYING.LGPL3`
- **Purpose:** LGPL v3 text (GPLv3 plus additional permissions) for select files.
- **Important symbols/config:** Definitions for Application/Combined Work, minimal corresponding source, installation info interaction with GPLv3 §6.
- **Dependencies:** File-level license tagging.
- **Integration role:** Modern lesser-copyleft option within mixed-license codebase.
- **Risks:** Combined-work compliance details can be overlooked in packaged distributions.
- **Study notes:** Evaluate alongside build/link model to determine obligations.

## FILE: `sources/security/gnupg/COPYING.other`
- **Purpose:** Inventory of permissively licensed third-party code used in-tree.
- **Important symbols/config:** Maps subsystems to external license terms: `dirmngr/dns.c`, TinySCHEME test driver, regex/UTF-8 code, Unicode data.
- **Dependencies:** External upstream licenses (MIT/BSD-like/custom permissive terms, Unicode ToU).
- **Integration role:** Compliance manifest for non-copyleft embedded code.
- **Risks:** Failing to preserve attribution/license notices in downstream redistribution.
- **Study notes:** High-value file for SBOM/legal review because it ties license text to concrete paths.

## FILE: `sources/security/gnupg/ChangeLog`
- **Purpose:** Policy notice: manual ChangeLog edits are obsolete; changelog is generated from Git commits.
- **Important symbols/config:** Cutover date `2011-12-01`; references `doc/HACKING` commit message requirements.
- **Dependencies:** Git history + release-time generation tooling.
- **Integration role:** Enforces modern history workflow and prevents manual drift.
- **Risks:** Bad commit message formatting degrades generated release changelog quality.
- **Study notes:** Treat file as process contract, not historical record.

## FILE: `sources/security/gnupg/ChangeLog-2011`
- **Purpose:** Archived pre/post-transition historical log (through 2011 and earlier lineage).
- **Important symbols/config:** Dense chronology of build-system and dependency-version changes (e.g., libgcrypt/libassuan/libksba requirements, module additions like `dirmngr`, options toggles).
- **Dependencies:** Historic context for Autotools and module evolution.
- **Integration role:** Provenance trail for long-term maintenance and forensic build behavior.
- **Risks:** Not authoritative for modern changes after Git-only transition.
- **Study notes:** Useful for understanding why old compatibility knobs exist in current build scripts.

## FILE: `sources/security/gnupg/INSTALL`
- **Purpose:** Standard GNU installation manual for Autoconf/Automake packages.
- **Important symbols/config:** Canonical flow `./configure; make; make install`; out-of-tree builds; `--prefix`, `--host/--build/--target`, cache/site config handling.
- **Dependencies:** Autoconf-generated `configure`, GNU make conventions.
- **Integration role:** Baseline build/install behavior for packagers and developers.
- **Risks:** Generic guidance may omit GnuPG-specific flags/features (those are elsewhere, e.g., README/configure help).
- **Study notes:** Good reference for cross-compilation and reproducible build directory practices.

## FILE: `sources/security/gnupg/Makefile.am`
- **Purpose:** Top-level Automake orchestration for building, testing, packaging, and releasing GnuPG.
- **Important symbols/config:**
- `WITH_MSI=1` enables Windows MSI/wixlib release path.
- `AM_DISTCHECK_CONFIGURE_FLAGS` enables broad feature/test coverage in `distcheck`.
- Conditional subdir inclusion via `BUILD_GPG`, `BUILD_GPGSM`, `BUILD_AGENT`, `BUILD_SCDAEMON`, `BUILD_G13`, `BUILD_DIRMNGR`, `BUILD_DOC`, `DISABLE_TESTS`, `BUILD_TPM2D`.
- `all-local` creates local test harness tree (`bin`, `etc/gnupg`, `libexec`) with symlinked binaries.
- `dist-hook`/`gen-ChangeLog` generate release changelog from git since `2011-12-01`.
- `release` and `sign-release` automate distcheck, Windows artifacts, signatures, and archive upload using `~/.gnupg-autogen.rc` (`RELEASE_ARCHIVE`, `RELEASE_SIGNKEY`).
- **Dependencies:** Autotools (`automake`, `autoconf`), shell tools (`sha1sum`, `sha256sum`, `scp`), GPG signing key, custom build-aux scripts (`potomo`, `speedo.mk`, git-log helpers), platform conditionals.
- **Integration role:** Central control plane tying modules, tests, localization install behavior (notably W32 `install-data-hook`), and release engineering.
- **Risks:** Release path depends on local operator environment and secrets; shell-heavy targets can fail non-deterministically across environments; wrong conditionals can silently drop components/tests.
- **Study notes:** This is the highest-leverage file for understanding build graph, feature gates, and release pipeline semantics.

