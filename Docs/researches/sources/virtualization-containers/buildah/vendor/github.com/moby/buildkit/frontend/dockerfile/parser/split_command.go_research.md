# Research: sources/virtualization-containers/buildah/vendor/github.com/moby/buildkit/frontend/dockerfile/parser/split_command.go

Source group: `group-027738-4b0da7e98d9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `directives.go`
- **Purpose:** Parses Dockerfile parser directives at file start (`# syntax=...`, `# escape=...`, `# check=...`) and provides a flexible syntax detector for multiple formats.
- **Important symbols/configuration:**
  - `keySyntax`, `keyCheck`, `keyEscape`, `validDirectives`: whitelist of accepted directive keys.
  - `DirectiveParser`: stateful line-by-line parser with `line`, `comment`, `seen`, `done` to enforce “directives only at top” behavior.
  - `directiveRegexp`: `^([a-zA-Z][a-zA-Z0-9]*)\s*=\s*(.+?)\s*$` for `key=value`.
  - `DetectSyntax` / `ParseDirective` / `parseDirective`: layered detection (`#`, optional `//`, optional JSON object).
  - `discardBOM`, `discardShebang`: normalize preamble handling.
- **Dependencies:** `errors` for duplicate-directive errors; `Range`/`Position` from `errors.go` for source locations.
- **Integration role:** Called early by parser flow to establish syntax and escape behavior before instruction parsing. Supports nonstandard sources (C-style comments, JSON payload).
- **Risks:** Strict top-of-file termination (`done=true`) means any non-directive/comment line ends directive scanning immediately; malformed directives silently stop scan instead of warning; only one instance per directive key allowed.
- **Study notes:** `detectDirectiveFromParser` truncates value to first space for returned short value (`p`) but also returns full value (`d.Value`), useful for callers needing canonical vs full commandline.

### `errors.go`
- **Purpose:** Adds structured source-location metadata to parse errors.
- **Important symbols/configuration:**
  - `LocationError`: wraps `error` with `Locations [][]Range` (supports multiple location attachments).
  - `WithLocation` vs `SetLocation`: append location vs replace existing location list.
  - `toRanges(start,end)`: expands line interval into per-line `Range`.
- **Dependencies:** `github.com/pkg/errors` (`errors.As`) and `github.com/moby/buildkit/util/stack` (`stack.Enable`) for stack-aware wrapping.
- **Integration role:** `Parse` and helpers decorate failures with accurate line spans; downstream tooling can inspect/walk wrapped errors.
- **Risks:** Location granularity is line-level unless caller fills `Character`; repeated wrapping can accumulate many ranges and may need consumer-side normalization.
- **Study notes:** `withLocation(err,start,end)` normalizes invalid intervals (`end<=start`) to single line, preventing empty ranges.

### `line_parsers.go`
- **Purpose:** Implements per-instruction argument parsers and normalizes instruction arguments into `Node` linked structures.
- **Important symbols/configuration:**
  - JSON handling: `parseJSON`, `parseMaybeJSON`, `parseMaybeJSONToList`, sentinel errors `errDockerfileNotStringArray`, `errDockerfileNotJSONArray`.
  - Key/value handling: `parseNameVal` (supports old `KEY name value` + new `KEY name=value`), `parseNameOrNameVal` (strict ARG-like token list).
  - Tokenization: `parseWords` honors quotes and escape token from parser directives.
  - Special commands: `parseSubCommand` (`ONBUILD`), `parseHealthConfig` (`HEALTHCHECK <type> <cmd>`).
- **Dependencies:** Relies on package globals (`reWhitespace`, `Node`, `directives`) defined in parser package.
- **Integration role:** Used through dispatch table in `parser.go`; each Dockerfile command maps to one of these parsers.
- **Risks:** Mixed legacy/new env syntax can yield confusing errors; JSON parse fallback behavior differs depending on error type; linked-list node model is easy to misuse if traversal logic assumes arrays.
- **Study notes:** `parseWords` preserves quote characters intentionally; quote stripping/semantic interpretation occurs later in processing.

### `parser.go`
- **Purpose:** Core Dockerfile parser that scans lines, handles continuations/comments/directives/heredocs, dispatches instruction parsing, and returns AST plus warnings.
- **Important symbols/configuration:**
  - `Node`: AST unit with `Value`, `Next`, `Children`, `Attributes`, `Flags`, line span, comments, heredoc attachments.
  - `dispatch` map (initialized in `init`): command-to-parser binding.
  - `directives` state: `DirectiveParser`, `escapeToken`, `lineContinuationRegex`.
  - `Parse(io.Reader)`: main orchestration loop with continuation merging and warning generation.
  - Heredoc support: `ParseHeredoc`, `heredocsFromLine`, `Heredoc` struct (`Expand`, `Chomp`, `FileDescriptor`, `Content`).
  - Scanner split: custom `scanLines` preserves line endings.
- **Dependencies:** `command` constants for instruction names; `shell.NewLex` for heredoc token parsing; error location helpers from `errors.go`.
- **Integration role:** Entry point for BuildKit Dockerfile frontend parsing; outputs `Result{AST, EscapeToken, Warnings}` consumed by later frontend/evaluator stages.
- **Risks:** `bufio.Scanner` token-size limit (handled with custom error text but still a hard cap); continuation/empty-line behavior currently warning-only but marked for future error; heredoc termination errors can span large ranges.
- **Study notes:** Parser directives are only recognized before first non-directive parse boundary; `processLine` strips comments from instruction stream, but non-empty comment text is preserved in `PrevComment`.

### `split_command.go`
- **Purpose:** Splits a normalized instruction line into `command`, optional builder `flags` (`--...`), and remaining args.
- **Important symbols/configuration:**
  - `splitCommand`: trims, splits first token, then extracts leading flags from remainder.
  - `extractBuilderFlags`: state machine parsing `--flag` tokens with quote/escape support; stops at first non-flag token.
- **Dependencies:** Uses `reWhitespace` and `directives.escapeToken` from parser package context.
- **Integration role:** Called by `newNodeFromLine` before dispatch; determines `Node.Value` and `Node.Flags`.
- **Risks:** Byte-wise rune handling (`rune(line[pos])`) assumes ASCII-safe behavior for flags; unusual Unicode in flags/args may be parsed imperfectly; malformed quote patterns rely on permissive state transitions rather than strict syntax errors.
- **Study notes:** Returns leftover line unchanged from first non-flag token, so command-specific parsers receive near-original arg text for their own grammar handling.

