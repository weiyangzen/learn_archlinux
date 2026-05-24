# Research: sources/virtualization-containers/buildah/vendor/github.com/openshift/imagebuilder/dockerfile/parser/split_command.go

Source group: `group-027811-94727cf524f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/openshift/imagebuilder/dockerfile/parser/line_parsers.go`

- **Purpose**: Implements argument-level parsers for Dockerfile instructions and converts raw instruction payloads into linked `Node` chains (plus parse attributes like `json`).
- **Important symbols/config**:
  - `parseWords`: state-machine tokenizer honoring directive escape token and quote context.
  - `parseNameVal` / `parseNameOrNameVal`: handles `ENV`/`LABEL` and `ARG`-style forms (`key value`, `key=value`, bare names).
  - `parseJSON`, `parseMaybeJSON`, `parseMaybeJSONToList`: JSON-array detection + fallback parsing.
  - `parseHealthConfig`: special `HEALTHCHECK` parser (`type` + command payload).
  - `NodeFromLabels`: deterministic label injection (`sort.Strings`) and single-quoted values to avoid env expansion.
  - `errDockerfileNotStringArray`: enforces Dockerfile JSON arrays as string-only.
- **Dependencies**:
  - Internal parser types: `Node`, `Directive`, `newNodeFromLine`, `tokenWhitespace`.
  - External: `github.com/openshift/imagebuilder/dockerfile/command`, stdlib `encoding/json`, `unicode/utf8`, `sort`, `strings`.
- **Integration role**: Used by `parser.go` dispatch table as per-instruction handlers (`ADD`, `RUN`, `ENV`, etc.); this file is the core normalization layer between `splitCommand` and AST assembly.
- **Risks/edge cases**:
  - Mixed quoting/escaping is subtle; behavior depends on `Directive.escapeToken`.
  - `parseMaybeJSON` swallows non-JSON parsing errors (except non-string array) and treats input as plain string, which is permissive by design.
  - `parseStringsWhitespaceDelimited` relies on trimming a trailing empty node from regexp split behavior.
  - Old/new `ENV`/`LABEL` syntax compatibility can hide malformed intent when first token lacks `=`.
- **Study notes**:
  - Read together with dispatch map in `parser.go` to understand instruction semantics.
  - Compare `parseWords` vs `extractBuilderFlags` tokenizer differences (rune-aware vs byte-wise in other file).
  - `Node` chains represent argument lists via `Next`, not slices; traversal assumptions matter downstream.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/openshift/imagebuilder/dockerfile/parser/parser.go`

- **Purpose**: Main Dockerfile parser pipeline: directive handling, line continuation processing, AST construction, heredoc capture, and parse warnings/result packaging.
- **Important symbols/config**:
  - `Node`: AST element with `Value`, `Next`, `Children`, `Heredocs`, `Attributes`, `Flags`, source line span.
  - `Directive`: parser state (`escapeToken`, `platformToken`, continuation regex, directive seen flags).
  - `dispatch` (initialized in `init`): command -> line parser function mapping.
  - Parser directive regexes: `tokenEscapeCommand`, `tokenPlatformCommand`, `tokenComment`.
  - `DefaultEscapeToken` (`\`) and `defaultPlatformToken` (`runtime.GOOS`).
  - `Parse`: scanner loop with BOM stripping, continuation folding, empty-continuation warnings, heredoc body extraction, line metadata.
- **Dependencies**:
  - Internal: line parsers (`parseMaybeJSON`, `parseEnv`, etc.), `splitCommand`, `internal.EnvironmentSlice`.
  - External:
    - BuildKit parser/shell for heredoc token parsing (`buildkitparser`, `buildkitshell`).
    - Podman storage helpers (`sRegexp`, `system.LCOWSupported`).
    - stdlib scanner/regex/unicode/bytes.
- **Integration role**: Entry-point used by higher-level imagebuilder/buildah logic to convert Dockerfile text into structured AST + parser metadata (`EscapeToken`, `Platform`, warnings).
- **Risks/edge cases**:
  - `bufio.Scanner` token size increased to 2MB; still a hard ceiling for pathological lines.
  - `processLine` strips comments before command parsing; inline `#` handling follows current regex behavior.
  - Parser directives only valid at top before normal processing; repeated directives error.
  - Platform directive acceptance depends on `LCOWSupported()`, making behavior platform/runtime-conditional.
  - Heredoc termination errors are hard failures (`unterminated heredoc`).
- **Study notes**:
  - `canContainHeredoc` disables heredoc parsing for JSON-form instructions via `Attributes["json"]`.
  - `AddChild` propagates file line span; useful for diagnostics and tooling.
  - Warning policy signals future stricter behavior for empty continuation lines.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/openshift/imagebuilder/dockerfile/parser/split_command.go`

- **Purpose**: Splits one Dockerfile instruction line into normalized command, optional builder flags, and remaining argument string.
- **Important symbols/config**:
  - `splitCommand`: trims, lowercases command, delegates tail parsing to `extractBuilderFlags`.
  - `extractBuilderFlags`: small tokenizer that consumes leading `--flag...` words (with quote/escape support) until first non-flag token or `--` sentinel.
- **Dependencies**:
  - Internal: `tokenWhitespace` regex from parser package.
  - External: stdlib `strings`, `unicode`.
- **Integration role**: Called by `newNodeFromLine` (in `parser.go`) before dispatching args to per-command line parsers; also captures flags into `Node.Flags`.
- **Risks/edge cases**:
  - Uses byte indexing (`rune(line[pos])`) rather than UTF-8 rune decoding; multi-byte characters in flags/args may be handled inconsistently.
  - Backslash escape handling is generic and not directive-driven (unlike `parseWords`), so semantics differ between flag parsing and arg parsing.
  - Returns remaining substring from first non-flag token directly; malformed/partial quoting in flags can alter split boundary.
- **Study notes**:
  - Behavior is intentionally front-loaded: only parses *leading* builder flags, not flags later in arg stream.
  - Useful to trace with `FROM --platform=...` and `RUN --mount=...` examples to validate exact flag/arg separation.

