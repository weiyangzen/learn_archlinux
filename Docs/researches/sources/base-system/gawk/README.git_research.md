# Research: sources/base-system/gawk/README.git

Source group: `group-002105-a5f4fca16c11`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/gawk/NEWS`
- **Purpose:** Primary release-change log for modern gawk line (4.2.1/5.0+ through 5.4.1), documenting behavior changes, compatibility shifts, perf changes, platform support, and extension/API evolution.
- **Important symbols/config:** References runtime/options/features such as `--posix`, `--traditional`, `--csv`, `-M` (MPFR), PMA/persistent memory, `PROCINFO[...]`, matcher selection (MinRX vs old regex/dfa), extension API version bumps, `--enable-O3`.
- **Dependencies:** Tied to manual, `README_d/README.matchers`, ChangeLog, test suite, platform toolchains, extension ABI compatibility.
- **Integration role:** Acts as upgrade contract for distro maintainers and downstream scripts; highlights migrations that can break behavior (regex engine defaults, PMA file format changes, deprecated networking/UDP path, option semantics).
- **Risks:** Silent semantic drift across versions if ignored (`length(array)` status, `system()`/`--traditional`, string/regex behavior, PMA incompatibilities, extension path strictness).
- **Study notes:** Track “THIS CHANGES BEHAVIOR” style items and API major/minor increments; correlate with extension rebuild requirements and persistent storage migration steps.

## FILE: `sources/base-system/gawk/NEWS.0`
- **Purpose:** Historical release notes for older gawk generations (2.x/3.x era into 3.1.8), including foundational language/runtime and portability milestones.
- **Important symbols/config:** Early appearance/evolution of `PROCINFO`, `ARGIND`, `ERRNO`, `FIELDWIDTHS`, `IGNORECASE`, `asort/asorti`, `|&` two-way pipes, `/inet...`, `--lint*`, `--posix`, `--traditional/--compat`, `--non-decimal-data`.
- **Dependencies:** Closely tied to parser/runtime internals (`awk.y`, `eval.c`, `io.c`, `field.c`), regex/dfa imports, autoconf/automake migration history, test suite growth.
- **Integration role:** Explains why legacy compatibility knobs and parser/runtime edge handling exist in current codebase.
- **Risks:** Old behavior assumptions can be wrong in modern versions; many notes describe bug fixes around typing, field rebuilding, and regex ambiguity that can regress if touched.
- **Study notes:** Useful for archaeology of long-lived semantics (array/scalar typing, RS/FS corner cases, lint policy) and origin of platform ports/deprecations.

## FILE: `sources/base-system/gawk/NEWS.1`
- **Purpose:** Mid-era release notes (3.1.8→4.2.1), covering major runtime consolidation and API redesign period.
- **Important symbols/config:** Merge of `gawk/pgawk/dgawk`; options `-D/-o/-p`; MPFR (`-M`, `PREC`), dynamic extensions API v2, strongly typed regex `@/.../`, `typeof()`, `BEGINFILE/ENDFILE`, `FPAT`, `patsplit`, `PROCINFO["sorted_in"]`.
- **Dependencies:** Extension toolchain/ABI, debugger/profiler codepaths, POSIX conformance updates, platform ports (MinGW/VMS/DJGPP), build systems (autotools + optional CMake at that point).
- **Integration role:** Defines modern gawk user-facing architecture and extension boundary used by downstream scripts/modules.
- **Risks:** Multiple explicit behavior changes in regex, string collation under `--posix`, array features, and extension compatibility; can break scripts/extensions across upgrades.
- **Study notes:** Treat this file as transition map to “current gawk model” (single binary, API-driven extensions, MPFR mode, richer introspection arrays).

## FILE: `sources/base-system/gawk/POSIX.STD`
- **Purpose:** Maintainer notes on POSIX awk ambiguities, divergences, and under-specified areas.
- **Important symbols/config:** `--posix` gating for strict behaviors (collation, function-parameter naming constraints), `RS=""`/`FS` semantics, hex float/NaN allowance, undefined assignment-style CLI args.
- **Dependencies:** Depends on POSIX text interpretation and gawk manual node “POSIX Floating Point Problems”.
- **Integration role:** Canonical rationale document for intentional non-default deviations and mode-dependent behavior.
- **Risks:** Portability bugs if developers assume POSIX specifies outcomes it actually leaves undefined.
- **Study notes:** Keep handy when evaluating bug reports labeled “POSIX mismatch”; many are known standards ambiguities.

## FILE: `sources/base-system/gawk/README`
- **Purpose:** Top-level project orientation: version/compliance statement, build/test/doc generation instructions, and bug-report channels.
- **Important symbols/config:** States GNU Awk 5.4.0 in this snapshot; references POSIX 2024 near-compliance; texinfo minimums; recommends Bison; points to platform-specific dirs (`pc`, VMS).
- **Dependencies:** INSTALL, NEWS, ChangeLog, TODO (master only), `README_d/*`, test suite, Texinfo toolchain.
- **Integration role:** Entry point for builders/packagers and contributor workflow.
- **Risks:** Version line may lag relative to adjacent files (e.g., NEWS includes 5.4.1 notes); tooling minimums are strict.
- **Study notes:** Follow `make check` expectations carefully; locale/multibyte differences are acknowledged and not always failures.

## FILE: `sources/base-system/gawk/README.git`
- **Purpose:** Git-era contributor workflow notes and FAQ (clone/build/push/branching, Windows tooling, bzr interop).
- **Important symbols/config:** Recommends `./bootstrap.sh && ./configure && make && make check`; includes branch, merge/rebase guidance; references Savannah repo URLs.
- **Dependencies:** Assumes Savannah hosting, GNU build bootstrap scripts, optional Windows tools (TortoiseGit/Putty).
- **Integration role:** Operational onboarding for source-tree (not tarball) contributors.
- **Risks:** Some links/workflows are historically dated; mixed-quality external links; advice spans multiple eras/tooling.
- **Study notes:** Use as historical process context; validate current hosting URLs and security practices before following legacy key-management instructions.

## FILE: `sources/base-system/gawk/TODO`
- **Purpose:** Maintainer roadmap/idea backlog (dated 2026-04-15), including 6.0 plans, cleanups, feature ideas, and explicit “will never do” list.
- **Important symbols/config:** Planned removals: legacy regex/dfa stack, `intdiv0` option/docs; API cleanup likely major bump; notes around `--posix`, lint behavior, extension API improvements.
- **Dependencies:** `configure.ac`, docs (`gawk.texi`), extension API, test suite conventions, build/release branch strategy.
- **Integration role:** Forward-looking change pressure for maintainers and downstream consumers.
- **Risks:** Indicates impending breaking changes for 6.0; deprecated/legacy paths may vanish quickly.
- **Study notes:** Treat “Roadmap for 6.0” as high-priority migration signal; “never do” section is useful for avoiding dead-end proposal work.

## FILE: `sources/base-system/gawk/aclocal.m4`
- **Purpose:** Autogenerated Autoconf/Automake macro bundle plus included project m4 modules; central to bootstrap/configure generation.
- **Important symbols/config:** Version coupling checks (`autoconf 2.71`, `automake 1.16.5`), macros like `AM_INIT_AUTOMAKE`, dependency tracking, `AM_PROG_AR`, silent rules, tar format detection.
- **Dependencies:** Generated from automake/aclocal and project `m4/*.m4` includes (`mpfr.m4`, `pma.m4`, `readline.m4`, `socket.m4`, gettext stack, etc.).
- **Integration role:** Build-system glue used during `autoreconf/bootstrap` and configure-time platform probing.
- **Risks:** Manual edits are brittle (regeneration overwrites); version skew can break bootstrap/configure behavior.
- **Study notes:** Prefer editing source `.m4` files and `configure.ac`, then regenerate; treat this file as derived artifact.

## FILE: `sources/base-system/gawk/array.c`
- **Purpose:** Core array runtime implementation for gawk: array typing/dispatch, element access/deletion, array dumping, sorting (`asort/asorti`), and helper comparisons.
- **Important symbols/config:**  
  - Type-dispatch via `array_funcs_t` and `register_array_func`, default/null handlers (`null_array_func`, `null_lookup`).  
  - Constructors/state: `make_array`, `null_array`, `force_array`, `new_array_element`.  
  - Subscript concatenation with `SUBSEP` (`set_SUBSEP`, `concat_exp`).  
  - Deletion logic: `do_delete`, `do_delete_loop`, call-stack safety fixups (`adjust_fcall_stack`, `adjust_param_node`).  
  - Sorting pipeline: `assoc_list`, comparator suite (`@ind_*`, `@val_*`, user function via `sort_user_func`), `do_asort`, `do_asorti`.  
  - Debug/inspection: `assoc_dump`, `assoc_info`, `do_adump`, `array_vname`.
- **Dependencies:** Heavy coupling to `awk.h` node model, evaluator stack macros (`PUSH/POP/TOP/PEEK`), memory/refcount helpers (`DEREF`, `unref`, `dupnnode` patterns), MPFR paths, interpreter callback (`interpret`), symbol/function tables (`SYMTAB`, `FUNCTAB`), lint/fatal messaging.
- **Integration role:** Central semantic engine for awk associative arrays and subarrays; enforces scalar-vs-array correctness and powers user-visible sort/dump behavior.
- **Risks:**  
  - Complex ownership/refcount paths in delete/sort/subarray handling; easy source of leaks/UAF/regressions.  
  - Static scratch buffers in naming helpers (`make_aname`, `array_vname`) are non-reentrant.  
  - User-defined sort callback executes interpreter code during `qsort`, with rule-state manipulation (`currule`), making control-flow bugs high impact.
- **Study notes:** Focus review on `adjust_fcall_stack` correctness, tie-break stability in comparators, and behavior under `IGNORECASE`, MPFR, and mixed-type array values.

