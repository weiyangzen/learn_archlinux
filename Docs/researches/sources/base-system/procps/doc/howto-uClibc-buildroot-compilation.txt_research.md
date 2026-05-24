# Research: sources/base-system/procps/doc/howto-uClibc-buildroot-compilation.txt

Source group: `group-004366-2700a099f847`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/procps/doc/CodingStyle.md`

- **Purpose**: Contributor style guide for procps-ng, based on Linux kernel coding style plus a few project-specific conventions.
- **Important symbols/configuration**:
  - External baseline: Linux `Documentation/CodingStyle`.
  - Project conventions: prefer small logical patches, use `FIXME:` markers, prefer `<`/`<=` over `>`/`>=`, minimize churn in translatable strings.
- **Dependencies**:
  - Depends on contributor workflow and review norms.
  - Tied to translation workflow (string stability matters for gettext PO maintenance).
- **Integration role**:
  - Governance document for code, docs, scripts, and autotools changes.
  - Affects patch decomposition and reviewability across the whole project.
- **Risks**:
  - Link rot (old kernel.org URL format).
  - Style rules may conflict with contributor habits; inconsistent enforcement can reduce usefulness.
- **Study notes**:
  - Cross-check whether CI or hooks enforce any of these rules automatically.
  - Compare against current maintainer expectations in MR templates/review comments.

---

## `sources/base-system/procps/doc/FAQ`

- **Purpose**: User-facing operational FAQ explaining common behavior in `ps`, `top`, thread display, CPU reporting, platform support, and project history.
- **Important symbols/configuration**:
  - Command examples: `ps -aux` vs `ps aux`, `ps -o pid,user:19,comm`.
  - Kernel capability assumptions (2.4/2.6 era thread and CPU accounting behavior).
  - Historical support statements and mailing list bug-report addresses.
- **Dependencies**:
  - Depends on POSIX/UNIX semantics and Linux kernel `/proc` behavior.
  - Interacts with libc thread implementation details (`CLONE_THREAD` / NPTL).
- **Integration role**:
  - Reduces issue noise by documenting expected behavior and legacy constraints.
  - Serves as compatibility/history context for maintainers and packagers.
- **Risks**:
  - Significant temporal staleness (kernel/version guidance and hosting references are old).
  - Some advice may no longer reflect current kernels/toolchain behavior.
- **Study notes**:
  - Flag for modernization pass: update supported-kernel language, infrastructure links, and reporting channels.
  - Validate whether still shipped verbatim in current releases.

---

## `sources/base-system/procps/doc/TODO`

- **Purpose**: Backlog of feature requests, refactors, kernel interface wishes, and command-specific defects/enhancements.
- **Important symbols/configuration**:
  - Areas: general, kernel, `watch`, `w`, `vmstat`, `libproc`, `top`, `ps`.
  - Repeated themes: `/proc` schema limitations, formatting/alignment behavior, tty disambiguation, i18n (`LC_TIME`), query optimization.
- **Dependencies**:
  - Heavy dependency on kernel `/proc` data availability and format stability.
  - Cross-component dependency between utilities and `libproc` abstraction quality.
- **Integration role**:
  - Captures long-term technical debt and roadmap ideas.
  - Useful for triaging whether bugs are known limitations vs regressions.
- **Risks**:
  - Mixes obsolete items, speculative kernel asks, and possibly already-fixed issues (`(fixed?)` markers).
  - No prioritization/ownership; can mislead planning if treated as active roadmap.
- **Study notes**:
  - Needs issue-tracker reconciliation (map each item to open/closed issue).
  - High-value cluster: move parser logic into `libproc`, remove duplicate field storage, avoid double `/proc` reads.

---

## `sources/base-system/procps/doc/bugs.md`

- **Purpose**: Bug reporting and patch submission guide, including debugging artifacts expected by maintainers.
- **Important symbols/configuration**:
  - Destinations: GitLab issues, `procps@freelists.org`, GitLab merge requests.
  - Debug workflow: build with `CFLAGS=-ggdb -O`, collect `gdb bt`, `strace`, `ltrace`, `ps --info`.
  - Kernel-conditional code guidance: `linux_version_code`, `LINUX_VERSION(...)`, `set_linux_version`.
  - Architectural directive: encapsulate `/proc` format parsing inside `libproc`.
- **Dependencies**:
  - Requires common debugging toolchain (`gdb`, `strace`, `ltrace`, `git format-patch`).
  - Depends on internal version helpers in `libproc/version.c` and `libproc/misc.h`.
- **Integration role**:
  - Defines contributor interface for defect intake and kernel-version-sensitive patches.
  - Reinforces project architecture boundaries (utility frontends vs `libproc` backend parsing).
- **Risks**:
  - Some infrastructure references/history (e.g., `gitorious` pull request mention) are outdated.
  - Tooling expectations may be high for end users despite “any report is better than none.”
- **Study notes**:
  - Keep this aligned with current hosting and contribution flow.
  - Architectural guidance here is key for evaluating patch quality during review.

---

## `sources/base-system/procps/doc/howto-uClibc-buildroot-compilation.txt`

- **Purpose**: Historical patch-style how-to showing how to add `procps-ng` as a Buildroot package.
- **Important symbols/configuration**:
  - Buildroot config symbol: `BR2_PACKAGE_PROCPS_NG`.
  - Package metadata: `PROCPS_NG_VERSION`, `PROCPS_NG_SITE`, `PROCPS_NG_DEPENDENCIES=ncurses`.
  - Hook/function snippets: `PROCPS_NG_AUTOGEN`, `PROCPS_NG_POST_PATCH_HOOKS`, uninstall target commands.
  - Uses `$(eval $(call AUTOTARGETS))` patterns.
- **Dependencies**:
  - Buildroot packaging system, autotools, ncurses, upstream procps-ng git.
- **Integration role**:
  - Reference material for embedded/toolchain integrators rather than core runtime behavior.
  - Demonstrates early packaging assumptions and build steps.
- **Risks**:
  - Very likely obsolete: old commit hash, old hosting (`gitorious`), possible typo (`UTIL_LINUX_AUTORECONF` in procps context), and dated Buildroot macros.
- **Study notes**:
  - Treat as archival context only; verify against current Buildroot package definitions before reuse.
  - Useful for understanding historical integration path with uClibc environments.

---

## `sources/base-system/procps/doc/libproc.supp`

- **Purpose**: Valgrind suppression rules for known leak-like reports caused by libproc thread-safe heap/TLS lifetime behavior.
- **Important symbols/configuration**:
  - Usage: `--suppressions=<path>/libproc.supp`.
  - Suppression groups: `HEAP_BASED_TLS_startup`, `_input`, `_users`, `_groups`, `_terminals`, `_lxc`, fallback `_library`.
  - Function anchors: `openproc`, `file2str`, `pwcache_get_user`, `pwcache_get_group`, `dev_to_tty`, `lxc_containers`.
- **Dependencies**:
  - Valgrind Memcheck symbolization quality.
  - libproc internals and thread-cancellation behavior.
- **Integration role**:
  - Keeps CI/manual memory analysis actionable by filtering expected non-freed-at-exit allocations.
  - Documents intended lifetime model for libproc data in multithreaded processes.
- **Risks**:
  - Broad fallback suppression (`obj:/usr/*lib*/libproc*`) can mask real leaks in stripped builds.
  - Function-name-based suppressions may drift with refactors.
- **Study notes**:
  - Periodically revalidate suppressions against current leak profiles.
  - Consider narrower patterns or supplementary ASan/LSan runs to catch genuine regressions.

---

## `sources/base-system/procps/doc/translations.md`

- **Purpose**: Minimal process guide for generating and refreshing translations, especially man-page translations.
- **Important symbols/configuration**:
  - Commands:
    - `make -C po-man translate-templates`
    - `make get-trans`
    - `make -C po-man translate-mans`
  - Output location: `po-man/(LANG)/man(SECTION)/`.
- **Dependencies**:
  - `make` targets in project build system.
  - `rsync`/network access for pulling `.po` files.
  - `po-man` tooling and translation templates.
- **Integration role**:
  - Connects release prep with i18n artifact generation and synchronization.
  - Complements coding-style rule about minimizing translatable-string churn.
- **Risks**:
  - Sparse instructions; assumes maintainer familiarity and external TP coordinator process.
  - Typo/clarity issues (e.g., “tp-coorindator”) may cause confusion.
- **Study notes**:
  - Map these targets to actual Makefile rules to confirm current behavior.
  - Good candidate for expansion with prerequisites, failure modes, and verification checks.

