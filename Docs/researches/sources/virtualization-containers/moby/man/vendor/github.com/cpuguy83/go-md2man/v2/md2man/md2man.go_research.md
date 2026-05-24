# Research: sources/virtualization-containers/moby/man/vendor/github.com/cpuguy83/go-md2man/v2/md2man/md2man.go

Source group: `group-032784-bdddc9dfff3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/man/vendor/github.com/cpuguy83/go-md2man/v2/md2man/debug.go`
- **Purpose**: Optional AST/render trace layer for `blackfriday` rendering, mainly for diagnosing Markdown→roff conversion behavior.
- **Important symbols/configuration**:
  - `fmtListFlags(flags)` maps `blackfriday.ListType` bitflags to readable names and reports unknown bits.
  - `debugDecorator` wraps any `blackfriday.Renderer`.
  - `RenderNode(...)` logs enter/exit (`+`/`-`), node depth, node info, list flags, and emitted output chunk (`>> "..."`) to `stderr`.
  - `depth(node)` computes indentation depth from parent chain.
- **Dependencies**: `github.com/russross/blackfriday/v2`, `io`, `os`, `fmt`, `strings`.
- **Integration role**: Activated by `MD2MAN_DEBUG` in `md2man.go`; otherwise normal renderer path is unchanged.
- **Risks**:
  - Debug logging may leak document content to `stderr`.
  - Logging overhead can be large for big docs.
- **Study notes**:
  - Useful to inspect list flag combinations and exact roff fragments emitted per node.
  - Good entrypoint when investigating formatting regressions.

### `sources/virtualization-containers/moby/man/vendor/github.com/cpuguy83/go-md2man/v2/md2man/md2man.go`
- **Purpose**: Public entrypoint that converts Markdown bytes to roff/man output.
- **Important symbols/configuration**:
  - `Render(doc []byte) []byte`:
    - Instantiates `NewRoffRenderer()`.
    - Wraps renderer with `debugDecorator` if `MD2MAN_DEBUG` parses true.
    - Calls `blackfriday.Run` with renderer + renderer-provided extensions.
- **Dependencies**: `blackfriday/v2`, env var parsing via `os.Getenv` + `strconv.ParseBool`.
- **Integration role**: Thin orchestration layer used by callers; central switch for debug mode and parser extension set.
- **Risks**:
  - Debug behavior is environment-driven and process-global.
  - Invalid `MD2MAN_DEBUG` values silently evaluate as false (parse error ignored).
- **Study notes**:
  - Extension behavior is entirely delegated to `roffRenderer.GetExtensions()` in `roff.go`.

### `sources/virtualization-containers/moby/man/vendor/github.com/cpuguy83/go-md2man/v2/md2man/roff.go`
- **Purpose**: Core Markdown AST to roff renderer implementation (`blackfriday.Renderer`).
- **Important symbols/configuration**:
  - `roffRenderer` state: `listCounters`, `firstHeader`, `listDepth`.
  - `GetExtensions()` enables: `NoIntraEmphasis`, `Tables`, `FencedCode`, `SpaceHeadings`, `Footnotes`, `Titleblock`, `DefinitionLists`.
  - `RenderHeader()`:
    - Emits table preprocessor marker (`'\" t`) if any table exists.
    - Emits `.nh` (disable hyphenation).
  - `RenderNode()` handles node-type-specific roff emission (text, paragraph, heading, list/item, code, table, links, etc.).
  - NAME-section special case rewrites `" - "` to escaped `\ -` form for `whatis`/`lexgrog` compatibility.
  - Helpers:
    - `handleHeading`, `handleList`, `handleItem`, `handleTable`, `handleTableCell`.
    - `escapeSpecialChars` / `escapeSpecialCharsLine`.
    - `countColumns`, `nodeLiteralSize`, `bytesCut` (Go 1.17 compatibility shim).
- **Dependencies**: `blackfriday/v2`, `bytes`, `bufio`, `strings`, `fmt`, `io`, `os`.
- **Integration role**: Main rendering engine used by `Render()`; defines emitted man-page macros and markdown feature support.
- **Risks**:
  - Many writes ignore errors (`//nolint:errcheck`), so partial-output failures may be silent.
  - `escapeSpecialChars` panics on scanner error.
  - `escapeSpecialCharsLine` adds `\\&` check inside loop; for lines starting with `.` or `'`, prefix can be emitted multiple times when loop iterates more than once.
  - `nodeLiteralSize` walks first-child chain, not sibling traversal; may undercount complex table cell content.
  - Link handling reads `node.FirstChild.Literal` directly; depends on parser invariants.
  - Unknown/unsupported nodes are only warned to `stderr`, not surfaced as hard failures.
- **Study notes**:
  - Verify list behavior around nested/definition lists (`.IP`, `.TP`, `.RS/.RE`) with focused fixtures.
  - Table formatting relies on first encountered row for column count; test irregular tables.
  - NAME section logic is standards-sensitive and worth preserving in refactors.

