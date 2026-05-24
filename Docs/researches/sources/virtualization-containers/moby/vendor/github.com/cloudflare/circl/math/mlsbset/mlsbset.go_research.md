# Research: sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/math/mlsbset/mlsbset.go

Source group: `group-033094-63c7aeeb657f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/math/mlsbset/mlsbset.go`

- **Purpose**
  - Defines MLSBSet encoder parameters and encoding pipeline that transforms an odd scalar `k` into a structured `Power` representation for fixed-pattern exponentiation.
  - Provides operation sizing (`Elts`, `Ops`) so callers can precompute and budget group operations.

- **Important symbols / configuration**
  - `Group` interface: abstraction boundary for concrete algebra backends (`Identity`, `Sqr`, `Mul`, `Lookup`, `ExtendedEltP`).
  - `Params`:
    - `T` max exponent bit size
    - `V` number of tables
    - `W` window size
    - Derived: `E` digits/table, `D` total digits, `L` code length.
  - `New(t,v,w)` validates `t>1, v>=1, w>=2`, computes derived params.
  - `Encode(k []byte)`:
    - requires non-empty, odd, size-bounded scalar.
    - pads to code length, computes sign vector `s`, digit bits `b`, and carry `c`.
  - `IsExtended()` determines whether extra precomputed element `x^(2^(w*d))` is needed.
  - `Ops()` returns deterministic square/multiply counts for one exponentiation.

- **Dependencies**
  - Stdlib: `errors`, `fmt`, `math/big`.
  - Internal: `github.com/cloudflare/circl/internal/conv` (`BytesLe2BigInt`).

- **Integration role**
  - Produces `Encoder` and `Power` metadata consumed by `power.go` (`Power.Exp`, `Digit`, `bit`).
  - Exposes precomputation sizing contract (`Elts`, `tableSize`, `IsExtended`) needed by group-specific table builders.

- **Risks / caveats**
  - `Encode` uses `big.Int`; this path is likely not constant-time wrt scalar value (acceptable only if encoding is off critical secret-timing path).
  - Endianness expectation is implicit (`BytesLe2BigInt` + `k[0]%2` for oddness in little-endian form).
  - `carry := int(c.Int64())` assumes final carry fits small range (commented later as `{0,1}` in `Power`).

- **Study notes**
  - Parameter arithmetic: `e = ceil(t/(w*v))`, `d=e*v`, `l=d*w`.
  - Sign extraction in `signs()` seeds last sign with `+1`, others derived from scalar bits (`2*bit-1`).


### FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/math/mlsbset/power.go`

- **Purpose**
  - Implements runtime exponentiation over a pre-encoded `Power` using the `Group` interface and constant-pattern loops.

- **Important symbols / behavior**
  - `Power` fields:
    - `set Encoder` (parameters)
    - `s []int32` sign bits
    - `b []int32` non-leading window bits
    - `c int` carry (`{0,1}` expected).
  - `Exp(G Group) EltG`:
    - Iterates `e` high-to-low.
    - One `Sqr` per `e`, then `V` table lookups+muls each round.
    - Optional final multiply by `ExtendedEltP` when `IsExtended && c==1`.
  - `Digit(v,e)` reconstructs signed window digit from `bit()` values; branchless absolute-value normalization via mask trick.
  - `bit(w,v,e)` maps 3D index into `s`/`b`; panics on out-of-range indexes.

- **Dependencies**
  - Stdlib: `fmt`.
  - Relies entirely on same-package `Encoder`/`Params` and external `Group` implementation.

- **Integration role**
  - This is the execution engine paired with `mlsbset.go`’s encoding/precomputation model.
  - `Group.Lookup` is the critical hook connecting abstract digits/signs to concrete precomputed table entries.

- **Risks / caveats**
  - `bit()` panics on bad indices; safe only if `Power` is internally well-formed.
  - `String()` materializes all digits; useful for debugging, potentially expensive and sensitive if used with secret exponents.
  - Constant operation counts in loops help side-channel resistance, but actual leakage depends on `Group.Lookup/Mul/Sqr` implementations.

- **Study notes**
  - Verify table layout expectations for `Lookup(a, v, s, u)`: `v` table index, `s` sign, `u` magnitude digit.
  - Cross-check `Ops()` from encoder against actual `Exp` loop: matches `E` squarings, `E*V` muls, optional extra mul.

