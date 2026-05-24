# Research: sources/base-system/glibc/posix/rxspencer/COPYRIGHT

Source group: `group-002554-0d7bf431581f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/posix/rxspencer/COPYRIGHT`

- **Purpose**: Defines the licensing and attribution terms for Henry Spencer’s regex code vendored in `rxspencer`.
- **Important terms/symbols**:
  - Copyright years: 1992, 1993, 1994, 1997.
  - Core conditions: no liability, no origin misrepresentation, altered versions must be marked, notice must remain intact.
- **Dependencies**: Not code-dependent; legal metadata consumed by distribution/compliance processes.
- **Integration role**: Establishes redistribution/modification conditions for this subcomponent inside glibc’s regex implementation.
- **Risks**:
  - Documentation/credit obligations are explicit; packaging or downstream rebundling can violate terms if attribution is omitted.
  - “Notice may not be removed or altered” is strict; automated license normalization could break compliance.
- **Study notes**:
  - Treat this as a custom permissive license text, not generic MIT/BSD boilerplate.
  - Keep this file intact during refactors/vendor syncs.

## `sources/base-system/glibc/posix/rxspencer/tests`

- **Purpose**: Data-driven conformance/regression corpus for regex compile/match behavior (ERE/BRE, flags, captures, edge cases, historical bugs).
- **Important symbols/configuration**:
  - Tab-separated schema: `RE`, `flags`, then expected compile/match outcomes.
  - `C` flag means compile should fail and field 3 is error mnemonic (e.g., `EPAREN`, `BADRPT`, `EBRACK`).
  - Special test encoding: `N` newline, `S` space, `T` tab, `Z` NUL.
  - `@` prefix in expected match/capture encodes null-string match position semantics.
  - Flag map includes `b` (BRE), `&` (test both BRE/ERE), `i` (`REG_ICASE`), `m` (`REG_NOSPEC`), `n` (`REG_NEWLINE`), `^/$` (`REG_NOTBOL/REG_NOTEOL`), `#` (`REG_STARTEND`), `p` (`REG_PEND`), `s` (`REG_NOSUB`).
- **Dependencies**:
  - Requires a harness that maps flags to `regcomp`/`regexec` options and validates submatches.
  - Implicitly depends on POSIX regex semantics and locale-sensitive character class/collation behavior.
- **Integration role**:
  - Acts as authoritative behavior lock for `rxspencer` in glibc, covering parsing, execution, error reporting, backrefs, repetition, bracket expressions, anchors, boundaries, and NUL handling.
  - Comments document expected divergences/undefined areas and historical standards ambiguities.
- **Risks**:
  - Locale/collation-sensitive cases can be environment-dependent.
  - Some lines are intentionally commented as invalid/undefined or known cross-implementation differences; misreading these can cause false regressions.
  - Heavy backreference and repetition tests stress NFA/DFA limits and can expose performance/pathological behavior.
  - `REG_NOSUB` marked “not really testable,” leaving partial semantic coverage.
- **Study notes**:
  - Read header comments first; they define the full mini-language and expected-field semantics.
  - Group analysis by category blocks (`# basics`, `# brackets`, `# subtleties`, etc.) to map failures quickly.
  - Pay special attention to tests with explicit commentary; they often encode portability pitfalls or spec gray areas.

