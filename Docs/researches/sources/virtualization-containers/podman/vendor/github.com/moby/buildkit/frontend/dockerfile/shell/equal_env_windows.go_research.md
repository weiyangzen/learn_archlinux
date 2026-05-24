# Research: sources/virtualization-containers/podman/vendor/github.com/moby/buildkit/frontend/dockerfile/shell/equal_env_windows.go

Source group: `group-035327-b4606c2eaed4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/moby/buildkit/frontend/dockerfile/shell/envVarTest`
- **Purpose**: Golden test matrix for Dockerfile shell-like variable expansion and quoting behavior. Each row maps input expression to expected output or `error`.
- **Important symbols/config**:
  - Prefixes `A|`, `U|`, `W|` indicate all platforms, Unix-only, Windows-only expectations.
  - Exercises escapes, single/double quotes, `${...}` operators (`:-`, `:+`, `:?`, `%`, `#`, `/` forms), positional/special params, UTF-8/Korean strings.
  - Encodes assumptions about env values (e.g., `PWD=/home`, `SHELL=bash`, `KOREAN=한국어`, unset vars like `XXX`).
- **Dependencies**: Consumed by test harness in this shell package (fixture-style input, not Go code itself).
- **Integration role**: Defines compatibility contract for `lex.go` expansion logic across OS-specific env-key behavior.
- **Risks**:
  - Fixture parsing is format-sensitive (spacing/trailing spaces/comments matter).
  - Platform split (`U` vs `W`) can hide regressions if CI does not run both.
  - Complex substitution cases can drift from POSIX/bash expectations if parser logic changes.
- **Study notes**: High-value reference for edge cases; use it as the first checkpoint when modifying `processDollar`, quote handling, or env lookup semantics.

### `sources/virtualization-containers/podman/vendor/github.com/moby/buildkit/frontend/dockerfile/shell/equal_env_unix.go`
- **Purpose**: Unix implementation of environment key comparison/normalization.
- **Important symbols/config**:
  - `//go:build !windows` gates file to non-Windows builds.
  - `EqualEnvKeys(from, to)` uses case-sensitive equality.
  - `NormalizeEnvKey(key)` is a no-op.
- **Dependencies**: Called by env access paths in `lex.go` (`EnvsFromSlice`, `envGetter.Get`).
- **Integration role**: Establishes Unix env semantics (`PATH` and `Path` treated differently).
- **Risks**: Any mismatch with Windows counterpart causes cross-platform expansion inconsistencies.

### `sources/virtualization-containers/podman/vendor/github.com/moby/buildkit/frontend/dockerfile/shell/equal_env_windows.go`
- **Purpose**: Windows implementation of environment key comparison/normalization.
- **Important symbols/config**:
  - `EqualEnvKeys` uses `strings.EqualFold`.
  - `NormalizeEnvKey` uppercases keys via `strings.ToUpper`.
- **Dependencies**: Standard library `strings`; used indirectly by `envGetter` lookup flow in `lex.go`.
- **Integration role**: Makes env variable resolution case-insensitive on Windows, matching OS conventions.
- **Risks**:
  - Non-ASCII case-folding/uppercasing behavior may differ from expectations in rare locales.
  - Divergence from fixture expectations (`$pwd` vs `$PWD`) if normalization logic changes.

### `sources/virtualization-containers/podman/vendor/github.com/moby/buildkit/frontend/dockerfile/shell/lex.go`
- **Purpose**: Core lexer/expander for Dockerfile shell words: quote processing, escape handling, env substitution, and post-expansion word splitting.
- **Important symbols/config**:
  - `Lex` options: `RawQuotes`, `RawEscapes`, `SkipProcessQuotes`, `SkipUnsetEnv`, `escapeToken`.
  - Entry points: `ProcessWord`, `ProcessWords`, `ProcessWordWithMatches`.
  - `EnvGetter` abstraction + `EnvsFromSlice`.
  - Core parsing methods: `processStopOn`, `processSingleQuote`, `processDoubleQuote`, `processDollar`, `processName`.
  - Supports modifiers: `${var}`, `${var:-word}`, `${var:+word}`, `${var:?word}`, `${var#pat}`, `${var%pat}`, `${var/pat/repl}`, `${var//pat/repl}`.
  - Pattern engine: `convertShellPatternToRegex`, `trimPrefix`, `trimSuffix`, plus reverse helpers for suffix logic.
- **Dependencies**:
  - Stdlib: `text/scanner`, `regexp`, `unicode`, `strings`, `bytes`, `slices`, `fmt`.
  - External: `github.com/pkg/errors`.
  - OS-specific env behavior via `NormalizeEnvKey` implementations.
- **Integration role**: This is the behavioral engine behind Dockerfile frontend variable expansion and tokenization in vendored BuildKit.
- **Risks**:
  - Not concurrency-safe (`Lex` has mutable internal state and reuses buffers/scanner).
  - Shell compatibility is partial; unsupported modifiers/errors can surprise users.
  - Regex-based wildcard conversion intentionally omits bracket expressions (`[]`), limiting parity with full shell patterns.
  - Escape/quote corner cases are dense; small parser changes can cause broad regressions.
- **Study notes**:
  - `processDollar` is the highest-impact path for correctness.
  - `SkipUnsetEnv` materially changes output (preserve unresolved vars vs empty/error behavior depending on modifier).
  - `ProcessWords` splitting happens after substitution; quoted text preserves spaces via `addRaw*` paths.

### `sources/virtualization-containers/podman/vendor/github.com/moby/buildkit/frontend/dockerfile/shell/wordsTest`
- **Purpose**: Word-splitting fixture focused on whitespace, quotes, escapes, and env-substitution interactions.
- **Important symbols/config**:
  - `ENV key=value` lines mutate test environment during the fixture run.
  - Comma-separated expected outputs represent tokenized word boundaries.
  - Includes explicit trailing-space-sensitive cases.
- **Dependencies**: Consumed by package test harness validating `ProcessWords` behavior from `lex.go`.
- **Integration role**: Guards splitting semantics (especially post-expansion spaces and quoting preservation) that Dockerfile instruction parsing depends on.
- **Risks**:
  - Trailing-space preservation is fragile in editors/formatters.
  - Misreading comma notation can cause incorrect fixture updates.
- **Study notes**: Use alongside `envVarTest`: this file emphasizes token boundaries, while `envVarTest` emphasizes scalar expansion correctness.

