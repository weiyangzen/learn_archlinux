# Research: sources/base-system/glibc/scripts/test_printers_exceptions.py

Source group: `group-002575-f46eac8fe36e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/scripts/dso-ordering-test.py`
- **Purpose:** DSL-driven generator for ELF DSO ordering tests; emits C sources, `.exp` outputs, shell drivers, and Makefile fragments for `elf/Makefile`.
- **Important symbols/config:** `TestDescr`, `parse_description_string`, `process_testcase`, wildcard `*`, permutation `!`, `soname(...)`, tunable-aware `output(...)`/`xfail_output(...)`.
- **Dependencies/integration:** Python stdlib (`argparse`, `itertools`, etc.); optionally invokes `gcc` via `--build`; tightly integrated with glibc test harness (`support/test-run-command`, `ld.so`, `tests-special`/`xtests-special`).
- **Risks/study notes:** Very stateful parser/generator; edge cases around circular deps (fake DSOs), tunable suffix naming, and multi-test permutation expansion can silently produce surprising test matrices.

## `sources/base-system/glibc/scripts/evaluate-test.sh`
- **Purpose:** Normalizes test exit codes to PASS/FAIL/XFAIL/UNSUPPORTED output lines.
- **Important symbols/config:** args `test_name rc xfail stop_on_failure`; rc `77` treated as `UNSUPPORTED`.
- **Dependencies/integration:** Consumed by glibc make test rules for summary formatting.
- **Risks/study notes:** Assumes boolean shell words for `xfail`/`stop_on_failure`; malformed caller values can alter control flow.

## `sources/base-system/glibc/scripts/firstversions.awk`
- **Purpose:** Rewrites version maps based on “earliest version” policy from `shlib-versions`.
- **Important symbols/config:** `vers_compare`, `firstversion[...]`, `usedversion[...]`, handling for `GLIBC_PRIVATE`.
- **Dependencies/integration:** AWK preprocessing stage before final version script generation.
- **Risks/study notes:** Complex state machine around synthetic version emission; correctness depends on sorted-ish/expected input shape.

## `sources/base-system/glibc/scripts/gen-as-const.py`
- **Purpose:** Generates C-header constants, Python constants, or compile-time tests from `.sym` spec files.
- **Important symbols/config:** flags `--cc`, `--test`, `--python`; `gen_test`; `START` sentinel.
- **Dependencies/integration:** Uses local `glibcextract.compute_c_consts`; part of architecture/header constant generation.
- **Risks/study notes:** Depends on compiler behavior and expression cast width assumptions (`uint32_t/uint64_t`).

## `sources/base-system/glibc/scripts/gen-libc-abis`
- **Purpose:** Emits `enum LIBC_ABI_*` and `LIBC_ABIS_STRING` based on ABI feature list and target triple matching.
- **Important symbols/config:** input lines `feature [triple-pattern]`; `case "$triple" in ...)`.
- **Dependencies/integration:** Shell generator used by build-time header creation.
- **Risks/study notes:** Pattern matching is shell-glob based; malformed inputs can silently skip features.

## `sources/base-system/glibc/scripts/gen-libc-modules.awk`
- **Purpose:** Generates `MODULE_*` numeric macros for libraries/modules.
- **Important symbols/config:** `buildlist` variable, sentinel `LIBS_BEGIN`, special rename `ld -> rtld`.
- **Dependencies/integration:** Consumes `soversions.i` plus buildlist from `Makeconfig`.
- **Risks/study notes:** Uses AWK associative-array iteration order for output loop; numeric assignments depend on insertion/indexing behavior defined in script, not lexical order.

## `sources/base-system/glibc/scripts/gen-posix-conf-vars.awk`
- **Purpose:** Generates `posix-conf-vars-def.h` macros describing whether POSIX config macros are undefined/set/unset, plus optional spec array.
- **Important symbols/config:** block grammar (`TYPE PREFIX [SC_PREFIX] { ... }`), `CONF_DEF_*` emissions, `NEED_SPEC_ARRAY`.
- **Dependencies/integration:** Part of POSIX `getconf`/`sysconf` metadata plumbing.
- **Risks/study notes:** Strict parser with hard failure on syntax drift; associative-array iteration means non-deterministic ordering unless stabilized downstream.

## `sources/base-system/glibc/scripts/gen-rrtypes.py`
- **Purpose:** Pulls DNS RR type registry from IANA CSV and prints enum/macro lists for resolver headers.
- **Important symbols/config:** `source` URL, `Type` tuple, `* -> ANY` mapping.
- **Dependencies/integration:** Network-dependent generator for `resolv/arpa/nameser*.h` refreshes.
- **Risks/study notes:** External data format/availability changes can break generation; no retry/caching.

## `sources/base-system/glibc/scripts/gen-sorted.awk`
- **Purpose:** Produces dependency-resolved `sorted-subdirs` order for build traversal.
- **Important symbols/config:** reads `Subdirs`/`Depend` files, `inhibit` directives, forces `elf` last.
- **Dependencies/integration:** Core build-order logic and auto-inclusion of nested `Depend` files.
- **Risks/study notes:** Relies on shell `system(test -d/-f)` calls during AWK run; cycles are handled by repeated moves but not explicitly diagnosed.

## `sources/base-system/glibc/scripts/gen-tunables.awk`
- **Purpose:** Generates `dl-tunable-list.h` from tunables DSL.
- **Important symbols/config:** namespace/tunable braces, attributes (`type/minval/maxval/env_alias/default`), computed maxima `TUNABLE_NAME_MAX`/`TUNABLE_ALIAS_MAX`.
- **Dependencies/integration:** Feeds runtime tunables infrastructure (`TUNABLES_INTERNAL`, `tunable_list`, env alias map).
- **Risks/study notes:** Implicit defaults are broad (`STRING`, min/max); malformed nesting causes hard errors; output order via `asorti(types, typesa)` gives deterministic lexical tuple order.

## `sources/base-system/glibc/scripts/glibc_shared_code.py`
- **Purpose:** Parses a project-to-filelist mapping file for shared code accounting.
- **Important symbols/config:** `get_glibc_shared_code(path)`; section headers end with `:`.
- **Dependencies/integration:** Utility helper; standalone self-test checks file existence.
- **Risks/study notes:** Assumes first non-comment entry is a project header; missing header before file line would raise via undefined `cur`.

## `sources/base-system/glibc/scripts/glibcelf.py`
- **Purpose:** Python ELF parsing and constant model layer for glibc tooling.
- **Important symbols/config:** typed constants (`Et`, `Pt`, `Dt`, etc.), `_parse_elf_h`, `_define_layouts`, `Image` API (`phdrs`, `shdrs`, `dynamic`, `syms`), `elf_hash`/`gnu_hash`.
- **Dependencies/integration:** Depends on local `glibcpp`; reads `../elf/elf.h` macros to auto-register constants; foundational for scripts/tests needing ELF introspection.
- **Risks/study notes:** Subtle bugs can have broad impact; notable hotspots include token/macro evaluation error handling and cache/index bounds logic.

## `sources/base-system/glibc/scripts/glibcextract.py`
- **Purpose:** Extracts/evaluates C constants and macros by compiling temporary snippets.
- **Important symbols/config:** `compute_c_consts`, `list_macros`, `compute_macro_consts`, `compare_macro_consts`, `compile_c_snippet`.
- **Dependencies/integration:** Requires working compiler toolchain; used by generators like `gen-as-const.py`.
- **Risks/study notes:** Uses `shell=True` for some commands and regex parsing of assembly output markers; compiler output format changes can break extraction.

## `sources/base-system/glibc/scripts/glibcpp.py`
- **Purpose:** Lightweight C preprocessor tokenizer/macro evaluator for controlled metadata extraction.
- **Important symbols/config:** `tokenize_c`, `macro_definitions`, `macro_eval`, `PP_TOKEN_RE_`, `MacroDefinition`.
- **Dependencies/integration:** Supports scripts such as `glibcelf.py` constant import.
- **Risks/study notes:** Intentionally incomplete C semantics; suitable for constrained headers only. There appears to be at least one internal consistency issue (`self.error` use in tokenizer path) worth focused review.

## `sources/base-system/glibc/scripts/glibcsymbols.py`
- **Purpose:** Shared ABI-list helpers: read, sort, atomically rewrite symbol/version lines.
- **Important symbols/config:** `VersionedSymbol`, `read_abilist`, `abilist_lines`, `replace_file`.
- **Dependencies/integration:** Used by symbol-move/update scripts.
- **Risks/study notes:** Assumes strict `version symbol flags` formatting; duplicate symbol-version entries are fatal.

## `sources/base-system/glibc/scripts/haveversions.awk`
- **Purpose:** Emits `have-<VERSION> = yes` variables from `Versions.all`.
- **Important symbols/config:** captures single-token non-`}` lines as version names.
- **Dependencies/integration:** Makefile condition checks for compatibility tests.
- **Risks/study notes:** Minimal parser; relies on expected `Versions.all` structure.

## `sources/base-system/glibc/scripts/install-sh`
- **Purpose:** Portable `install` implementation for files and directories.
- **Important symbols/config:** supports `-C`, `-d`, `-m`, `-o`, `-g`, `-s`, `-t`, `-T`; extensive mkdir and race-handling logic.
- **Dependencies/integration:** Bootstrapping/build/install fallback across non-GNU environments.
- **Risks/study notes:** Large legacy shell logic with portability branches; high maintenance surface for quoting/race edge cases.

## `sources/base-system/glibc/scripts/lib-names.awk`
- **Purpose:** Converts `soversions.i` lines into `#define *_SO "lib...so..."` macros.
- **Important symbols/config:** parses `lib=soname`, derives uppercase macro names, optional extra alias for non-`lib*` names.
- **Dependencies/integration:** Generates `gnu/lib-names.h` content.
- **Risks/study notes:** Output ordering is associative-array iteration order; reproducibility may depend on AWK implementation unless normalized elsewhere.

## `sources/base-system/glibc/scripts/lint-makefiles.sh`
- **Purpose:** CI/QA lint to ensure Makefiles follow canonical sorted-list format.
- **Important symbols/config:** requires `PYTHON` and `srcdir`; calls `scripts/sort-makefile-lines.py`; diffs expected vs actual.
- **Dependencies/integration:** Enforces repo formatting policy.
- **Risks/study notes:** Uses command substitution over `find`; unusual filenames with spaces/newlines can break loop semantics.

## `sources/base-system/glibc/scripts/list-fixed-bugs.py`
- **Purpose:** Queries Sourceware Bugzilla REST API for bugs fixed in a milestone, formats NEWS-ready text.
- **Important symbols/config:** `version` argument; URL filters `resolution=FIXED&target_milestone=...`.
- **Dependencies/integration:** Release tooling.
- **Risks/study notes:** Network/API schema dependency; no explicit error handling for HTTP/JSON failures.

## `sources/base-system/glibc/scripts/list-sources.sh`
- **Purpose:** Lists tracked source files via VCS (currently Git).
- **Important symbols/config:** optional top source dir arg; checks `.git/HEAD`.
- **Dependencies/integration:** Used by scripts needing authoritative file list.
- **Risks/study notes:** Fails cleanly without VCS metadata.

## `sources/base-system/glibc/scripts/localplt.awk`
- **Purpose:** Detects PLT relocations referring to symbols within same shared object from `readelf -WSdr` output.
- **Important symbols/config:** tracks `DT_JMPREL`, `DT_RELA`, `DT_REL`, section-address-to-offset map.
- **Dependencies/integration:** ABI/relocation hygiene checks.
- **Risks/study notes:** Parser is tightly coupled to `readelf` text layout; output-format drift can create false errors.

## `sources/base-system/glibc/scripts/merge-test-results.sh`
- **Purpose:** Merges per-test or per-subdir result files into consolidated output.
- **Important symbols/config:** modes `-s` (subdir tests), `-t` (top-level merge).
- **Dependencies/integration:** Test harness aggregation step.
- **Risks/study notes:** Treats missing/empty per-test results as `UNRESOLVED`; intentionally lightweight for high-frequency calls.

## `sources/base-system/glibc/scripts/mkinstalldirs`
- **Purpose:** Portable recursive directory creator (Automake utility).
- **Important symbols/config:** supports `-m`, `--help`, `--version`; probes safe `mkdir -p`.
- **Dependencies/integration:** Build/install infrastructure fallback.
- **Risks/study notes:** Handles historical `mkdir` quirks; verbose and compatibility-focused.

## `sources/base-system/glibc/scripts/move-if-change`
- **Purpose:** Move source to destination only when contents differ; otherwise delete source.
- **Important symbols/config:** `CMPPROG` override; `--help/--version`.
- **Dependencies/integration:** Common in generated-file update flows to avoid needless timestamp churn.
- **Risks/study notes:** Handles concurrent writers best-effort via post-failure compare.

## `sources/base-system/glibc/scripts/move-symbol-to-libc.py`
- **Purpose:** Moves selected ABI symbols from non-libc abilists into `libc.abilist`, preserving version nodes.
- **Important symbols/config:** `--only-linux`; placeholder `__<lib>_version_placeholder` for emptied version sets; fallback directory layouts (`fpu/nofpu`, `n32/n64`).
- **Dependencies/integration:** Uses `glibcsymbols`; walks `sysdeps` tree to rewrite abilists.
- **Risks/study notes:** Bulk tree edits are high-impact; symbol selection mistakes can propagate ABI map noise.

## `sources/base-system/glibc/scripts/process-advisories.sh`
- **Purpose:** Maintains advisory metadata (`update`) and generates NEWS snippets (`news`) from advisory files.
- **Important symbols/config:** `get_rel` via `git describe`; expects `advisories/` tree and fields like `Fix-Commit`.
- **Dependencies/integration:** Security release workflow tooling.
- **Risks/study notes:** Git tag naming assumptions (including `.9000` dev tags) are embedded; malformed advisory entries will break sed/grep pipeline.

## `sources/base-system/glibc/scripts/pylint`
- **Purpose:** Thin wrapper invoking `pylint` with repository-local `pylintrc`.
- **Important symbols/config:** `exec pylint --rcfile "${0%/*}/pylintrc"`.
- **Dependencies/integration:** Python lint entrypoint for scripts.
- **Risks/study notes:** Requires external `pylint` availability/version compatibility.

## `sources/base-system/glibc/scripts/pylintrc`
- **Purpose:** Lint policy for Python scripts (naming, style, complexity, reports).
- **Important symbols/config:** line length 79, module lines 1000, numerous regex naming constraints, disabled full reports.
- **Dependencies/integration:** Consumed by `scripts/pylint`.
- **Risks/study notes:** Some settings are legacy/pylint-version-sensitive; policy drift can cause false positives after tool upgrades.

## `sources/base-system/glibc/scripts/rellns-sh`
- **Purpose:** Computes/creates relative symlink target path (`ln -s` substitute).
- **Important symbols/config:** `-p` print-only mode; absolute-path normalization using `pwd -P` and `sed`.
- **Dependencies/integration:** Install/build symlink generation where relative links are preferred.
- **Risks/study notes:** Quoting is minimal; unusual whitespace in paths can misbehave.

## `sources/base-system/glibc/scripts/sort-makefile-lines.py`
- **Purpose:** Canonically sorts marked Makefile list blocks per glibc policy.
- **Important symbols/config:** block markers (`var += \` ... `# var`), custom comparator `glibc_makefile_numeric` for numeric suffix ordering under shared prefix.
- **Dependencies/integration:** Used directly and by `lint-makefiles.sh`.
- **Risks/study notes:** Regex-marker based; non-conforming Makefile formatting is ignored rather than corrected.

## `sources/base-system/glibc/scripts/soversions.awk`
- **Purpose:** Converts `shlib-versions.v` style input into normalized `soversions.i`.
- **Important symbols/config:** `DEFAULT` handling, first-definition wins (`numbers[lib]`), order tracking.
- **Dependencies/integration:** Feeds downstream name/version header generation.
- **Risks/study notes:** Uses associative output iteration (`for (c in lines)`), so emitted ordering may vary unless caller post-processes.

## `sources/base-system/glibc/scripts/sysd-rules.awk`
- **Purpose:** Generates sysdeps compilation rules (`sysd-rules`) without reading file input (driven by `-v` vars).
- **Important symbols/config:** required vars `all_object_suffixes`, `inhibit_sysdep_asm`, `config_sysdirs`, `sysd_rules_patterns`; target/dep pattern sorting by specificity.
- **Dependencies/integration:** Central build-rule expansion for sysdeps object selection.
- **Risks/study notes:** Pattern grammar errors are fatal; command suffix assembly is sensitive to naming conventions.

## `sources/base-system/glibc/scripts/test-installation.pl`
- **Purpose:** Post-install sanity test: compile/link tiny program against glibc libs, verify `ldd` points to expected SONAME versions, execute binary.
- **Important symbols/config:** reads `soversions.mk` and `config.make`; env overrides `CC`, `LD_SO`; filters certain libs.
- **Dependencies/integration:** Installation verification utility for primary-system glibc installs.
- **Risks/study notes:** Assumes host tool behavior (`ldd` output shape, naming); designed for “glibc as primary libc” only.

## `sources/base-system/glibc/scripts/test_printers_common.py`
- **Purpose:** Shared harness for GDB Python pretty-printer tests using `pexpect`.
- **Important symbols/config:** exit codes `PASS/FAIL/UNSUPPORTED`, minimum versions (`pexpect>=4`, `gdb>=7.8`), helpers (`init_test`, `test_printer`, `break_at`, etc.).
- **Dependencies/integration:** Used by printer-specific tests to drive GDB interactively.
- **Risks/study notes:** Timing/environment sensitive (timeouts, terminal behavior, debuginfod); regex-based output matching can be brittle across GDB versions.

## `sources/base-system/glibc/scripts/test_printers_exceptions.py`
- **Purpose:** Defines custom exceptions for printer tests (`NoLineError`, `DebugError`).
- **Important symbols/config:** structured message formatting via `__str__`.
- **Dependencies/integration:** Imported by `test_printers_common.py`.
- **Risks/study notes:** Low risk; simple utility module.

## `sources/base-system/glibc/scripts/tst-elf-edit.py`
- **Purpose:** In-place ELF editor for test artifacts (LOAD alignment edits, PT_TLS max size stress).
- **Important symbols/config:** options `-a`, `--maximize-tls-size`; classes `Elf_Ehdr`, `Elf_Phdr`; supports ELF32/ELF64 and endianness.
- **Dependencies/integration:** Test utility for loader alignment/TLS boundary test scenarios.
- **Risks/study notes:** Mutates binaries directly; format validation is limited to expected header/program-header invariants.

## `sources/base-system/glibc/scripts/tst-ld-trace.py`
- **Purpose:** Normalizes `LD_TRACE_LOADED_OBJECTS` output and compares against reference in architecture-neutral form.
- **Important symbols/config:** strips vdso, normalizes `ld*` to `ld` and `libc*` to `libc`, reports symmetric differences.
- **Dependencies/integration:** Loader tracing tests.
- **Risks/study notes:** Command parsing assumes leading `env`; output parsing depends on loader trace text conventions.

## `sources/base-system/glibc/scripts/update-abilist.sh`
- **Purpose:** Propagates newly added ABI symbols from one architecture diff to multiple abilist files.
- **Important symbols/config:** inputs `OLD NEW TARGETS...`; uses `sort -u`, `comm`, and `cmp`; skips deletions.
- **Dependencies/integration:** ABI maintenance workflow.
- **Risks/study notes:** Only adds symbols, intentionally not removing; requires carefully chosen source diff pair.

## `sources/base-system/glibc/scripts/update-copyrights`
- **Purpose:** Bulk-updates FSF copyright year ranges using gnulib script with glibc-specific exclusions/special cases.
- **Important symbols/config:** env knobs (`UPDATE_COPYRIGHT_*`), per-path exception logic, special handling for `--version` strings.
- **Dependencies/integration:** Repository maintenance task run from script path parent.
- **Risks/study notes:** Wide repository rewrite potential; must run with correct gnulib helper path and then rebuild generated files.

## `sources/base-system/glibc/scripts/vcstocl_quirks.py`
- **Purpose:** Project quirks plugin for `vcstocl` ChangeLog generation on glibc.
- **Important symbols/config:** `GlibcProjectQuirks`, `IGNORE_LIST`, macro rewrite patterns `MACRO_QUIRKS`, dynamic macro list from `include/libc-symbols.h`.
- **Dependencies/integration:** Depends on `frontend_c`/`projectquirks`; adapts parser behavior for glibc macro-heavy code.
- **Risks/study notes:** Macro rewrite heuristics can over/under-normalize complex constructs.

## `sources/base-system/glibc/scripts/versionlist.awk`
- **Purpose:** Extracts and emits ordered/filled version-set lists per library from `Versions` files.
- **Important symbols/config:** tracks `GLIBC_*` separately from others; ensures each lib gets full set coverage.
- **Dependencies/integration:** Used in versioning metadata preparation.
- **Risks/study notes:** Sort pipeline assumptions (`sort -u -t.` keys) encode version naming conventions.

## `sources/base-system/glibc/scripts/versions.awk`
- **Purpose:** Core version-script combiner: merges fragments, validates against `Versions.def`, emits `<lib>.map`, `first-versions.h`, `ldbl-compat-choose.h`.
- **Important symbols/config:** required vars `defsfile`, `buildroot`, `move_if_change`; functions `closeversion`, `elf_hash`, optional `!libc_pre_versions` handling.
- **Dependencies/integration:** Critical ABI/version map generation in build system.
- **Risks/study notes:** High criticality: errors affect exported symbol versions. Contains custom parsing/sorting and many side outputs, so regression tests around map diffs are essential.

