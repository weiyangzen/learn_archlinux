# Research: sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/bitcurves/bitcurve.go

Source group: `group-032933-1babac6d8c2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/bitcurves/bitcurve.go`

### Purpose
Implements Koblitz elliptic curves (`a=0`) over prime fields, with point arithmetic primarily in Jacobian coordinates for speed, plus key generation and point (un)marshalling utilities. Exposes secp160k1/192k1/224k1/256k1 curve singletons.

### Important symbols / configuration
- `type BitCurve`: curve parameters (`P`, `N`, `B`, `Gx`, `Gy`, `BitSize`, `Name`).
- `Params()`: adapter into `elliptic.CurveParams`.
- Core math:
  - `IsOnCurve`
  - `addJacobian`, `doubleJacobian` (internal Jacobian ops)
  - `affineFromJacobian` (Jacobian -> affine)
  - `Add`, `Double`, `ScalarMult`, `ScalarBaseMult`
- Key/encoding:
  - `GenerateKey(rand io.Reader)`
  - `Marshal` / `Unmarshal` (ANSI X9.62 uncompressed form only, prefix `0x04`)
- Curve init/config:
  - `initS160/initS192/initS224/initS256` load SEC2 constants (hex strings).
  - `sync.Once` (`initonce`) ensures one-time global initialization.
  - Public accessors: `S160`, `S192`, `S224`, `S256`.

### Dependencies
- Standard library only: `crypto/elliptic`, `math/big`, `io`, `sync`.
- No external runtime deps inside this file; it is vendored within ProtonMail go-crypto under moby tree.

### Integration role
Provides a custom curve implementation compatible with Go’s elliptic interface shape for k1-family curves (not all present in stdlib historically), enabling higher-level crypto code in vendored packages to perform ECDH/ECDSA-like operations and key serialization on secp*k1 curves.

### Risks / caveats
- Side-channel concern: scalar multiplication is classic double-and-add with data-dependent branches; likely not constant-time.
- `ScalarMult` returns `nil,nil` for zero scalar (point-at-infinity not represented), which callers must handle safely.
- `Unmarshal` validates size/prefix but does **not** verify point is on curve; caller must call `IsOnCurve`.
- `GenerateKey` mutates `priv[1] ^= 0x42` as a test-loop escape hack; unusual behavior and could surprise auditors.
- Potential correctness ambiguity flagged by in-code TODOs (“double check if it is okay”) on `ScalarMult` and `GenerateKey`.
- `affineFromJacobian` panics if `z==0`; malformed internal state can crash.

### Study notes
- Formulas are referenced to EFD Jacobian addition/doubling pages and SEC2 parameters; useful anchors for formal verification.
- Compare this implementation against Go stdlib `crypto/elliptic` and modern constant-time libraries (e.g., btcec/secp256k1) for security/performance deltas.
- Audit all call sites for:
  - explicit `IsOnCurve` checks after `Unmarshal`
  - handling of `nil,nil` from scalar mult/base mult
  - panic safety around Jacobian conversions.

