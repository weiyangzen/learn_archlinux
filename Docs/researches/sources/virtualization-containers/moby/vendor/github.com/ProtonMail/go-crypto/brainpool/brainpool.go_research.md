# Research: sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/brainpool/brainpool.go

Source group: `group-032934-8ef394912f15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [brainpool.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/brainpool/brainpool.go)
- **Purpose**: Defines Brainpool curve parameters and exposes constructor-style accessors for `P256{t1,r1}`, `P384{t1,r1}`, `P512{t1,r1}` as `elliptic.Curve`.
- **Important symbols/config**:  
  - Global singletons: `p256t1/p384t1/p512t1` (`*elliptic.CurveParams`) and `p256r1/p384r1/p512r1` (`*rcurve`).  
  - Lazy init gate: `once sync.Once` + `initAll()`.  
  - Hardcoded RFC 5639 constants (`P`, `N`, `B`, `Gx`, `Gy`, `z`) parsed from hex via `SetString(..., 16)`.  
  - `r1` curves are derived by wrapping corresponding `t1` curves through `newrcurve(...)`.
- **Dependencies**: `crypto/elliptic`, `math/big`, `sync`, plus internal dependency on `newrcurve` from `rcurve.go`.
- **Integration role**: Entry point for callers that want Brainpool curves through the standard Go `elliptic.Curve` interface; centralizes curve registry and one-time initialization.
- **Risks**:  
  - File-level warning explicitly states naive, non-constant-time operations (timing-attack risk in sensitive environments).  
  - `SetString` success booleans are ignored; malformed constants would silently yield `nil` values and fail later.  
  - Shared global curve instances are mutable structs/pointers (safe for normal read-only use, but mutation by consumers would be process-wide).
- **Study notes**:  
  - Understand why `r1` is represented via isomorphism over `t1` (through `z`) instead of separate arithmetic implementation.  
  - Map each init block to RFC 5639 sections noted in accessor comments.

### [rcurve.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/brainpool/rcurve.go)
- **Purpose**: Implements `rcurve`, an `elliptic.Curve` adapter that maps points/scalars between an `r` curve and an underlying twisted curve, reusing twisted-curve arithmetic.
- **Important symbols/config**:  
  - Interface assertion: `var _ elliptic.Curve = (*rcurve)(nil)`.  
  - Core fields: `twisted`, `params`, and precomputed transform constants `z`, `zinv`, `z2`, `z3`, `zinv2`, `zinv3`.  
  - Constructor: `newrcurve(...)` computes modular inverse and powers mod `P`.  
  - Coordinate transforms: `toTwisted` uses `(x*z^2, y*z^3) mod P`; `fromTwisted` uses inverse powers.
- **Dependencies**: `crypto/elliptic`, `math/big`; runtime delegation to `twisted` curve methods (`IsOnCurve`, `Add`, `Double`, `ScalarMult`, `ScalarBaseMult`).
- **Integration role**: Provides the operational backend for `P*r1` curves in `brainpool.go`, avoiding duplicated EC group law logic by forwarding to `t1` operations through deterministic transforms.
- **Risks**:  
  - No explicit guard if `ModInverse(z, P)` fails (`zinv == nil` would panic on later `Exp`).  
  - Heavy `math/big` usage and conversions imply non-constant-time behavior inherited from underlying ops.  
  - Correctness fully depends on transform constants and modulo arithmetic consistency.
- **Study notes**:  
  - Verify isomorphism math against Brainpool/rfc definitions for `z` mapping.  
  - Trace one method end-to-end (`Add` or `ScalarMult`) to confirm all operations are transform-delegate-inverse-transform.

