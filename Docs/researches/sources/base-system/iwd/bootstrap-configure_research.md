# Research: sources/base-system/iwd/bootstrap-configure

Source group: `group-003376-8b9c832e1549`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/iwd/.codespellrc`
- **Purpose:** Configures `codespell` lint behavior for this subtree.
- **Important symbols/configuration:** `[codespell]`, `ignore-words-list`, `skip`.
- **Dependencies:** Requires `codespell` in contributor tooling; skip list mirrors generated/vendor paths.
- **Integration role:** Keeps CI/local spelling checks usable by suppressing domain-specific tokens (`FILS`, `SME`, etc.) and build artifacts.
- **Risks:** Ignore list can hide real typos if overgrown; skip patterns like `configure*` and `ell` reduce coverage.
- **Study notes:** Review periodically against new protocol terms and renamed directories.

## FILE: `sources/base-system/iwd/.git`
- **Purpose:** Git submodule/worktree pointer file.
- **Important symbols/configuration:** `gitdir: ../../../.git/modules/sources/base-system/iwd`.
- **Dependencies:** Parent repository `.git/modules/...` layout.
- **Integration role:** Confirms `iwd` is managed as nested git metadata within a larger repo.
- **Risks:** Broken relative pointer makes the submodule appear detached/corrupt.
- **Study notes:** Useful when debugging submodule status, hooks, or branch state anomalies.

## FILE: `sources/base-system/iwd/.gitignore`
- **Purpose:** Excludes build outputs, generated files, test artifacts, and coverage products.
- **Important symbols/configuration:** Autotools artifacts (`configure`, `Makefile`, `aclocal.m4`), binaries (`src/iwd`, `client/iwctl`), unit outputs, cert/test files, coverage (`iwd-coverage.info`, `gcov`).
- **Dependencies:** Matches outputs produced by `Makefile.am` rules and maintainer tooling.
- **Integration role:** Prevents noisy diffs from normal build/test workflows across daemon/client/monitor/wired/tools/unit targets.
- **Risks:** Missing patterns cause accidental commits of generated/security-sensitive test material; overbroad patterns can hide real sources.
- **Study notes:** Keep synchronized with new binaries/rules added in `Makefile.am`.

## FILE: `sources/base-system/iwd/AUTHORS`
- **Purpose:** Contributor attribution list.
- **Important symbols/configuration:** Name/email roster; no structure beyond line entries.
- **Dependencies:** Social/governance metadata, not build-time.
- **Integration role:** Provenance and recognition for maintainers/distributors.
- **Risks:** Stale emails, duplicates (e.g., repeated contributor), and omission can cause attribution drift.
- **Study notes:** Low technical impact; relevant for release/legal documentation quality.

## FILE: `sources/base-system/iwd/COPYING`
- **Purpose:** Project license text (LGPL v2.1).
- **Important symbols/configuration:** Redistribution/modification terms, dynamic/static linking obligations, warranty disclaimer.
- **Dependencies:** Governs packaging/distribution and downstream compliance.
- **Integration role:** Defines legal boundary for shipping iwd and derivatives.
- **Risks:** Compliance mistakes around relinkable objects/source availability in combined works.
- **Study notes:** Cross-check with source headers and distro packaging policy.

## FILE: `sources/base-system/iwd/ChangeLog`
- **Purpose:** Human-readable release history from `0.1` to `3.12`.
- **Important symbols/configuration:** Versioned entries emphasize roaming, PMKSA, SAE/OWE/FT, DPP, AP/P2P, build/toolchain fixes.
- **Dependencies:** Reflects behavior changes across source tree; not consumed by build system.
- **Integration role:** Fast map of feature maturity/regression hotspots and historical priorities.
- **Risks:** Summaries are terse; cannot replace commit-level validation for exact behavior.
- **Study notes:** Use to identify likely fragile areas (roaming, security handshakes, FullMAC/offload paths).

## FILE: `sources/base-system/iwd/HACKING`
- **Purpose:** Patch submission and contribution policy.
- **Important symbols/configuration:** Email-based workflow, **no** `Signed-off-by`, coding style location, split patches by top-level dirs, `50/72` commit formatting.
- **Dependencies:** Maintainer review process and kernel-style conventions.
- **Integration role:** Enforces repository hygiene and reviewability.
- **Risks:** Non-compliant patches likely rejected; unusual “no Signed-off-by” can surprise kernel contributors.
- **Study notes:** Treat as authoritative contributor contract before preparing patches.

## FILE: `sources/base-system/iwd/INSTALL`
- **Purpose:** Generic GNU Autotools installation instructions.
- **Important symbols/configuration:** `./configure`, `make`, `make check`, `make install`, prefix/host/build overrides.
- **Dependencies:** Autoconf/Automake-generated build flow.
- **Integration role:** Baseline install guidance; largely template-level.
- **Risks:** Generic text may omit iwd-specific options documented in `README`/`configure.ac`.
- **Study notes:** Use for standard build mechanics; use `README` for project-specific toggles.

## FILE: `sources/base-system/iwd/Makefile.am`
- **Purpose:** Central Automake build graph for all iwd components.
- **Important symbols/configuration:**  
  - Feature conditionals: `DAEMON`, `CLIENT`, `MONITOR`, `WIRED`, `HWSIM`, `DBUS_POLICY`, `SYSTEMD_SERVICE`, `MANUAL_PAGES`, `EXTERNAL_ELL`, `MAINTAINER_MODE`, `GCOV`.  
  - Core targets: `src/iwd`, `client/iwctl`, `monitor/iwmon`, `wired/ead`, tools, and many unit tests.  
  - Internal ELL embedding via symlinked `ell/*` and `ell/libell-internal.la` when not external.  
  - Generated assets: service files, man pages (`rst2man`), `src/builtin.h`, unit cert material.
- **Dependencies:** Autotools/libtool, OpenSSL (cert generation), docutils `rst2man` (optional), lcov/genhtml (gcov path), ELL (internal or pkg-config external), readline/libedit.
- **Integration role:** Encodes packaging/install behavior, test harness (TAP driver), and optional subsystem matrix.
- **Risks:** High complexity and conditional interactions can cause configuration-specific breakage; symlink-based internal ELL expects sibling layout; generated cert/profile rules may fail if OpenSSL variants differ.
- **Study notes:** For build/debug issues, trace conditionals first, then target-specific `*_SOURCES`/`*_LDADD` and `DISTCHECK_CONFIGURE_FLAGS`.

## FILE: `sources/base-system/iwd/README`
- **Purpose:** Project overview plus practical build/config/use documentation.
- **Important symbols/configuration:** Required dependencies, feature flags (`--disable-*`, `--enable-*`), internal vs external ELL model, `iwmon` and `hwsim` usage guidance.
- **Dependencies:** Aligns with `configure.ac` options and Makefile targets.
- **Integration role:** Primary operator/developer onboarding doc for non-maintainer users.
- **Risks:** Can drift from actual options/defaults as code evolves.
- **Study notes:** Cross-validate with `configure --help` and recent `ChangeLog` before relying on defaults.

## FILE: `sources/base-system/iwd/TODO`
- **Purpose:** Roadmap/backlog with explicit priority and exponential complexity scale (`C1/C2/C4/C8`).
- **Important symbols/configuration:** Workstreams: `mac80211_hwsim`, monitor, simulator, daemon protocol features, network config (DNAv4), OCE/FILS/DPP/TDLS etc.
- **Dependencies:** Many items require Linux kernel, nl80211/mac80211_hwsim, and protocol support expansions.
- **Integration role:** Captures strategic gaps and future integration points across kernel/userspace boundaries.
- **Risks:** Contains historical/planned items that may already be implemented or superseded; not source of truth for current status.
- **Study notes:** Use with `ChangeLog` + code grep to determine still-open tasks.

## FILE: `sources/base-system/iwd/acinclude.m4`
- **Purpose:** Custom autoconf macros for compiler capability checks and flag policy.
- **Important symbols/configuration:** `AC_PROG_CC_PIE`, `AC_PROG_CC_ASAN`, `AC_PROG_CC_LSAN`, `AC_PROG_CC_UBSAN`, `AC_PROG_CC_GCOV`, `COMPILER_FLAGS`.
- **Dependencies:** Shell toolchain behavior, compiler output parsing, maintainer-mode warning policies.
- **Integration role:** Feeds cached feature tests used by `configure.ac` to enable hardening/sanitizers/coverage.
- **Risks:** Probe style relies on empty stderr checks and may be brittle with compiler warning formats; string compare to `clang` is simplistic.
- **Study notes:** If configure detection is wrong, start here before changing `configure.ac` logic.

## FILE: `sources/base-system/iwd/bootstrap`
- **Purpose:** Regenerates autotools machinery.
- **Important symbols/configuration:** Ensures `build-aux` exists; runs `autoreconf --force --install --symlink`.
- **Dependencies:** Autoreconf toolchain (autoconf/automake/libtool).
- **Integration role:** Maintainer entrypoint for preparing a fresh build system.
- **Risks:** Tool version mismatches can rewrite generated files unexpectedly.
- **Study notes:** Run before configure when cloning from VCS or after m4/autotools edits.

## FILE: `sources/base-system/iwd/bootstrap-configure`
- **Purpose:** Convenience script for maintainer-oriented clean bootstrap+configure.
- **Important symbols/configuration:** `make maintainer-clean` if `config.status` exists; enables maintainer/debug/wired/hwsim/tools/ofono; disables dbus-policy/systemd-service.
- **Dependencies:** `bootstrap`, make, configure script and option support.
- **Integration role:** Provides reproducible local dev configuration profile.
- **Risks:** Aggressive clean can remove generated artifacts unexpectedly; default disables install-time integration files (dbus/systemd).
- **Study notes:** Good baseline for developer test builds, not necessarily packaging builds.

## FILE: `sources/base-system/iwd/configure.ac`
- **Purpose:** Authoritative Autoconf configuration logic for project features, dependencies, paths, and output files.
- **Important symbols/configuration:**  
  - Project identity: `AC_INIT([iwd],[3.12])`.  
  - Compiler/hardening/sanitizer toggles: `--enable-debug/gcov/pie/asan/lsan/ubsan`, optimization defaults (`-O2`, `FORTIFY_SOURCE=2`).  
  - Install/layout toggles: daemon/client/monitor/dbus-policy/systemd/manual-pages/wired/hwsim/tools/ofono/libedit/external-ell.  
  - Path discovery via `pkg-config` for D-Bus and systemd directories.  
  - Storage dir derivation (`daemon_storagedir`, `wired_storagedir`) and `AC_DEFINE` macros.
- **Dependencies:** pkg-config modules (`dbus-1`, `systemd`, `ell`, readline/libedit), libtool, compiler feature checks from `acinclude.m4`.
- **Integration role:** Drives `Makefile` conditionals and resulting binary/packaging footprint.
- **Risks:** Option interaction complexity; some checks are hard errors (missing dirs/tools) when features enabled; maintainer mode alters PIE/backtrace behavior which can mask production parity.
- **Study notes:** For any build variant issue, inspect generated `config.log` and conditional values from this file first.

