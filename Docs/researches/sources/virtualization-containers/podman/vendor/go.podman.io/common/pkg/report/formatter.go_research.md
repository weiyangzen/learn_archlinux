# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/report/formatter.go

Source group: `group-035635-efce20e8a8e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/report/doc.go`
- **Purpose**: Package-level documentation for the `report` helpers used by Podman-style `--format` output handling.
- **Important symbols/config**: Describes `Headers`, `New(...).Parse(...)`, `Execute`, `Flush`, `IsJSON`, `HasTable`, and default template funcs (`join`, `json`, `lower`, `pad`, `split`, `title`, `truncate`, `upper`).
- **Dependencies**: Conceptually tied to Go `text/template`, CLI `--format` strings, and table rendering behavior.
- **Integration role**: Defines expected usage patterns for Podman-internal templates vs user-supplied templates, including header behavior and `table` prefix semantics.
- **Risks**: Examples contain small inconsistencies (`f` vs `t` variables), so docs are directional, not copy-paste safe.
- **Study notes**: Treat this file as behavior contract and intent; validate details against implementation files (`formatter.go`, `template.go`).

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/report/formatter.go`
- **Purpose**: Core runtime formatter that parses template text, decides table rendering, executes templates, and flushes buffered output.
- **Important symbols/config**:
  - `Origin` enum: `OriginUnknown`, `OriginPodman`, `OriginUser`.
  - `Formatter` fields: `RenderHeaders`, `RenderTable`, `template`, `writer`, `flusher`, canonical `text`.
  - `Parse(origin, text)`: normalizes format, enforces range for user templates, handles `table ` prefix, wraps output with `tabwriter` when needed.
  - `Init(...)`: (re)initializes tabwriter params.
  - `Execute`, `Flush`, `Writer`, `New`.
  - `stringsCutPrefix`: local compatibility shim for pre-Go-1.20 environments.
- **Dependencies**: `io`, `text/template`, `text/tabwriter`, `strings`, `maps`, and package-level `DefaultFuncs`, `NormalizeFormat`, `EnforceRange`.
- **Integration role**: Main adapter between CLI `--format` input and rendered report output across Podman commands.
- **Risks**:
  - `Funcs()` builds merged map `m` but calls `f.template.Funcs(funcMap)` instead; defaults are already present from `New`, but this is easy to misread and could be fragile if call order changes.
  - Parse fallback (normalized parse failure -> raw parse) preserves compatibility but can mask input-format quirks.
- **Study notes**: Verify caller order (`New` -> optional `Funcs` -> `Parse` -> `Execute` -> `Flush`) and when `RenderHeaders` is honored by each command.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/report/template.go`
- **Purpose**: Template utility layer: default func map, format normalization, header derivation from structs, table detection, and range enforcement.
- **Important symbols/config**:
  - `DefaultFuncs` with JSON encoder (`SetEscapeHTML(false)`), string transforms, padding/truncation.
  - `NormalizeFormat`: unescapes `\t`/`\n`, converts `table ` formats to tab-separated output, ensures trailing newline.
  - `Headers(object, overrides)`: reflect-based header generation; anonymous embedded structs are recursed; camel-case split then uppercased.
  - `Template` wrapper with `isTable`, `Parse`, `Funcs`, `IsTable`.
  - `EnforceRange` uses regex to auto-wrap missing `{{range .}}...{{end}}`.
  - `HasTable(format)` prefix check.
- **Dependencies**: `bytes`, `encoding/json`, `reflect`, `strings`, `maps`, `text/template`, internal `camelcase`, and delayed regex from `go.podman.io/storage/pkg/regexp`.
- **Integration role**: Shared behavior primitives used by formatter and callers to standardize Podman output semantics.
- **Risks**:
  - `title` maps to deprecated `strings.Title` (explicitly suppressed); locale/casing edge cases remain.
  - `truncateWithLength` slices bytes, not runes; can split multibyte UTF-8.
  - `Headers` assumes struct-like input; misuse can panic via reflection if wrong kind reaches it.
- **Study notes**: For i18n-sensitive output, review `title`/`truncate` behavior; for custom funcs, understand collision/override behavior in `Funcs`.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/report/validate.go`
- **Purpose**: Detects whether a `--format` string is a JSON request.
- **Important symbols/config**:
  - `jsonRegex`: matches `json`, `{{json}}`, `{{ json }}`, and `{{json.}}`-style invalid shorthand; intentionally excludes valid `{{json .}}`.
  - `IsJSON(s string)` wrapper around regex match.
- **Dependencies**: delayed regex from `go.podman.io/storage/pkg/regexp`.
- **Integration role**: Fast pre-check so commands can bypass template rendering and emit JSON directly.
- **Risks**: Pattern is intentionally narrow; non-matching near-variants fall through to template parsing.
- **Study notes**: Confirm command handlers use `IsJSON` before `Parse` for Docker-compat behavior.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/report/writer.go`
- **Purpose**: Thin wrapper around `tabwriter.Writer` with Podman defaults.
- **Important symbols/config**:
  - `Writer` type embedding `*tabwriter.Writer`.
  - `NewWriter(...)`, `NewWriterDefault(...)` (`12,2,2,' ',0` defaults), `Flush()`.
- **Dependencies**: `io`, `text/tabwriter`.
- **Integration role**: Reusable constructor for aligned tabular output when direct formatter use is unnecessary.
- **Risks**: Minimal logic; behavior is mostly delegated to `tabwriter`.
- **Study notes**: Compare default params with `Formatter.Parse`/`Init` paths to ensure consistent table alignment across call sites.

