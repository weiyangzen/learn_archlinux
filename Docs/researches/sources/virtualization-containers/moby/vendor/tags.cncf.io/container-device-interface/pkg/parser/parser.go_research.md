# Research: sources/virtualization-containers/moby/vendor/tags.cncf.io/container-device-interface/pkg/parser/parser.go

Source group: `group-034550-8ab10230d693`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/tags.cncf.io/container-device-interface/pkg/parser/parser.go`

### Purpose
Parses and validates CDI device identifiers, especially the canonical qualified format:

`<vendor>/<class>=<name>`

It provides both permissive splitting (`ParseDevice`) and strict validation (`ParseQualifiedName`, `Validate*`).

### Important Symbols
- `QualifiedName(vendor, class, name string) string`  
  Constructs canonical device string.
- `IsQualifiedName(device string) bool`  
  Boolean wrapper over strict parse/validate.
- `ParseQualifiedName(device string) (vendor, class, name string, err error)`  
  Strict parser + validation; returns `("", "", original, err)` on failure.
- `ParseDevice(device string) (vendor, class, name string)`  
  Best-effort split; returns unqualified fallback (`"", "", original`) when format is off.
- `ParseQualifier(kind string) (vendor, class string)`  
  Splits `<vendor>/<class>`.
- `ValidateVendorName`, `ValidateClassName`, `ValidateDeviceName`  
  Enforce allowed characters and boundary rules.
- Character helpers: `IsLetter`, `IsDigit`, `IsAlphaNumeric`.

### Validation Rules Encoded
- Vendor/class:
  - must be non-empty
  - must start with ASCII letter
  - middle chars: alnum / `_` / `-` / `.`
  - must end with ASCII letter or digit
- Device name:
  - non-empty
  - starts/ends with ASCII alnum
  - middle chars: alnum / `_` / `-` / `.` / `:`

### Dependencies
- Standard library only: `fmt`, `strings`.
- No external runtime/config inputs in this file.

### Integration Role
- Acts as a low-level boundary guard for CDI device strings in vendored Moby/CDI paths.
- Upstream callers can choose:
  - lenient parsing for routing/storage (`ParseDevice`)
  - strict enforcement for admission/validation (`ParseQualifiedName`, `IsQualifiedName`)

### Risks / Edge Cases
- ASCII-only checks (`IsLetter`, `IsDigit`) reject non-ASCII identifiers by design.
- Error text includes minor wording inconsistencies (e.g., `ValidateDeviceName` says “invalid class ...” for device start failure), which can confuse diagnostics.
- Parsing is intentionally strict about missing separators and empty segments; malformed but close inputs collapse to unqualified fallback.
- Because this is vendored code, local patches may diverge from upstream and be overwritten on vendor refresh.

### Study Notes
- Useful mental model: two-stage API surface  
  1) split (`ParseDevice`/`ParseQualifier`)  
  2) validate (`Validate*` / `ParseQualifiedName`)
- Error contract of `ParseQualifiedName` is important: returns original input in `name` on failure, allowing callers to preserve raw user input in logs/UI.

