# Research: sources/virtualization-containers/podman/vendor/github.com/moby/buildkit/frontend/dockerfile/parser/split_command.go

Source group: `group-035326-ca0a17ca1765`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/virtualization-containers/podman/vendor/github.com/moby/buildkit/frontend/dockerfile/parser/directives.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/moby/buildkit/frontend/dockerfile/parser/directives.go)
- **Purpose:** Parses Dockerfile parser directives at file start (`syntax`, `escape`, `check`) and provides syntax detection helpers across multiple input formats.
- **Important symbols/config:** `Directive`, `DirectiveParser` (`line`, `comment`, `seen`, `done`), `validDirectives`, `directiveRegexp`, `DetectSyntax`, `ParseDirective`, `parseDirective`.
- **Behavior details:** Parsing stops permanently after first non-directive-compatible line; duplicate directive keys return an error; locations are tracked as per-line `Range`.
- **Dependencies:** `bufio.Scanner`, `bytes` prefix/splitting, `regexp` (compiled once via `sync.OnceValue`), `encoding/json` for JSON directive fallback, `github.com/pkg/errors`.
- **Integration role:** Feeds directive handling into Dockerfile parsing flow and external syntax negotiation; `escape` directive is later consumed by parser state.
- **Risks:** `ParseAll` does not surface `scanner.Err()`; `DirectiveParser` is stateful and not reusable across unrelated documents without reset; JSON fallback location is coarse (single line baseline).

## [sources/virtualization-containers/podman/vendor/github.com/moby/buildkit/frontend/dockerfile/parser/errors.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/moby/buildkit/frontend/dockerfile/parser/errors.go)
- **Purpose:** Adds source-location metadata to parser errors while preserving wrapped error chains and stack support.
- **Important symbols/config:** `LocationError`, `Range`, `Position`, `WithLocation`, `SetLocation`, `setLocation`, `toRanges`.
- **Behavior details:** `WithLocation` appends locations, `SetLocation` replaces them; existing `LocationError` is mutated in place when found via `errors.As`.
- **Dependencies:** `github.com/pkg/errors` for unwrapping/type checks, `github.com/moby/buildkit/util/stack` to attach stack-enabled wrapper.
- **Integration role:** Used throughout parsing pipeline to map parse failures and warnings to line ranges for downstream UX/diagnostics.
- **Risks:** In-place mutation of shared error objects could be problematic under concurrent reuse; position granularity is mostly line-level (character often unset).

## [sources/virtualization-containers/podman/vendor/github.com/moby/buildkit/frontend/dockerfile/parser/line_parsers.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/moby/buildkit/frontend/dockerfile/parser/line_parsers.go)
- **Purpose:** Implements per-instruction argument parsers that normalize command text into linked-list `Node` AST fragments.
- **Important symbols/config:** `parseWords` FSM (spaces/word/quote), `parseNameVal`, `parseNameOrNameVal`, `parseMaybeJSON`, `parseMaybeJSONToList`, `parseHealthConfig`, JSON errors (`errDockerfileNotStringArray`, `errDockerfileNotJSONArray`).
- **Behavior details:** Supports legacy `ENV key value` and modern `key=value`; strict JSON array mode requires string-only arrays; `HEALTHCHECK` splits type token then parses command in shell/JSON form.
- **Dependencies:** `encoding/json`, `unicode/utf8`, `github.com/pkg/errors`, parser globals (`reWhitespace`, `Node`, `directives`).
- **Integration role:** Bound in `dispatch` table in `parser.go`; this file controls semantic differences between Dockerfile commands.
- **Risks:** Multiple manual FSMs increase edge-case surface (escaping/quotes); some parsing loops are byte-indexed and may be brittle with non-ASCII oddities; fallback behavior can silently treat malformed JSON-like input as plain string (except non-string JSON arrays).

## [sources/virtualization-containers/podman/vendor/github.com/moby/buildkit/frontend/dockerfile/parser/parser.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/moby/buildkit/frontend/dockerfile/parser/parser.go)
- **Purpose:** Core Dockerfile parser: scans input, applies directives/continuations/comments/heredocs, dispatches instruction parsers, and returns AST + warnings + escape token.
- **Important symbols/config:** `Node`, `Result`, `Warning`, `Heredoc`, `directives`, `setEscapeToken`, `Parse`, `newNodeFromLine`, `heredocsFromLine`, `scanLines`.
- **Behavior details:** Supports BOM stripping, parser directives, line continuations with configurable escape token, heredoc capture (`<<` / `<<-`), warning on empty continuation lines, and location-wrapped errors.
- **Dependencies:** Dockerfile command constants (`frontend/dockerfile/command`), shell lexer (`frontend/dockerfile/shell`) for heredoc tokenization, `pkg/errors`, stdlib scanner/regex/io.
- **Integration role:** Central entry point used by BuildKit Dockerfile frontend to produce low-level AST consumed by later semantic/build phases.
- **Risks:** `bufio.Scanner` token-size ceiling can reject very long lines (handled but still a hard limit); heredoc lexing uses fixed `\` escape behavior; comment stripping/continuation handling is intentionally quirky and may surprise callers expecting literal preservation.
- **Study notes:** `Node` is a linked sibling chain + child list hybrid (not a conventional AST); line tracking uses `StartLine`/`EndLine` plus `WithLocation` for diagnostics.

## [sources/virtualization-containers/podman/vendor/github.com/moby/buildkit/frontend/dockerfile/parser/split_command.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/moby/buildkit/frontend/dockerfile/parser/split_command.go)
- **Purpose:** Splits a parsed logical line into instruction, leading builder flags, and remaining argument payload.
- **Important symbols/config:** `splitCommand`, `extractBuilderFlags`; consumes `d.escapeToken` and `reWhitespace`.
- **Behavior details:** Flags must appear first and start with `--`; supports quoted/escaped flag values; returns early when non-flag token appears; `--` sentinel stops flag parsing.
- **Dependencies:** `strings`, `unicode`, parser state (`directives`).
- **Integration role:** First-stage normalization before per-command dispatch in `newNodeFromLine`.
- **Risks:** Parser iterates by byte index and assumes single-byte escape token/ASCII-like flag syntax; malformed quoting can shift parsing outcomes for flags vs args.
- **Study notes:** This module is intentionally narrow: it does not validate flag semantics, only token boundaries.

