# Research: sources/input/libxkbcommon/scripts/update-keysyms-derived-headers.py

Source group: `group-022737-ae9e95686d13`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/libxkbcommon/scripts/doxygen-wrapper`
- **Purpose:** Runs Doxygen from the source root so relative paths in docs resolve consistently.
- **Important symbols/config:** `DOXYGEN`, `DOXYFILE`, `ABS_TOP_SRCDIR`; defaults `DOXYGEN_WARN_AS_ERROR=NO`, `DOXYGEN_QUIET=YES`.
- **Dependencies:** POSIX `sh`, `cd`, `exec`, Doxygen binary.
- **Integration role:** Build-helper wrapper for doc generation tooling.
- **Risks:** Minimal validation (assumes positional args are valid); failure is mostly immediate `cd`/exec failure.
- **Study notes:** Pattern is reused in other wrappers (`yacc-wrapper`): normalize cwd, then exec tool.

## `sources/input/libxkbcommon/scripts/ensure-stable-doc-urls.py`
- **Purpose:** Maintains stable HTML doc URLs by tracking canonical pages + aliases in YAML and generating redirect HTML pages.
- **Important symbols/config:** `ExitCode` bitflags; `OPTIONAL_ENTRY="__optional__"` for version-dependent pages; `REDIRECTION_PAGE_TEMPLATE`; commands `update-registry` and `generate-redirections`.
- **Dependencies:** `yaml`, `argparse`, `glob`, `pathlib`, Doxygen HTML output tree.
- **Integration role:** Post-doc-generation stabilization layer to avoid link rot across Doxygen output changes.
- **Risks:** Mutates `missing_updates` while iterating it (set mutation during iteration risk); relies on filename-level matching and registry correctness.
- **Study notes:** Handles older Doxygen variance explicitly via optional entries and fallback canonical alias selection.

## `sources/input/libxkbcommon/scripts/export-enums.py`
- **Purpose:** Extracts enums from public headers via libclang, updates YAML snapshots, and regenerates C artifacts from Jinja templates.
- **Important symbols/config:** Header sets (`LIBXKBCOMMON_HEADERS`), data paths (`data/enums`), subcommands `update/export/check`, helper checks for `xkb_feature` coverage.
- **Dependencies:** `clang.cindex`, `jinja2`, `json`, `difflib`.
- **Integration role:** Keeps enum metadata and feature-related generated C files synchronized with headers.
- **Risks:** `check_header()` references global `args` in diff output formatting (implicit global dependency); type assumptions (`value` int-ness) are strong in flag heuristics.
- **Study notes:** `--libclang-path` is critical for reproducibility on systems with nonstandard libclang installs.

## `sources/input/libxkbcommon/scripts/map-to-def`
- **Purpose:** Converts Unix-style version-script (`.map`) exports to MSVC `.def` exports.
- **Important symbols/config:** `symbols_from_map()` regex `^\s+(r?xkb_.*);`; SONAME major extraction `split(".")[0]`.
- **Dependencies:** Python stdlib (`re`, `pathlib`, `sys`).
- **Integration role:** Windows build/export compatibility bridge.
- **Risks:** Regex-only parsing can miss atypical formatting; symbol order is canonicalized (sorted set), not map-file order.
- **Study notes:** Straight pipeline tool; easy to rerun after map changes.

## `sources/input/libxkbcommon/scripts/pahole-fix.sh`
- **Purpose:** Uses `pahole` to suggest struct layout savings and prints full diffs for reorganized layouts.
- **Important symbols/config:** Iterates packable structs by savings (`sort -k4 -nr`); compares normal vs `--reorganize --fixup_silly_bitfields`.
- **Dependencies:** `bash`, `pahole`, `awk`, `sort`, `diff`, process substitution.
- **Integration role:** Manual optimization aid for ABI/layout work.
- **Risks:** Re-runs `pahole` many times (expensive); assumes expected `pahole` output columns/stability.
- **Study notes:** Diagnostic tool, not part of normal generation pipeline.

## `sources/input/libxkbcommon/scripts/perfect_hash.py`
- **Purpose:** Generates minimal perfect hash functions and code from key lists/templates (third-party derived implementation with local modifications).
- **Important symbols/config:** `Graph`, `StrSaltHash`, `IntSaltHash`, `generate_hash()`, `generate_code()`, CLI options (`--trials`, `--hft`, formatting knobs).
- **Dependencies:** Python stdlib (`optparse`, `tempfile`, `subprocess`, etc.).
- **Integration role:** Used by keysym-name generation to build compact fast name lookup.
- **Risks:** Randomized search may fail for large sets (`TooManyInterationsError`); legacy `optparse`; comment about power-of-2 salt and implementation details deserve verification.
- **Study notes:** Can be used as standalone generator or imported module; sanity-check execution path validates generated code.

## `sources/input/libxkbcommon/scripts/ucd.py`
- **Purpose:** Parses Unicode Character Database files and exposes ICU-like case/category query behavior.
- **Important symbols/config:** `CodePointRange`, `PropertyEntry`, `UnicodeDataEntry`, `DB.parse_ucd()`, methods `isULowercase/isUUppercase/istitle/tolower/toupper`.
- **Dependencies:** Python stdlib; optional `icu` in `__main__` test path.
- **Integration role:** Fallback Unicode backend when ICU is unavailable or outdated (used by keysym case mapping generator).
- **Risks:** Parsing is format-sensitive; assertions in test mode are expensive (full Unicode range).
- **Study notes:** API shape intentionally mimics ICU usage patterns in other scripts.

## `sources/input/libxkbcommon/scripts/update-keysyms`
- **Purpose:** Orchestrates full keysym regeneration workflow.
- **Important symbols/config:** Sets `LC_CTYPE`/`LC_COLLATE` to `C.UTF-8`; runs definitions, names handling, and derived-header scripts.
- **Dependencies:** Shell + three Python helper scripts.
- **Integration role:** Single entrypoint for consistent keysym data/code regeneration.
- **Risks:** No strict error mode (`set -e` absent); pipeline depends on each helper script’s assumptions.
- **Study notes:** Order is significant: definitions -> names handling -> derived headers.

## `sources/input/libxkbcommon/scripts/update-keysyms-case-mappings.py`
- **Purpose:** Generates compressed case-mapping tables for legacy keysyms and Unicode keysyms, then emits C implementation and related test/header updates.
- **Important symbols/config:** `XKBCOMMON` ctypes wrapper; `Entry` delta model; overlap/chunk compressor (`Overlap`, `OverlappedSequences`, `ChunksCompressor`, `ArrayCompressor`); `Strategy` framework; writes `src/keysym-case-mappings.c`, patches `src/keysym.h.jinja`, generates test header.
- **Dependencies:** Python 3.12+, `jinja2`, `yaml`, ICU (`PyICU`) or local `ucd.py` fallback, dynamic `libxkbcommon`.
- **Integration role:** Core generator behind runtime APIs like `xkb_keysym_to_lower/upper` and case predicates.
- **Risks:** Heavy optimization search over large datasets (runtime/memory); dynamic library discovery/load failures; many assertions/consistency invariants can abort generation.
- **Study notes:** Two-level chunk-offset compression is the key design: optimize data + first-level offsets jointly for size.

## `sources/input/libxkbcommon/scripts/update-keysyms-definitions.py`
- **Purpose:** Converts Xorg keysym headers into `xkbcommon-keysyms.h` format.
- **Important symbols/config:** Regex-driven transformations (`keysym_entry_pattern`, guard handling, XK→XKB prefix rewrite, `_EVDEVK` expansion); `X11_HEADERS_PREFIX` env override.
- **Dependencies:** Python stdlib, system X11 headers.
- **Integration role:** Source-of-truth import step for keysym constants.
- **Risks:** Strongly tied to header text conventions; raises on unexpected nesting/redefinitions; comment rewrite logic is delicate.
- **Study notes:** Emits to stdout; caller script redirects into the target header.

## `sources/input/libxkbcommon/scripts/update-keysyms-derived-headers.py`
- **Purpose:** Computes keysym bounds/name metrics and ambiguous casefold-name sets, then generates related headers.
- **Important symbols/config:** `KEYSYM_PATTERN`; `MAX_AMBIGUOUS_NAMES=3`; outputs via Jinja to `src/keysym.h` and `test/keysym.h`.
- **Dependencies:** `jinja2`, regex, parsed keysym header.
- **Integration role:** Keeps compile-time constants and tests aligned with generated keysym namespace.
- **Risks:** Hard cap on ambiguous names can break if dataset grows beyond assumptions.
- **Study notes:** Tracks both canonical-name max and any-name max for sizing logic.

## `sources/input/libxkbcommon/scripts/update-keysyms-names-handling.py`
- **Purpose:** Generates `src/keysym-names.h` data/lookup code for name↔keysym conversions, deprecated aliases, and parser keyword-clash checks.
- **Important symbols/config:** Deterministic RNG seed (`random.seed(b"libxkbcommon")`); uses `perfect_hash.generate_code`; sentinel values `UNICODE_KEYSYM`, `DEPRECATED_KEYSYM`; size/index limits for compact tables.
- **Dependencies:** local `perfect_hash` module, input keysym header, parser `keywords.gperf`.
- **Integration role:** Central generated lookup infrastructure used by name parsing/serialization paths.
- **Risks:** Table offset/index limits (`uint16_t` + packed alias metadata) can be exceeded as keyspace grows; clash-checking logic is complex and easy to regress.
- **Study notes:** Also validates parser compatibility with keysym names, not just table generation.

## `sources/input/libxkbcommon/scripts/update-keywords`
- **Purpose:** Regenerates `keywords.c` from `keywords.gperf`.
- **Important symbols/config:** `gperf src/xkbcomp/keywords.gperf > src/xkbcomp/keywords.c`.
- **Dependencies:** `sh`, `gperf`.
- **Integration role:** Scanner/parser keyword table refresh step.
- **Risks:** No explicit error mode; depends on `gperf` availability/version.
- **Study notes:** Very small wrapper; typically run when grammar keywords change.

## `sources/input/libxkbcommon/scripts/update-merge-modes-tests.py`
- **Purpose:** Programmatically generates merge-mode test inputs and C test harness data for keycodes/types/compat/symbols behavior.
- **Important symbols/config:** Rich model layer (`MergeMode`, `Component`, `ComponentTemplate`, `TestEntry`, `SymbolsTestGroup`); compiler profile switch (`xkbcommon`, `xkbcomp`, `kbvm`); writes C via `test/merge_modes.c.jinja` and XKB data files.
- **Dependencies:** `jinja2`, substantial embedded test matrices and expected outcomes.
- **Integration role:** Encodes merge semantics as generated golden tests across implementations/syntax variants.
- **Risks:** Very high complexity and implicit invariants (ID allocation, Linux keycode table, type combinations); maintenance burden is significant.
- **Study notes:** Treat as a DSL-backed test generator, not a simple script; understanding `TestEntry` transformations is key.

## `sources/input/libxkbcommon/scripts/update-message-registry.py`
- **Purpose:** Loads message registry YAML, validates entries, and generates public/internal error code artifacts and docs; can also suggest free message codes.
- **Important symbols/config:** Enums `Type`, `Visibility`; `Version` semantics (`MIN_PUBLIC_VERSION`); `Entry` parser; reads `XKB_MAX_GROUPS*` constants from `src/keymap.h`; subcommand `get-new-code`.
- **Dependencies:** `jinja2`, `yaml`, `secrets`, regex parsing.
- **Integration role:** Single-source registry pipeline for error/warning code definitions, tooling strings, and documentation.
- **Risks:** Validation uses `assert` heavily (disabled under `python -O`); random code suggestion may include duplicates in one run.
- **Study notes:** Supports differential internal/public introduction versions for the same logical message.

## `sources/input/libxkbcommon/scripts/yacc-wrapper`
- **Purpose:** Runs yacc/bison from source root and post-processes outputs to prepend parser license header and “do not edit” notice.
- **Important symbols/config:** Strict arg count (`5`), `--defines`, `--output`, `--name-prefix=_xkbcommon_`; extracts initial C comment block from `.y` via `awk`.
- **Dependencies:** POSIX `sh`, `awk`, yacc/bison tool.
- **Integration role:** Normalizes parser generation and output headers in Unix-like builds.
- **Risks:** Uses full-file shell variable buffering when rewriting output files; assumes parser file begins with desired comment block.
- **Study notes:** Adds provenance text directly into generated `.c` and `.h`.

## `sources/input/libxkbcommon/scripts/yacc-wrapper.bat`
- **Purpose:** Windows batch wrapper for yacc invocation from source root.
- **Important symbols/config:** Argument unquoting/requoting via `%~`; checks for 5 args; runs yacc with same `--defines/--output/--name-prefix`.
- **Dependencies:** Windows `cmd`, yacc/bison binary.
- **Integration role:** Cross-platform counterpart to shell wrapper for parser generation.
- **Risks:** Does not replicate Unix wrapper’s license/header post-processing; potential quoting edge cases around `%YACC%` command path.
- **Study notes:** Functional parity is partial by design (generation only).

