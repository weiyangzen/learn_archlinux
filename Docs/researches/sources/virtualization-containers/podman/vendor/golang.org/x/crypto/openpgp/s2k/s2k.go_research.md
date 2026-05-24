# Research: sources/virtualization-containers/podman/vendor/golang.org/x/crypto/openpgp/s2k/s2k.go

Source group: `group-035807-72683c42d7b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/openpgp/s2k/s2k.go`

### Purpose
Implements OpenPGP S2K (string-to-key) derivation modes used to turn passphrases into symmetric keys: Simple, Salted, and Iterated+Salted, plus binary parse/serialize helpers for OpenPGP packet fields.

### Important Symbols / Configuration
- `type Config`
  - `Hash crypto.Hash`: default hash for `Serialize` (`SHA1` if unset).
  - `S2KCount int`: desired iteration workload; clamped to `[1024, 65011712]`, encoded to OpenPGP’s 1-byte count format.
- `Simple`, `Salted`, `Iterated`
  - Core KDF transforms; fill arbitrary key length by repeated digest rounds with zero-byte prefixing per RFC behavior.
- `encodeCount` / `decodeCount`
  - Convert between encoded count byte and effective iteration count.
- `Parse(r io.Reader) -> func(out, in []byte)`
  - Reads S2K spec and returns a closure that performs the selected transform.
- `Serialize(...)`
  - Emits iterated+salted S2K descriptor and derives key immediately.
- Hash ID mapping helpers:
  - `HashIdToHash`, `HashIdToString`, `HashToHashId`.

### Dependencies
- Standard library: `crypto`, `hash`, `io`, `strconv`.
- Internal: `golang.org/x/crypto/openpgp/errors` for unsupported-mode/hash errors.

### Integration Role
- Acts as the passphrase KDF layer for OpenPGP symmetric encryption/decryption paths.
- `Parse` is used when reading existing OpenPGP material.
- `Serialize` is used when producing new encrypted OpenPGP outputs.

### Risks / Caveats
- Package is explicitly deprecated/unmaintained except security fixes.
- Legacy KDF design (hash-loop based, not memory-hard) and legacy hash options (`MD5`, `SHA1`) remain available for compatibility.
- `Serialize` ignores `ok` from `HashToHashId`; unsupported `Config.Hash` can silently encode hash ID `0` (invalid/unsupported downstream).
- `Parse` returns closures capturing a single `hash.Hash` instance; concurrent use of one returned function is not goroutine-safe.
- `encodeCount` panics on out-of-range input (safe via `encodedCount`, but risky if called directly).

### Study Notes
- Verify all call sites for:
  - Hash selection policy (avoid weak hashes unless strict interoperability required).
  - Whether returned `Parse` function is shared across goroutines.
  - Handling/interoperability when custom `Config.Hash` is outside OpenPGP mapping.
- Check surrounding OpenPGP packet code to confirm S2K descriptor bytes align with RFC 4880 expectations and chosen security posture.

