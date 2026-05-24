# Research: sources/virtualization-containers/buildah/vendor/github.com/moby/buildkit/frontend/dockerfile/shell/equal_env_windows.go

Source group: `group-027739-744def8acfae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/buildah/vendor/github.com/moby/buildkit/frontend/dockerfile/shell/envVarTest](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/github.com/moby/buildkit/frontend/dockerfile/shell/envVarTest)
- **Purpose**: Table-driven fixture for env expansion/quoting behavior in Dockerfile shell lexing.
- **Important symbols/config**:
  - Line format is `MODE|input|expected`.
  - `A` = applies everywhere, `U` = Unix-specific, `W` = Windows-specific.
  - Includes explicit expectations for `error` outcomes.
- **Dependencies**: Consumed by test logic (not shown here) that parses this fixture and compares expansion results.
- **Integration role**: Regression contract for `lex.go` expansion semantics, including quoting, escaping, `${...}` modifiers, positional/special params, Unicode handling, and Windows/Unix env-key differences.
- **Risks**:
  - Very brittle formatting dependencies (notably required trailing spaces).
  - Behavior encoded here intentionally diverges from full shell semantics (e.g., positional/special params unset in Dockerfile context), which can surprise contributors.
- **Study notes**:
  - Good map of supported modifiers: `:-`, `:+`, `:?`, `%`, `#`, `/` replacement.
  - Documents unsupported/invalid forms via expected `error`.

### [sources/virtualization-containers/buildah/vendor/github.com/moby/buildkit/frontend/dockerfile/shell/equal_env_unix.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/github.com/moby/buildkit/frontend/dockerfile/shell/equal_env_unix.go)
- **Purpose**: Unix-specific env-key comparison/normalization.
- **Important symbols/config**:
  - Build tag `//go:build !windows`.
  - `EqualEnvKeys`: case-sensitive equality.
  - `NormalizeEnvKey`: no-op.
- **Dependencies**: Used indirectly by env map creation/lookups in `lex.go`.
- **Integration role**: Ensures Unix env behavior preserves case sensitivity.
- **Risks**: Cross-platform drift if call sites assume case-insensitive behavior everywhere.
- **Study notes**: Minimal file; platform semantics are intentionally centralized here.

### [sources/virtualization-containers/buildah/vendor/github.com/moby/buildkit/frontend/dockerfile/shell/equal_env_windows.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/github.com/moby/buildkit/frontend/dockerfile/shell/equal_env_windows.go)
- **Purpose**: Windows-specific env-key comparison/normalization.
- **Important symbols/config**:
  - `EqualEnvKeys`: `strings.EqualFold` (case-insensitive).
  - `NormalizeEnvKey`: uppercases keys.
- **Dependencies**: `strings`; used by `EnvsFromSlice`/`envGetter.Get` in `lex.go`.
- **Integration role**: Makes env lookup case-insensitive on Windows, matching expected platform behavior.
- **Risks**: Uppercasing strategy could have edge cases with non-ASCII key names; tests already highlight `$pwd` vs `$PWD` differences.
- **Study notes**: Platform split directly explains `U`/`W` fixture divergence in `envVarTest`.

### [sources/virtualization-containers/buildah/vendor/github.com/moby/buildkit/frontend/dockerfile/shell/lex.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/github.com/moby/buildkit/frontend/dockerfile/shell/lex.go)
- **Purpose**: Core lexer/expander for Dockerfile shell-like word parsing, quote handling, whitespace splitting, and env substitution.
- **Important symbols/config**:
  - `Lex` options: `RawQuotes`, `RawEscapes`, `SkipProcessQuotes`, `SkipUnsetEnv`, `escapeToken`.
  - Entry points: `ProcessWord`, `ProcessWords`, `ProcessWordWithMatches`.
  - Tracking type: `ProcessWordResult` (`Matched`/`Unmatched` env names).
  - Parser helpers: `processStopOn`, `processSingleQuote`, `processDoubleQuote`, `processDollar`, `processName`.
  - Env abstraction: `EnvGetter`, `EnvsFromSlice`, `envGetter`.
  - Pattern logic for `${var%...}`, `${var#...}`, `${var/.../...}` via `convertShellPatternToRegex`, `trimPrefix`, `trimSuffix`.
- **Dependencies**:
  - Stdlib: `bytes`, `fmt`, `regexp`, `slices`, `strings`, `text/scanner`, `unicode`.
  - External: `github.com/pkg/errors`.
  - OS-specific key normalization through `NormalizeEnvKey`.
- **Integration role**:
  - Shared parser used by Dockerfile frontend to evaluate instructions with shell-like expansion.
  - Provides both final text and tokenized word list, plus lint-friendly matched/unmatched var sets.
- **Risks**:
  - Explicitly not concurrency-safe (`Lex` keeps mutable state).
  - Feature subset: not full POSIX shell; unsupported modifiers/error paths can break unexpected inputs.
  - Pattern conversion excludes bracket expressions (`[]`), may differ from user shell expectations.
  - Escape semantics are nuanced; changes can regress many edge cases.
- **Study notes**:
  - `SkipUnsetEnv` preserves unresolved expressions instead of collapsing to empty.
  - `${...}` handling includes error messaging for invalid substitutions and missing delimiters.
  - Includes lightweight heredoc opener detection (`<<` + optional spaces), not full heredoc parsing.

### [sources/virtualization-containers/buildah/vendor/github.com/moby/buildkit/frontend/dockerfile/shell/wordsTest](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/github.com/moby/buildkit/frontend/dockerfile/shell/wordsTest)
- **Purpose**: Fixture for post-expansion word-splitting behavior (spaces, quotes, escapes, env values).
- **Important symbols/config**:
  - `ENV key=value` lines mutate fixture environment.
  - `input | expected` format, with comma-delimited expected word splits.
  - Contains strict trailing-space test lines marked with comments.
- **Dependencies**: Consumed by test harness for `ProcessWords`-style behavior.
- **Integration role**: Validates interaction between expansion and final tokenization (quoted vs unquoted whitespace).
- **Risks**:
  - High sensitivity to whitespace/trailing spaces; easy accidental test corruption.
  - Fixture readability can hide whether commas are delimiters vs literal output conventions.
- **Study notes**:
  - Confirms split happens after expansion.
  - Demonstrates different behavior for quoted expansions (`"${space}"`) vs unquoted (`${space}`).

