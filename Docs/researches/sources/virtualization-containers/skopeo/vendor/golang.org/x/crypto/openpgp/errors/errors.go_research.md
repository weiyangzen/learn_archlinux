# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/openpgp/errors/errors.go

Source group: `group-037604-c66e4bc5cb74`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/openpgp/errors/errors.go`

### Purpose
Defines the canonical OpenPGP error types used across `golang.org/x/crypto/openpgp` so callers can distinguish parse/validation/feature/caller failures by type, not just message text.

### Important symbols and configuration
- `type StructuralError string`  
  - For syntactically invalid OpenPGP data (`"invalid data"`).
- `type UnsupportedError string`  
  - For valid input that uses unimplemented OpenPGP features.
- `type InvalidArgumentError string`  
  - For caller misuse (bad function arguments).
- `type SignatureError string`  
  - For signature verification failure on otherwise syntactically valid signatures.
- Sentinel exported vars (typed via unexported concrete types):
  - `ErrKeyIncorrect` (`"incorrect key"`)
  - `ErrUnknownIssuer` (`"signature made by unknown entity"`)
  - `ErrKeyRevoked` (`"signature made by revoked key"`)
- `type UnknownPacketTypeError uint8`  
  - Includes packet type number in message via `strconv.Itoa`.

No runtime configuration/state; this file is pure type/value definitions.

### Dependencies
- Standard library only: `strconv` (used by `UnknownPacketTypeError.Error()`).

### Integration role
- Shared error vocabulary for higher-level OpenPGP parsing, key handling, and signature verification code in vendored `openpgp`.
- Enables downstream logic to:
  - type-assert error categories (`StructuralError`, `UnsupportedError`, etc.),
  - compare known sentinels (`ErrUnknownIssuer`, etc.),
  - branch behavior (retry, fallback, trust decision, user messaging).

### Risks / caveats
- Package-level deprecation note: upstream OpenPGP package is unmaintained except security fixes; long-term maintenance risk.
- Errors are primarily string-based wrappers; consumers relying on exact text instead of type/sentinel checks are brittle.
- `UnknownPacketTypeError` is `uint8`; only 0–255 packet IDs represented (consistent with packet type encoding, but worth noting for assumptions).

### Study notes
- Pattern: unexported concrete error types + exported `error` vars for stable sentinels.
- For robust callers:
  - use `errors.As` for typed errors,
  - use `errors.Is` only where wrapping preserves the exported sentinel values.
- This file is foundational but intentionally minimal; semantic meaning comes from where these errors are produced in packet/signature/key paths.

