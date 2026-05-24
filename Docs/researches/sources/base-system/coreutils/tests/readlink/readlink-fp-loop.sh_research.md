# Research: sources/base-system/coreutils/tests/readlink/readlink-fp-loop.sh

Source group: `group-001215-d20860a5ce83`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `can-e.sh`
- **Purpose:** Verifies `readlink -e` (canonicalize-existing) only succeeds when the fully resolved path exists; missing components and invalid trailing slash-on-file cases must fail.
- **Important symbols/config:** Uses test harness init (`tests/init.sh`), `path_prepend_ ./src`, `print_ver_`; captures physical cwd with `env pwd -P`; uses `returns_ 1` for expected failures; loops over relative and absolute input prefixes (`""` and `"$pwd/$tmp/"`).
- **Dependencies:** Shell utilities (`mkdir`, `touch`, `ln`, `rmdir`, `pwd`), coreutils `readlink`, harness helpers (`framework_failure_`, `fail`, `Exit`).
- **Integration role:** Baseline behavioral contract for `-e` mode across regular files, dirs, symlinks to existing/missing targets, and path suffix traversal.
- **Risks/portability:** Includes conditional skip for systems that cannot remove current working directory; relies on physical path normalization (`pwd -P`) to avoid symlinked cwd ambiguity.
- **Study notes:** Key distinction shown: `-e` rejects unresolved endpoints and rejects continuing through non-directories.

### `can-f.sh`
- **Purpose:** Tests `readlink -f` (canonicalize) semantics: allow missing final component in some cases, but still fail when traversal requires nonexistent intermediate directories or invalid directory descent.
- **Important symbols/config:** Same harness pattern as `can-e.sh`; adds self-referential symlink `link5 -> link5` to assert loop detection failure; checks many trailing-slash and deeper-component combinations.
- **Dependencies:** Same base shell/coreutils/harness dependencies plus loop behavior in `readlink`.
- **Integration role:** Defines `-f` behavior envelope between strict `-e` and permissive `-m`, including symlink expansion with partial canonicalization.
- **Risks/portability:** CWD-removal test is conditional; exact failure text is not asserted here, only exit status/stdout emptiness.
- **Study notes:** Useful comparison file for mode semantics: `-f` can output canonical path for missing leaf (`missing`) but not for impossible deeper traversal (`missing/more`).

### `can-m.sh`
- **Purpose:** Validates `readlink -m` (canonicalize-missing) normalizes paths even when components do not exist, including through symlink expansions.
- **Important symbols/config:** Mirrors structure of `can-f.sh` but expects success for previously failing missing-path extensions; asserts normalization strips redundant `./` and trailing `/`.
- **Dependencies:** Same harness and shell primitives; relies on `readlink -m` behavior.
- **Integration role:** Confirms most permissive canonicalization mode used by scripts needing normalized output without filesystem existence guarantees.
- **Risks/portability:** Still retains removed-cwd check block (using `-e` there), but main assertions are mode-specific and path-based.
- **Study notes:** Directly demonstrates progression across modes: cases failing under `-e`/`-f` are expected to succeed under `-m`.

### `multi.sh`
- **Purpose:** Checks multi-argument behavior, exit codes when some args fail, and delimiter behavior with `--zero` and `-n`.
- **Important symbols/config:** `readlink link1 link1` success; mixed existing/missing args expected to return nonzero; `-m` used so missing path printing is deterministic; `compare` validates binary-safe NUL-delimited output.
- **Dependencies:** Harness helpers plus `printf`, `xargs`, `rm`; requires `readlink` support for `--zero` and `-n`.
- **Integration role:** Guards CLI contract for batch processing pipelines and xargs usage.
- **Risks/portability:** Notes BSD behavioral difference (delimiter suppression) explicitly; test codifies GNU behavior.
- **Study notes:** Important edge case: final `xargs` batch may omit trailing delimiter, so expected output intentionally reflects that.

### `readlink-fp-loop.sh`
- **Purpose:** Regression test for historical false-positive ELOOP in canonicalization (`readlink` 6.9), plus validation that real loops still error.
- **Important symbols/config:** Crafts symlink graph where same symlink is dereferenced multiple times without loop; captures loop diagnostic prefix and reuses message tail for stable comparison across tests.
- **Dependencies:** Harness helpers, `readlink -v -e`, `cat`, `case` matching, file/symlink ops.
- **Integration role:** Protects loop-detection algorithm correctness (avoiding both false positives and false negatives), including hash-table path in resolver.
- **Risks/portability:** Error-message string matching depends on GNU diagnostic prefix format (`readlink: path: ...`), though script minimizes brittleness by extracting suffix once.
- **Study notes:** Valuable for understanding resolver internals: repeated dereference is not itself a loop; only cyclic graph should fail.

### `readlink-posix.sh`
- **Purpose:** Verifies `POSIXLY_CORRECT=1` behavior in default readlink mode: non-symlink operand must emit diagnostic and nonzero status.
- **Important symbols/config:** Expected stderr text stored in `exp`; applies `sed` normalization for Haiku capitalization variance; confirms POSIX mode does **not** alter `-f/-e/-m` behavior.
- **Dependencies:** Harness functions, `env`, `sed`, `compare`.
- **Integration role:** Ensures standards-compliance switch only affects relevant code paths.
- **Risks/portability:** Diagnostic text is locale/OS sensitive; script partially hardens against one known variant (“Argument” vs “argument”).
- **Study notes:** Clear split between “readlink mode” and canonicalization modes under POSIX env flag.

### `readlink-root.sh`
- **Purpose:** Tests root-path canonicalization corner cases for `-e` with `/`, `//`, `///`, dotted forms, and symlinks targeting those roots.
- **Important symbols/config:** Determines whether `//` is distinct from `/` on host via `stat -c %d:%i`; sets `double_slash` accordingly; mixes `-e` and `-f` where `//dev` existence cannot be assumed.
- **Dependencies:** `stat`, `test`, `ln`, `readlink`, harness compare/fail flow.
- **Integration role:** Encodes platform-dependent root semantics while preserving deterministic expected output.
- **Risks/portability:** `//` behavior is implementation-defined; this test explicitly adapts, preventing false failures across systems.
- **Study notes:** Good example of robust portability testing: probe runtime semantics first, then build expectations dynamically.

### `rl-1.sh`
- **Purpose:** Basic readlink-mode smoke test (no canonicalization flags): symlink contents returned verbatim; non-symlink/missing inputs fail.
- **Important symbols/config:** Minimal fixture (`regfile`, `link1`, `link2`), checks stdout exact target text and failure emptiness via `returns_ 1`.
- **Dependencies:** Standard harness and shell file/symlink primitives.
- **Integration role:** Foundational contract test for plain `readlink` behavior independent of `-e/-f/-m`.
- **Risks/portability:** Low complexity; primarily sensitive to command exit-status semantics.
- **Study notes:** Demonstrates that dangling symlink read (`link2 -> missing`) succeeds in plain mode because only link payload is read.

