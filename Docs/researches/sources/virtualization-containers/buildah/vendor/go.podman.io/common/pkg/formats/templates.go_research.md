# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/formats/templates.go

Source group: `group-027916-61b9732d3390`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/formats/formats.go`

- **Purpose**
  - Provides output-format adapters (`json`, `yaml`, Go templates, tabular templates) behind a small `Writer` interface (`Out() error`), likely for CLI command results.

- **Important symbols / configuration**
  - `Writer`: common output contract.
  - `JSONString`, `IDString`: shared constants for format/template selection and default ID template.
  - `JSONStructArray`, `JSONStruct`: JSON output wrappers.
  - `StdoutTemplateArray`, `StdoutTemplate`: template-based output wrappers.
  - `YAMLStruct`: YAML output wrapper.
  - `setJSONFormatEncoder(isTerminal, w)`: enables pretty indent; disables HTML escaping only for terminal output.
  - `humanNewLine()`: appends newline only when stdout is a TTY.

- **Dependencies**
  - Stdlib: `encoding/json`, `text/template`, `text/tabwriter`, `bytes`, `strings`, `fmt`, `io`, `os`.
  - External: `golang.org/x/term` (TTY detection), `sigs.k8s.io/yaml` (YAML marshal).
  - Internal coupling: relies on `basicFunctions` and `headerFunctions` from `templates.go`.

- **Integration role**
  - Sits at the final rendering boundary for command data structures; converts already-collected objects into user-facing stdout formats.
  - Table mode (`template` starting with `"table"`) uses `tabwriter` and separate header template execution against `Fields`.

- **Risks / edge cases**
  - `JSONStructArray.Out`: null-detection compares to `[]byte("null")`, but `json.Encoder.Encode` typically emits `"null\n"`; fallback to `[]` may not trigger.
  - Comment/code mismatch: comment mentions output `{}` on null, code sets `[]`.
  - `StdoutTemplateArray.Out`: global space-to-tab replacement can alter intended literal spaces in templates.
  - `StdoutTemplate.Out` does **not** register `basicFunctions`; behavior differs from array/template parsing helpers.
  - Newline behavior depends on TTY; piped output may intentionally omit trailing newline.

- **Study notes**
  - Verify all call sites for expected null-array semantics.
  - Compare template behavior between single-object and array paths (function availability, spacing rules).
  - Check whether non-terminal JSON should also disable HTML escaping for consistency.

---

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/formats/templates.go`

- **Purpose**
  - Defines reusable Go-template helper functions and parsing helpers for CLI formatting.

- **Important symbols / configuration**
  - `basicFunctions`:
    - `json` encoder helper (HTML escaping disabled, trimmed newline).
    - String helpers: `split`, `join`, `title`, `lower`, `upper`.
    - Formatting helpers: `pad`, `truncate`.
  - `headerFunctions`:
    - No-op variants (`json`, case transforms, `truncate`) to keep table headers unchanged.
  - `Parse(format)` / `NewParse(tag, format)`: template constructors that always register `basicFunctions`.
  - `padWithSpace`, `truncateWithLength`: utility implementations.

- **Dependencies**
  - Stdlib only: `bytes`, `encoding/json`, `strings`, `text/template`.

- **Integration role**
  - Supplies the function map consumed by `formats.go` template output paths, especially array/table rendering.
  - Encapsulates a consistent template parsing entrypoint for upstream command code.

- **Risks / edge cases**
  - Uses `strings.Title` (deprecated; explicitly suppressed with `//nolint:staticcheck`).
  - `truncateWithLength` slices by byte length, not rune count; can split multi-byte UTF-8 characters.
  - `padWithSpace`/`truncate` semantics are simple and may not match visual width in terminals with wide glyphs.

- **Study notes**
  - If i18n/Unicode display matters, rune-aware truncation and width-aware padding may be needed.
  - Confirm whether all template execution paths use `Parse/NewParse`; some direct `template.New(...).Parse(...)` paths may bypass helpers.

