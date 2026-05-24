# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/parser/split_command.go

Source group: `group-033583-c049699b1d27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/parser/directives.go`

- **Purpose**: Parses Dockerfile parser directives at file start (e.g., `#syntax=...`, `#escape=...`, `#check=...`) and provides syntax detection helpers with multi-format fallback.
- **Important symbols/config**:
  - `DirectiveParser` tracks state: current `line`, `seen` directives, `done` cutoff, customizable `comment` prefix.
  - `validDirectives` whitelists only `syntax`, `escape`, `check`.
  - `directiveRegexp` (cached via `sync.OnceValue`) enforces `key = value` shape.
  - `DetectSyntax` / `ParseDirective` / `parseDirective` support `#`, optional `//`, JSON object, BOM removal, shebang skip.
- **Dependencies**: `bufio`, `bytes`, `encoding/json`, `regexp`, `unicode`, `github.com/pkg/errors`, plus local `Range`/`Position` types.
- **Integration role**: Feeds parser configuration (`escape`) and frontend resolution (`syntax`) before normal instruction parsing begins.
- **Risks/edge cases**:
  - Parsing stops at first non-directive/non-comment line (`done=true`), so misplaced directives are ignored.
  - Duplicate directive key returns hard error.
  - `detectDirectiveFromParser` ignores parser errors from `ParseAll` (`directives, _ := ...`), potentially masking malformed duplicates.
  - JSON directive location is coarse (single line marker).
- **Study notes**: Understand this as a strict “header parser” with fallback formats mainly for syntax detection interoperability.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/parser/errors.go`

- **Purpose**: Adds source location metadata to parser errors and supports layering multiple locations.
- **Important symbols/config**:
  - `LocationError` wraps `error` plus `Locations [][]Range`.
  - `Range` and `Position` define line/character spans.
  - `WithLocation` appends location, `SetLocation` replaces, `withLocation` convenience helper.
  - `toRanges(start,end)` expands line interval into per-line ranges.
- **Dependencies**: `github.com/pkg/errors` (`errors.As`), `github.com/moby/buildkit/util/stack` (`stack.Enable`).
- **Integration role**: Central error annotation mechanism used across parse flow for actionable diagnostics.
- **Risks/edge cases**:
  - Most callsites only set line numbers, leaving `Character` zeroed.
  - Multi-location semantics (`[][]Range`) require downstream consumers to interpret stacked contexts correctly.
- **Study notes**: Key pattern is “wrap once, then mutate locations in place if already wrapped.”

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/parser/line_parsers.go`

- **Purpose**: Command-argument parsers that transform instruction payload text into `Node` linked structures and parser attributes.
- **Important symbols/config**:
  - Core tokenizers/parsers: `parseWords`, `parseNameVal`, `parseJSON`, `parseMaybeJSON`, `parseMaybeJSONToList`, `parseHealthConfig`.
  - JSON-mode marker: returned attrs map includes `{"json": true}`.
  - Errors: `errDockerfileNotJSONArray`, `errDockerfileNotStringArray`.
  - Utility constructors: `newKeyValueNode`, `appendKeyValueNode`.
- **Dependencies**: `encoding/json`, `strings`, `unicode`, `utf8`, `github.com/pkg/errors`, and shared parser state (`directives.escapeToken`, `reWhitespace`, `Node`).
- **Integration role**: Used by `dispatch` in `parser.go`; each Dockerfile command gets specific argument parsing semantics.
- **Risks/edge cases**:
  - `extract` behavior depends on custom escape token semantics; quoting/escaping is nuanced.
  - `parseNameVal` supports legacy `KEY name value` and modern `KEY name=value...`; mixed malformed words hard-fail.
  - `parseMaybeJSON*` silently falls back for non-JSON inputs, except non-string JSON arrays which error.
  - `parseStringsWhitespaceDelimited` contains intentional tail-node workaround; fragile if refactored carelessly.
- **Study notes**: This file is the grammar core for instruction arguments; changes here directly alter AST shape and downstream build behavior.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/parser/parser.go`

- **Purpose**: Main Dockerfile parser: scans input, applies directives/continuations/comments/heredocs, builds AST, and emits warnings/errors with locations.
- **Important symbols/config**:
  - `Node` AST model (`Value`, `Next`, `Children`, `Attributes`, `Flags`, line spans, heredocs, comments).
  - `directives` state: embedded `DirectiveParser`, `escapeToken`, continuation regex via `setEscapeToken`.
  - Global regex/state: `reWhitespace`, `reHeredoc`, `reLeadingTabs`, heredoc-allowed directive maps.
  - `dispatch` table (initialized in `init`) maps commands to line parsers.
  - `Parse` loop handles BOM, directive stripping, continuation folding, warnings for empty continuation lines, heredoc body capture, and root assembly.
  - `Result` bundles `AST`, effective `EscapeToken`, `Warnings`.
- **Dependencies**: stdlib scan/regex/string/io packages; internal `command` constants and `shell` lexer; `pkg/errors`.
- **Integration role**: Entry point consumed by Dockerfile frontend to convert source text into low-level AST for later semantic/build stages.
- **Risks/edge cases**:
  - Scanner token-size limit surfaced as explicit error (`bufio.MaxScanTokenSize-1`).
  - Comment/directive interaction is subtle (directive comments removed from `PrevComment`).
  - Heredoc parsing depends on shell lexing quote parity to decide variable expansion.
  - Empty continuation lines currently warning-only but flagged as future error.
  - If no instructions parsed, returns `"file with no instructions"`.
- **Study notes**: For behavior debugging, trace sequence: `processLine` → continuation folding → `newNodeFromLine` → heredoc attachment → `root.AddChild`.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/parser/split_command.go`

- **Purpose**: Splits a raw instruction line into command, builder flags, and remaining args.
- **Important symbols/config**:
  - `splitCommand` trims line, separates first token (`cmd`), then delegates to `extractBuilderFlags`.
  - `extractBuilderFlags` recognizes only leading `--...` words as flags; stops when non-flag token or standalone `--` delimiter encountered.
  - Honors parser-configured escape token and quoted segments.
- **Dependencies**: `strings`, `unicode`, shared `reWhitespace`, `directives.escapeToken`.
- **Integration role**: Front gate before per-command dispatch; ensures flags are isolated and passed through `Node.Flags`.
- **Risks/edge cases**:
  - Byte-wise rune handling (`rune(line[pos])`) is ASCII-oriented; multibyte behavior may be imperfect.
  - Quote/escape state machine is custom and may diverge from shell edge semantics.
  - Returning remainder exactly from first non-flag token means malformed flag syntax may be treated as args, not error.
- **Study notes**: This parser is intentionally permissive after the initial flag scan; strict argument validation is deferred to command-specific parsers.

