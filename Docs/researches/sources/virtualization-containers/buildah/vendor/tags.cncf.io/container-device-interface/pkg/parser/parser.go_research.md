# Research: sources/virtualization-containers/buildah/vendor/tags.cncf.io/container-device-interface/pkg/parser/parser.go

Source group: `group-028262-045b7127ae45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/tags.cncf.io/container-device-interface/pkg/parser/parser.go`

**Purpose**
Implements CDI device-name parsing/validation for the canonical format `<vendor>/<class>=<name>`, plus helpers to build, split, and validate each segment.

**Important symbols**
- `QualifiedName(vendor, class, name)` builds canonical string.
- `IsQualifiedName(device)` boolean wrapper over `ParseQualifiedName`.
- `ParseQualifiedName(device)` strict parse + validation; on failure returns empty vendor/class, original input as `name`, and detailed error.
- `ParseDevice(device)` permissive split into `vendor/class` and `name`; falls back to unqualified (`"", "", original`).
- `ParseQualifier(kind)` splits `<vendor>/<class>`.
- `ValidateVendorName`, `ValidateClassName`, `validateVendorOrClassName` enforce vendor/class charset and boundary rules.
- `ValidateDeviceName` enforces device-name charset and boundary rules.
- `IsLetter`, `IsDigit`, `IsAlphaNumeric` ASCII-only rune classifiers.

**Dependencies**
- Standard library only: `fmt` (error formatting), `strings` (`SplitN`).
- No external config/constants; grammar is hardcoded in logic and comments.

**Integration role**
This is a low-level shared parser in vendored CDI code, likely called wherever device selectors are interpreted (CLI/API inputs, spec processing). It centralizes grammar and error behavior, reducing duplicated parsing rules across higher layers.

**Risks / edge cases**
- `validateVendorOrClassName` can panic for 1-character names due to `name[1:len(name)-1]` when `len(name)==1` (`[1:0]` invalid slice).
- Error text has minor wording inconsistencies (`"invalid class %q"` used in `ValidateDeviceName` start check).
- Parsing is ASCII-oriented by design; non-ASCII letters are rejected.
- `ParseDevice` treats many malformed forms as fully unqualified, which can hide specific structural failure unless caller uses strict `ParseQualifiedName`.

**Study notes**
- Add targeted tests for:
  - Single-char vendor/class (`"a/x=device"`, `"v/a=device"`).
  - Boundary chars (`_`, `-`, `.`, `:`) in middle/start/end positions.
  - Malformed separators (`"/x=n"`, `"v/=n"`, `"v/x="`, `"v/xn"`).
- Consider fixing vendor/class validator parity with `ValidateDeviceName` by adding explicit `len(name)==1` fast-path before middle-slice iteration.

