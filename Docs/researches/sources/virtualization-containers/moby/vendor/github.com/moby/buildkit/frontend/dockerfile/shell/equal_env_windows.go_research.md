# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/shell/equal_env_windows.go

Source group: `group-033584-a6d0d221df08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/shell/envVarTest`

- **Purpose**: Golden test matrix for shell-style variable expansion and quoting behavior in Dockerfile frontend parsing.
- **Important symbols/config**:
  - Record format: `scope|input | expected`.
  - `A` = all platforms, `U` = Unix-only expectation, `W` = Windows-only expectation.
  - `error` expected for invalid syntax/substitution cases.
  - Includes coverage for `${var:-x}`, `${var:+x}`, `${var:?x}`, `%/#`-style trimming behavior, escapes, quotes, positional/special params, Unicode/Korean cases.
- **Dependencies**: Depends on parser/expander semantics implemented in `lex.go` plus OS env-key behavior (`equal_env_unix.go` / `equal_env_windows.go`).
- **Integration role**: Regression safety net for BuildKit Dockerfile shell expansion compatibility.
- **Risks**:
  - Fixture is dense and easy to break accidentally (especially trailing spaces, escaping).
  - OS-divergent lines can hide cross-platform regressions if not run on both semantics.
- **Study notes**:
  - Use as authoritative behavior spec before changing expansion logic.
  - Pay attention to `SkipUnsetEnv`-adjacent expectations and unsupported modifiers.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/shell/equal_env_unix.go`

- **Purpose**: Unix env-key comparison/normalization policy.
- **Important symbols/config**:
  - Build tag `//go:build !windows`.
  - `EqualEnvKeys(from,to)` uses strict equality.
  - `NormalizeEnvKey(key)` is no-op.
- **Dependencies**: Called by env lookup construction/reads in `lex.go` (`EnvsFromSlice`, `envGetter.Get`).
- **Integration role**: Defines case-sensitive env behavior on non-Windows platforms.
- **Risks**: Diverges intentionally from Windows; tests must account for this split.
- **Study notes**: Any env-map refactor must preserve build-tagged platform behavior.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/shell/equal_env_windows.go`

- **Purpose**: Windows env-key comparison/normalization policy.
- **Important symbols/config**:
  - `EqualEnvKeys` uses `strings.EqualFold`.
  - `NormalizeEnvKey` uppercases keys.
- **Dependencies**: Same `lex.go` env plumbing as Unix version.
- **Integration role**: Ensures case-insensitive env handling consistent with Windows expectations.
- **Risks**:
  - Key-collision behavior when mixed-case duplicates exist.
  - Locale/casing subtleties from `ToUpper`/`EqualFold` assumptions.
- **Study notes**: Explains fixture differences like `$pwd` vs `$PWD` in `envVarTest`.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/shell/lex.go`

- **Purpose**: Core Dockerfile shell word parser/expander: quoting, escapes, var substitution, and post-expansion word splitting.
- **Important symbols/config**:
  - `Lex` config flags: `RawQuotes`, `RawEscapes`, `SkipProcessQuotes`, `SkipUnsetEnv`.
  - Public APIs: `ProcessWord`, `ProcessWords`, `ProcessWordWithMatches`.
  - `EnvGetter` abstraction + `EnvsFromSlice`.
  - Expansion engine: `processDollar` supports `${}`, `:-`, `:+`, `:?`, `%`, `#`, `/` replacement; partial shell compatibility.
  - Pattern conversion helpers: `convertShellPatternToRegex`, `trimPrefix`, `trimSuffix`.
- **Dependencies**:
  - Stdlib: `text/scanner`, `regexp`, `unicode`, `strings`, etc.
  - External: `github.com/pkg/errors`.
  - Platform behavior via `NormalizeEnvKey` and build-specific env key funcs.
- **Integration role**: Central behavior layer used by Dockerfile frontend instructions (ARG/ENV interpolation and tokenization paths).
- **Risks**:
  - Not full POSIX/Bash parity; unsupported modifiers intentionally error.
  - Regex-backed pattern logic may differ from shell edge semantics.
  - Stateful `Lex`/`shellWord` design is explicitly non-concurrent.
  - Escape/quote handling is subtle; small changes can cause broad regressions.
- **Study notes**:
  - Read alongside `envVarTest` and `wordsTest` as behavior contract.
  - `SkipUnsetEnv` materially changes output/lint behavior; verify callers’ expectations.
  - Heredoc handling here is limited to token prefix detection (`<<` spacing), not full heredoc parsing.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/shell/wordsTest`

- **Purpose**: Golden tests for `ProcessWords`-style token splitting after expansion, with quote/escape/trailing-space edge cases.
- **Important symbols/config**:
  - `ENV key=value` lines mutate test env between cases.
  - Output tokens are comma-separated in expectations (e.g., `hello,there`).
  - Includes explicit trailing-space-sensitive fixtures.
- **Dependencies**: Exercises splitting logic in `wordsStruct` + quote/escape/expansion paths in `lex.go`.
- **Integration role**: Guards behavior differences between raw expansion and final argv-like tokenization.
- **Risks**:
  - Very whitespace-sensitive; editor auto-trim can invalidate tests.
  - Quoted vs unquoted expansion differences are easy to regress.
- **Study notes**:
  - Treat this file as canonical for post-expansion whitespace semantics.
  - Preserve exact spacing comments and lines when editing.

