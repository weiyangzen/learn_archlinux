# Research: sources/virtualization-containers/podman/vendor/tags.cncf.io/container-device-interface/pkg/parser/parser.go

Source group: `group-036041-fbd86f802133`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/tags.cncf.io/container-device-interface/pkg/parser/parser.go`

### Purpose
Parses and validates CDI device identifiers, especially fully qualified names in the form `<vendor>/<class>=<name>`, and provides low-level ASCII character checks used by validation.

### Important symbols
- `QualifiedName(vendor, class, name string) string`
  - Canonical formatter for qualified device names.
- `IsQualifiedName(device string) bool`
  - Boolean wrapper over `ParseQualifiedName`.
- `ParseQualifiedName(device string) (vendor, class, name string, err error)`
  - Strict parse + validation path; on failure returns `("", "", originalInput, err)`.
- `ParseDevice(device string) (vendor, class, name string)`
  - Lenient split path; returns unqualified fallback `("", "", originalInput)` when structure is invalid.
- `ParseQualifier(kind string) (vendor, class string)`
  - Splits `<vendor>/<class>`, fallback `("", originalInput)` if invalid.
- `ValidateVendorName`, `ValidateClassName`, `ValidateDeviceName`
  - Enforce allowed character sets and start/end constraints.
- `IsLetter`, `IsDigit`, `IsAlphaNumeric`
  - ASCII-only rune classification helpers.

### Dependencies
- Standard library only: `fmt`, `strings`.
- Internal dependency style: validation and parsing functions compose each other (`ParseQualifiedName` -> `ParseDevice` + validators).

### Integration role
Acts as the normalization/guardrail layer for CDI device references before higher-level container/device logic consumes identifiers. It centralizes syntax rules for vendor/class/device tokens so callers can rely on consistent parsing and error messages.

### Risks / edge cases
- **Potential panic bug** in `validateVendorOrClassName` for single-character names:
  - It slices `name[1:len(name)-1]` without handling `len(name)==1`, which yields invalid slice bounds (`[1:0]`).
  - This affects one-letter vendor/class names that otherwise appear valid.
- ASCII-only checks may reject non-ASCII identifiers by design; this is fine if spec-constrained, but worth noting for interoperability expectations.
- Error wording has minor inconsistencies (`"invalid class"` text in `ValidateDeviceName` start check).

### Study notes
- Parsing is intentionally two-tiered:
  - lenient decomposition (`ParseDevice`) for tolerant handling;
  - strict qualified parsing (`ParseQualifiedName`) for validation-enforced workflows.
- Vendor/class rules are stricter than device-name rules:
  - vendor/class must start with a letter and end alphanumeric;
  - device name may start/end alphanumeric and allows `:`.
- Return-shape conventions (`("", "", original, err)`) are important for callers that preserve user input on parse failure.

