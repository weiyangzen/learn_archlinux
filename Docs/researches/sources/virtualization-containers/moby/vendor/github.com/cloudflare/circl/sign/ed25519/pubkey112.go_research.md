# Research: sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/sign/ed25519/pubkey112.go

Source group: `group-033096-36cc004f1e6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/sign/ed25519/ed25519.go`
- **Purpose:** Main API + core flow for Ed25519, Ed25519ph, and Ed25519ctx signing/verification, including key generation and `crypto.Signer` compatibility.
- **Important symbols/config:** Size constants (`PublicKeySize=32`, `PrivateKeySize=64`, `SignatureSize=64`, `SeedSize=32`), `ContextMaxSize=255`, `SchemeID` (`ED25519`, `ED25519Ph`, `ED25519Ctx`), `SignerOptions` (`Hash`, `Context`, `Scheme`).
- **Dependencies:** Standard crypto (`sha512`, `subtle`, `crypto/rand`) plus internal point/scalar helpers (`fixedMult`, `doubleMult`, `reduceModOrder`, `calculateS`, `writeDom`).
- **Integration role:** Orchestrates full signature lifecycle; delegates curve math/reduction to `point.go`, `mult.go`, `modular.go`; exposes CIRCL `sign.Scheme` hooks via `Scheme()` methods.
- **Risks:** Heavy panic surface on invalid key/context lengths (`Sign*`, `NewKeyFromSeed`); option mismatch (`SchemeID` vs `HashFunc`) silently fails (`VerifyAny=false`) or errors (`Sign`); `VerifyPh` does not enforce context length ≤255 even though `SignPh` does.
- **Study notes:** Private key format is seed+public suffix (performance/interoperability tradeoff); `writeDom` implements RFC8032 domain separation behavior for ctx/prehash variants.

## `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/sign/ed25519/modular.go`
- **Purpose:** Scalar/order arithmetic utilities for Ed25519 modulo group order.
- **Important symbols/config:** `order` constant (little-endian), `reduceModOrder`, `red512`, `calculateS`.
- **Dependencies:** `encoding/binary`, `math/bits` only; pure word-level arithmetic.
- **Integration role:** Used by signing path to reduce nonce/hash/scalars and compute `S = r + k*a mod order`.
- **Risks:** Cryptographic correctness is concentrated in dense reduction code (`red512`); small mistakes would be catastrophic and hard to detect without vectors/formal checks.
- **Study notes:** `red512(..., full)` toggles whether high 256-bit limbs are reduced; aligns with both 256-bit and 512-bit intermediate inputs.

## `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/sign/ed25519/mult.go`
- **Purpose:** Scalar multiplication engines: fixed-base multiply for signing and double-scalar multiply for verification.
- **Important symbols/config:** mLSB recoding params (`fxT=257`, `fxV=2`, `fxW=3`), NAF windows (`omegaFix=7`, `omegaVar=5`), `fixedMult`, `doubleMult`.
- **Dependencies:** `subtle`, `math/bits`, CIRCL `conv`, `math.OmegaNAF`, `fp25519`, and precomputed tables from `tables.go`.
- **Integration role:** Performance-critical bridge between scalar inputs and curve points; directly used by `signAll` and `verify`.
- **Risks:** Algorithmic complexity and table/index logic are fragile; timing properties differ by path (fixed-base path uses constant-time selection patterns, variable-base verify path is less sensitive since inputs are public).
- **Study notes:** `condAddOrderN` and recoding normalize scalars for odd-only signed-digit representation; verification computes `mG + nQ` via mixed fixed/variable precomputation.

## `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/sign/ed25519/point.go`
- **Purpose:** Edwards25519 point representation, encoding/decoding, and group operations.
- **Important symbols/config:** Point types `pointR1`, `pointR2`, `pointR3`; ops `FromBytes`, `ToBytes`, `double`, `mixAdd`, `add`, `coreAddition`, `oddMultiples`.
- **Dependencies:** CIRCL field arithmetic package `fp25519`.
- **Integration role:** Core EC math backend used by multipliers/sign/verify logic.
- **Risks:** `FromBytes` panics on wrong slice length; `ToBytes` mutates receiver by converting to affine (`toAffine`), which can surprise callers if they expect immutable behavior.
- **Study notes:** Decoding validates `y < p`, square-root existence, and sign-bit consistency; formulas are specialized for `A=-1` Edwards form.

## `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/sign/ed25519/pubkey.go`
- **Purpose:** Go 1.13+ public key type alias to stdlib `crypto/ed25519.PublicKey`.
- **Important symbols/config:** Build tag `//go:build go1.13`; `type PublicKey cryptoEd25519.PublicKey`.
- **Dependencies:** stdlib `crypto/ed25519`.
- **Integration role:** Keeps type compatibility with newer Go toolchains and stdlib ecosystem.
- **Risks:** None obvious beyond build-constraint split maintenance.
- **Study notes:** Enables easier interop with stdlib APIs expecting ed25519 public key type semantics.

## `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/sign/ed25519/pubkey112.go`
- **Purpose:** Pre-Go1.13 fallback public key definition.
- **Important symbols/config:** Build tag `//go:build !go1.13`; `type PublicKey []byte`.
- **Dependencies:** None.
- **Integration role:** Legacy compatibility shim matching same package API surface.
- **Risks:** Divergent type behavior vs alias-based build can create subtle compile-time differences on old toolchains.
- **Study notes:** Purely compatibility plumbing; no crypto logic.

## `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/sign/ed25519/signapi.go`
- **Purpose:** Adapts this implementation to CIRCL’s generic `sign.Scheme` interface.
- **Important symbols/config:** Global `sch`, `Scheme()`, scheme metadata (`Name`, sizes, OID `{1,3,101,112}`, TLS id `0x0807`), marshal/unmarshal helpers.
- **Dependencies:** `github.com/cloudflare/circl/sign`, `crypto/rand`, `encoding/asn1`.
- **Integration role:** Entry point for algorithm-agnostic CIRCL users; wraps keygen/sign/verify/derive and binary key parsing.
- **Risks:** Interface only supports pure Ed25519 (`SupportsContext() == false` and panics if context provided), so callers expecting Ed25519ph/ctx via generic interface may mis-assume capability.
- **Study notes:** Type assertions panic on key type mismatch, consistent with strict internal API style in this package.

## `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/sign/ed25519/tables.go`
- **Purpose:** Large precomputed point tables for fast fixed-base signing and fixed-window verification.
- **Important symbols/config:** `tabSign` (2-dimensional table for mLSB fixed-base), `tabVerif` (odd multiples for verification fixed component).
- **Dependencies:** `fp25519` element type; consumed by `mult.go`.
- **Integration role:** Critical performance asset backing `fixedMult` and `doubleMult` without runtime table generation.
- **Risks:** Static-data integrity is crucial; accidental edits/regeneration mismatch can silently break correctness or interoperability.
- **Study notes:** File is data-dominant, not logic-heavy; best verified via test vectors/known-answer tests rather than manual inspection.

