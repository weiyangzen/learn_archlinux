# Research: sources/virtualization-containers/podman/vendor/github.com/openshift/imagebuilder/dockerfile/parser/split_command.go

Source group: `group-035439-77e08c6e00d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/openshift/imagebuilder/dockerfile/parser/line_parsers.go`

- **Purpose**: Implements per-instruction argument parsers used by Dockerfile AST construction. Each function parses the argument portion of one instruction and returns linked `Node` chains plus optional parse attributes.
- **Important symbols/config**:
  - `parseWords`: core tokenizer with quote/escape handling using current `Directive.escapeToken`.
  - `parseNameVal`: supports legacy `KEY name value` and modern `KEY name=value`.
  - `parseJSON` / `parseMaybeJSON` / `parseMaybeJSONToList`: distinguish JSON-array form (`["cmd","arg"]`) vs shell/whitespace form.
  - `parseHealthConfig`: special-case `HEALTHCHECK` first token (`CMD`/`NONE`) + command payload.
  - `NodeFromLabels`: deterministic label node creation by sorting keys; wraps label values in single quotes to avoid env expansion.
  - `errDockerfileNotStringArray`: enforces Dockerfile JSON array values must be strings.
- **Dependencies**:
  - Internal parser types: `Node`, `Directive`, `newNodeFromLine`, `tokenWhitespace`.
  - External: `github.com/openshift/imagebuilder/dockerfile/command`, stdlib `encoding/json`, `unicode/utf8`, etc.
- **Integration role**: Called indirectly through dispatch map in `parser.go`; outputs feed directly into top-level AST nodes (`Node.Next`) and flags like `Attributes["json"]`.
- **Risks/edge cases**:
  - Mixed/invalid `name=value` formats fail fast (`parseNameVal` strictness after first token style decision).
  - `parseWords` is rune-aware, but some sibling parsers (elsewhere) are byte-oriented; behavior may differ on non-ASCII.
  - `parseMaybeJSON` silently falls back to raw string on most JSON parse failures except non-string-array case.
  - `parseStringsWhitespaceDelimited` relies on regexp split behavior and manually trims trailing empty node.
- **Study notes**:
  - Follow `parseMaybeJSON*` paths for `RUN/CMD/ENTRYPOINT/SHELL` semantics.
  - Compare `ARG` handling (`parseNameOrNameVal`) vs `ENV/LABEL` (`parseNameVal`) for subtle syntax differences.
  - `NodeFromLabels` is a key injection path for programmatically added labels.

---

### `sources/virtualization-containers/podman/vendor/github.com/openshift/imagebuilder/dockerfile/parser/parser.go`

- **Purpose**: Main Dockerfile parser orchestration: scanner loop, parser-directive handling, line continuations, heredoc extraction, AST assembly, and warning collection.
- **Important symbols/config**:
  - `Node`: AST element with linked-list `Next`, hierarchical `Children`, `Attributes`, heredoc attachments, and source line span (`StartLine`/`EndLine`).
  - `Directive`: mutable parse state (`escapeToken`, `platformToken`, continuation regex, directive gating flags).
  - `dispatch` map in `init()`: instruction -> specific line parser function from `line_parsers.go`.
  - Directive regexes: `tokenEscapeCommand`, `tokenPlatformCommand`, `tokenComment`.
  - `Parse`: central state machine handling BOM stripping, continuation joining, empty continuation warnings, heredoc body reads.
- **Dependencies**:
  - BuildKit parser/shell packages for heredoc token recognition (`buildkitparser.ParseHeredoc`, `buildkitshell.NewLex`).
  - Podman storage/system helpers (`sRegexp.Delayed`, `system.LCOWSupported`).
  - Internal env adapter: `internal.EnvironmentSlice`.
  - Command constants from `github.com/openshift/imagebuilder/dockerfile/command`.
- **Integration role**:
  - Entry point for downstream imagebuilder/podman Dockerfile interpretation.
  - Produces `Result` (`AST`, effective escape/platform tokens, warnings) consumed by later evaluation/build stages.
  - Enforces parser-directive placement/uniqueness before normal instructions.
- **Risks/edge cases**:
  - Parser directives stop being recognized once non-directive content appears (`processingComplete`), which may surprise malformed files.
  - Platform directive acceptance is gated by `LCOWSupported`; behavior differs by runtime environment.
  - Continuation handling strips comments and optionally leading whitespace; deprecated behavior note indicates potential future breakage.
  - Scanner max token set to 2MB; larger logical lines can still fail.
  - Heredoc termination is strict; unterminated docs hard-fail parse.
- **Study notes**:
  - `canContainHeredoc()` + `Attributes["json"]` interaction is important: JSON-form commands disable heredoc parsing.
  - `AddChild` updates root line spans incrementally; useful for diagnostics mapping.
  - Warning path for empty continuation lines already signals upcoming future error semantics.

---

### `sources/virtualization-containers/podman/vendor/github.com/openshift/imagebuilder/dockerfile/parser/split_command.go`

- **Purpose**: Splits a normalized Dockerfile instruction line into `(command, builder flags, remaining args)` before dispatch.
- **Important symbols/config**:
  - `splitCommand`: trims line, lowercases instruction token, extracts optional leading builder flags.
  - `extractBuilderFlags`: finite-state scanner for `--flag` tokens with quote and backslash support; stops at first non-flag token or standalone `--`.
- **Dependencies**:
  - Reuses package-level `tokenWhitespace` regex from parser package.
  - Uses stdlib `strings` and `unicode`.
- **Integration role**:
  - Called by `newNodeFromLine` (`parser.go`); its outputs determine dispatch key, `Node.Flags`, and argument string passed to line parsers.
- **Risks/edge cases**:
  - Byte-wise iteration (`rune(line[pos])`) is not UTF-8 rune-decoding; multibyte characters in flags/args may parse incorrectly.
  - Escaping logic is simple and shell-like but not a full shell parser; complex quoting can diverge from user expectation.
  - Lowercasing command token is intentional for case-insensitive dispatch but loses original command case (preserved separately in `Original` upstream).
- **Study notes**:
  - Builder flags are only parsed at the beginning of arg segment; once a non-flag token is seen, rest is untouched.
  - Standalone `--` acts as delimiter and terminates flag parsing.

