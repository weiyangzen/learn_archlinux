# Research: sources/virtualization-containers/containerd/vendor/tags.cncf.io/container-device-interface/pkg/parser/parser.go

Source group: `group-029435-c3de93b3f282`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/tags.cncf.io/container-device-interface/pkg/parser/parser.go`

**Purpose**
- Implements parsing, formatting, and validation for CDI device identifiers.
- Canonical device syntax: `"<vendor>/<class>=<name>"`.
- Provides both strict parsing (`ParseQualifiedName`) and tolerant splitting (`ParseDevice`, `ParseQualifier`).

**Important Symbols / Rules**
- `QualifiedName(vendor, class, name)` builds canonical strings.
- `ParseQualifiedName(device)`:
  - Requires vendor, class, and name.
  - Validates each component.
  - On failure, returns `("", "", originalInput, err)` (preserves raw device as `name` fallback).
- `ParseDevice(device)`:
  - Best-effort split into vendor/class/name.
  - Returns unqualified form as `("", "", device)` if parsing fails.
- `ParseQualifier(kind)` splits `<vendor>/<class>`, else returns `("", kind)`.
- Validators:
  - `ValidateVendorName`, `ValidateClassName` share `validateVendorOrClassName`.
  - Vendor/class: must start with letter; may contain `[A-Za-z0-9_.-]`; must end alnum.
  - Device name: must start/end alnum; middle may include `[A-Za-z0-9_.:-]`.
- Character helpers: `IsLetter`, `IsDigit`, `IsAlphaNumeric` (ASCII-only logic).

**Dependencies**
- Standard library only: `fmt`, `strings`.
- Internal coupling is purely function-level within this file (no external config/state).

**Integration Role**
- Core normalization/validation boundary for CDI device references in vendored `container-device-interface` code.
- Likely called before resolving device configs/spec injections, ensuring identifiers are syntactically safe and deterministic.

**Risks / Edge Cases**
- `validateVendorOrClassName` can panic on 1-char names:
  - It slices `name[1:len(name)-1]` without handling `len(name)==1` (`[1:0]` invalid).
  - This is inconsistent with `ValidateDeviceName`, which explicitly handles length 1.
- Error text inconsistency:
  - `ValidateDeviceName` reports `"invalid class %q..."` for device-name start validation (likely typo).
- ASCII-only behavior is intentional by implementation, but non-ASCII input is rejected implicitly via byte/rune checks.

**Study Notes**
- Verify expected grammar in upstream CDI spec for minimum vendor/class length; if 1-char should be valid, current code is a bug.
- Add/inspect tests for:
  - Single-char vendor/class (`"a/b=device"` and `"ab/c=device"` variants).
  - Leading/trailing separators and empty parts (`"/x=y"`, `"a/=y"`, `"a/b="`, `"a/b"`).
  - Non-ASCII input rejection behavior.


