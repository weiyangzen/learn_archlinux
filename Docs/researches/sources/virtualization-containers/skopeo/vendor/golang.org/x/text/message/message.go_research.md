# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/text/message/message.go

Source group: `group-037670-d6b947440cc2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/message/catalog.go`
- **Purpose**: Defines package-level catalog helpers and default catalog wiring used by `message.Printer` translation lookup and registration.
- **Important symbols/configuration**:
  - `DefaultCatalog catalog.Catalog`: exported indirection used by printers/options.
  - `defaultCatalog = catalog.NewBuilder()`: mutable builder backing the default.
  - `MatchLanguage(preferred ...string)`: matches preferred language tags against `DefaultCatalog` matcher.
  - `SetString`, `Set`: convenience APIs to register translations in `defaultCatalog`.
- **Dependencies**:
  - `golang.org/x/text/language` for matching and tags.
  - `golang.org/x/text/message/catalog` for catalog interfaces/messages/builders.
- **Integration role**: Global bootstrap point; `NewPrinter` defaults to this catalog unless overridden via `Catalog(...)` option.
- **Risks**:
  - Global mutable state (`defaultCatalog`) can cause cross-package/process-level coupling.
  - `MatchLanguage` uses `DefaultCatalog`, not directly `defaultCatalog`; if swapped, behavior changes.
- **Study notes**:
  - Distinguish interface handle (`DefaultCatalog`) from builder instance (`defaultCatalog`) to understand override/extension behavior.

---

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/message/doc.go`
- **Purpose**: Package documentation describing localized formatting semantics, translation workflow, and API usage model.
- **Important symbols/configuration**:
  - `message.NewPrinter`, `MatchLanguage`, `Key`, `%m` verb, `Set`/`SetString`.
  - Notes on formatter behavior differences vs `fmt` (`#` fallback, localized numeric verbs).
- **Dependencies**:
  - Conceptual references to `fmt`, `gotext`, `message/catalog`, plural/gender feature packages.
- **Integration role**: Contract/spec for how callers should use the package and translation pipeline.
- **Risks**:
  - Docs mention planned features and workflow steps that may be partially implemented; consumers should verify runtime behavior.
- **Study notes**:
  - `%m` and `Key(id,fallback)` are central to decoupling translation keys from display text.

---

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/message/format.go`
- **Purpose**: Low-level, mostly `fmt`-like formatting primitives (padding, integer/float/string/quote/unicode encoding) used by higher-level printer logic.
- **Important symbols/configuration**:
  - `formatInfo` embeds `internal/format.Parser` and owns output buffer + scratch `intbuf`.
  - Core helpers: `pad`, `padString`, `truncate`, `fmt_integer`, `fmt_float`, `fmt_unicode`, `fmt_sbx`, `fmt_q`, `fmt_c`, `fmt_qc`.
  - Digit tables: `ldigits`, `udigits`; signedness constants.
- **Dependencies**:
  - `bytes`, `strconv`, `unicode/utf8`.
  - `golang.org/x/text/internal/format` parser/state model.
- **Integration role**: Mechanical formatter backend invoked by `printer` methods in `print.go`; handles verb/flag/width/precision mechanics.
- **Risks**:
  - Manual buffer/index arithmetic is correctness-sensitive.
  - Some TODOs note efficiency gaps (byte-by-byte padding).
  - Behavior intentionally diverges in localized stack when upper layers bypass these paths.
- **Study notes**:
  - Good file to trace exact formatting edge cases (`NaN`, sharp mode, precision-zero integer) independent of localization layer.

---

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/message/message.go`
- **Purpose**: Public API surface for localized printing (`Printer`) plus message lookup bridge (`Reference`, `Key`, `lookupAndFormat`).
- **Important symbols/configuration**:
  - `Printer` fields: `tag`, decimal/scientific `number.Formatter`s, `cat catalog.Catalog`.
  - `Option` pattern with `Catalog(...)`.
  - Print-family methods: `Sprint/Fprint/Print`, `Sprintln/Fprintln/Println`, `Sprintf/Fprintf/Printf`.
  - `lookupAndFormat`: translation lookup for `string`/`key`; fallback rendering rules.
  - `Reference` type and `Key(id,fallback)`.
- **Dependencies**:
  - `io`, `os`.
  - Side-effect import `_ "golang.org/x/text/feature/plural"` to register plural features for catalogs.
  - `internal/number`, `language`, `message/catalog`.
- **Integration role**: User-facing entry point tying language, catalog context execution, and formatter engine together.
- **Risks**:
  - `lookupAndFormat` panics on non-`Reference` key type misuse.
  - Output methods writing to `os.Stdout` can be undesirable in library contexts if accidentally used.
- **Study notes**:
  - Fallback logic checks both key ID and fallback key for `key` references; this affects catalog design and extraction strategy.

---

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/message/print.go`
- **Purpose**: Stateful print engine implementing format execution, reflection-based argument handling, interface-method dispatch, and localized numeric formatting behavior.
- **Important symbols/configuration**:
  - `printer` struct embeds `Printer`, holds `catalog.Context`, output buffer, current arg/value, `formatInfo`, panic/error guards.
  - Pooling via `printerPool`, lifecycle via `newPrinter`/`free`.
  - Interface hooks: supports `internal/format.Formatter`, `fmt.Formatter`, `fmt.GoStringer`, `error`, `fmt.Stringer`.
  - Core execution: `doPrintf`, `doPrint`, `doPrintln`; status handling from parser (`BadWidth`, `MissingArg`, etc.).
  - Localized numeric paths: `fmtDecimalInt`, `fmtDecimalFloat`, `fmtVariableFloat`, `fmtScientific` using `internal/number`.
  - Reflection fallback: `printArg`/`printValue` for maps/structs/slices/pointers/etc.
  - `%m` handling in `fmtString`: per-string translation lookup via catalog context.
- **Dependencies**:
  - Stdlib: `bytes`, `fmt`, `math`, `reflect`, `sync`, `unicode/utf8`.
  - x/text internals: `internal/format`, `internal/number`, `language`, `message/catalog`.
- **Integration role**: Operational core called by `Printer` API methods and catalog message renderers; combines translation + formatting + locale-specific number rendering.
- **Risks**:
  - Reflection/map iteration order is unspecified; output for maps is non-deterministic.
  - Complex control flow around panic recovery and interface dispatch can mask formatter panics into formatted `%!` errors.
  - Divergence from stdlib `fmt` is intentional (extra-arg checks, localization paths), but can surprise callers.
- **Study notes**:
  - To understand observable behavior, follow call chain: `Printer.Printf` -> `lookupAndFormat` -> `catalog.Context.Execute`/`Render` -> `doPrintf` -> `format.Parser` statuses.
  - `Sharp`/`SharpV`/localized-number branches are key decision points for fmt-compat vs locale-aware output.

