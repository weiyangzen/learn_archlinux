# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/common/pkg/report/formatter.go

Source group: `group-037467-3aeaf635965a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/common/pkg/report/doc.go`
- **Purpose:** Package-level documentation for `report`; explains intended usage patterns for formatting CLI output, headers, table mode, JSON detection, and template helper functions.
- **Important symbols/configuration:** Describes `Headers`, `New(...).Parse(...)`, `OriginPodman` vs `OriginUser`, `RenderHeaders`, `IsJSON`, `HasTable`, and overridable `Funcs`.
- **Dependencies:** Conceptually tied to Go `text/template` behavior and CLI `--format` workflows.
- **Integration role:** Serves as contract/examples for Podman/Skopeo command code integrating reporting output.
- **Risks:** Examples include minor inconsistencies (`t.Execute` vs `f.Execute`) and rely on consumers handling errors correctly.
- **Study notes:** Treat this as behavioral spec; verify real behavior against implementation in `formatter.go`/`template.go` when edge cases matter.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/common/pkg/report/formatter.go`
- **Purpose:** Core runtime formatter: parse user/podman templates, configure table writer behavior, execute templates, and flush output.
- **Important symbols/configuration:**
  - `Origin` enum (`OriginUnknown`, `OriginPodman`, `OriginUser`) controls parse and rendering behavior.
  - `Formatter` fields: `RenderHeaders`, `RenderTable`, `flusher`, `template`, `writer`, `text`.
  - `Parse(...)`: normalizes format text, applies `table`/range handling, sets `tabwriter` for Podman or table mode, retries parse with raw text on failure.
  - `Funcs(...)`: intended to merge defaults + custom funcs (creates merged map but currently applies only `funcMap` to template).
  - `Init(...)`: resets/wraps `tabwriter` with `StripEscape`.
- **Dependencies:** `io`, `strings`, `text/template`, `text/tabwriter`, `maps`, plus internal helpers (`NormalizeFormat`, `EnforceRange`, `DefaultFuncs`).
- **Integration role:** Main API path used by command handlers (`New` -> `Parse` -> conditional header `Execute` -> data `Execute` -> `Flush`).
- **Risks:**
  - `Funcs(...)` builds merged map `m` but does not use it; behavior may differ from comment intent.
  - Backward-compat newline replacement can alter templates like `{{printf "\n"}}`.
  - `stringsCutPrefix` is compatibility shim pending Go version bump; future cleanup needed.
- **Study notes:** Focus on `Parse` branch logic and fallback parse path; this determines most observable CLI formatting quirks.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/common/pkg/report/template.go`
- **Purpose:** Template utilities and helpers: default func map, format normalization, header derivation via reflection, table detection, and range enforcement.
- **Important symbols/configuration:**
  - `Template` wrapper adds `isTable`.
  - `DefaultFuncs`: `join`, `json`, `lower`, `pad`, `split`, `title`, `truncate`, `upper`.
  - `NormalizeFormat`: handles escaped `\t`/`\n`, special `"table "` processing, guarantees trailing newline.
  - `Headers(...)`: builds uppercase headers from struct field names (camel-case split), supports anonymous embedded struct recursion and overrides.
  - `EnforceRange(...)`: wraps format in `{{range .}}...{{end -}}` unless already ranged (`rangeRegex`).
  - `HasTable(...)`: simple `"table "` prefix check.
- **Dependencies:** `bytes`, `encoding/json`, `reflect`, `strings`, `text/template`, `maps`; internal `camelcase`; delayed regex from `go.podman.io/storage/pkg/regexp`.
- **Integration role:** Shared normalization and helper logic used by formatter path and consumers needing direct template operations.
- **Risks:**
  - Uses deprecated `strings.Title` (kept with `//nolint:staticcheck`).
  - `truncateWithLength` slices by bytes, not runes (multi-byte UTF-8 truncation risk).
  - `Headers` assumes struct-like input; misuse can panic via reflection (`NumField` on non-struct).
- **Study notes:** `Headers` behavior with embedded structs and overrides is key for stable table columns across commands.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/common/pkg/report/validate.go`
- **Purpose:** Detect whether a `--format` value requests JSON mode outside normal template execution.
- **Important symbols/configuration:**
  - `jsonRegex`: matches `json` and malformed template-like forms such as `{{json}}`/`{{json.}}`; intentionally does **not** match valid `{{json .}}`.
  - `IsJSON(string) bool`: regex-based predicate.
- **Dependencies:** delayed regex helper from `go.podman.io/storage/pkg/regexp`.
- **Integration role:** Early branching helper so callers can run dedicated JSON output paths.
- **Risks:** Strict regex may miss atypical but user-intended variants; behavior is intentionally compatibility-driven.
- **Study notes:** Understand this as a pre-parse heuristic, not full template validation.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/common/pkg/report/writer.go`
- **Purpose:** Thin wrapper over `text/tabwriter` with Podman-oriented defaults and error-compatible constructor signatures.
- **Important symbols/configuration:**
  - `Writer` embeds `*tabwriter.Writer`.
  - `NewWriter(...)` generic initializer.
  - `NewWriterDefault(...)` fixed defaults: `minwidth=12`, `tabwidth=2`, `padding=2`, `padchar=' '`, `flags=0`.
  - `Flush()` passthrough.
- **Dependencies:** `io`, `text/tabwriter`.
- **Integration role:** Reusable output writer primitive; complements `Formatter` table rendering behavior.
- **Risks:** Minimal logic; primary risk is inconsistent defaults if other paths instantiate `tabwriter` directly with different params.
- **Study notes:** Compare these defaults with `Formatter.Parse`/`Init` behavior to ensure consistent column alignment across call sites.

