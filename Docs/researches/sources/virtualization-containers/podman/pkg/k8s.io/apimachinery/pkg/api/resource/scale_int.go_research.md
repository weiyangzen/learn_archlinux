# Research: sources/virtualization-containers/podman/pkg/k8s.io/apimachinery/pkg/api/resource/scale_int.go

Source group: `group-034724-12968f78a259`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `amount.go`
**Purpose**
- Defines the core numeric backends for `Quantity`: fast-path `int64Amount` (value + decimal scale) and fallback `infDecAmount` (`inf.Dec`-based high-precision).
- Implements comparison, add/subtract, scale conversion, and canonical mantissa/exponent serialization helpers.

**Important symbols / configuration**
- `Scale` constants (`Nano`..`Exa`) and `infScale()` adapter (`inf.Scale` sign inversion).
- `int64Amount` methods: `AsInt64`, `AsScaledInt64`, `Cmp`, `Add`, `Sub`, `AsScale`, `AsCanonicalBytes`, `AsCanonicalBase1024Bytes`.
- `infDecAmount` mirror methods for correctness when `int64` path overflows or cannot stay exact.
- Globals: `Zero` (`int64Amount{}`), `zeroBytes` (`[]byte("0")`).

**Dependencies**
- Internal math helpers from `math.go`: `positiveScaleInt64`, `negativeScaleInt64`, `divideByScaleInt64`, factor removal and multiply helpers.
- External: `gopkg.in/inf.v0`, `math/big`, `strconv`.

**Integration role**
- Serves as the arithmetic/formatting engine used by `Quantity` APIs in `quantity.go`, especially canonical output and scale-aware operations.

**Risks**
- Multiple “round up / away from zero” behaviors can surprise callers expecting truncation or bankers rounding.
- Fallback transitions (`int64` -> `inf.Dec`) depend on overflow/exactness checks; subtle edge cases can change performance and formatting.
- Canonicalization logic mutates exponent/mantissa aggressively (multiple-of-3 and 1024 factoring), so non-canonical input is intentionally re-emitted differently.

**Study notes**
- Read `Cmp` + `divideByScaleInt64` flow carefully; it tries cheap int math first, then defers to decimal compare if not exact.
- `AsScaledInt64` and `AsScale` are key for understanding all later rounding behavior in the package.

---

## `math.go`
**Purpose**
- Central utility layer for safe integer math, scale transforms, and factorization used by quantity parsing/formatting.

**Important symbols / configuration**
- Overflow-safe ops: `int64Add`, `int64Multiply`, specialized `int64MultiplyScale10/100/1000`.
- Scale transforms: `positiveScaleInt64` (multiply by `10^scale`), `negativeScaleInt64` (divide with round-away-from-zero), `divideByScaleInt64`.
- Factor extraction: `removeInt64Factors`, `removeBigIntFactors`.
- Constants/vars: `maxInt64Factors=18`, `mostPositive/mostNegative`, shared `bigTen`, `big1024`, `decZero`, `decOne`, `maxAllowed`.

**Dependencies**
- `math/big`, `gopkg.in/inf.v0`.
- Used directly by `amount.go`, `scale_int.go`, and indirectly by `quantity.go`.

**Integration role**
- Provides the correctness and overflow guardrails that let `Quantity` keep fixed-point semantics without floating-point internals.

**Risks**
- `scale >= 18` in `divideByScaleInt64` is treated as non-exact/unsupported fast-path, forcing slower decimal handling.
- `negativeScaleInt64` always rounds away from zero when fractional remainder exists; this is policy-critical and easy to misuse elsewhere.
- Fast paths optimize for common scales; unusual scales rely on loops and may be slower.

**Study notes**
- Understand why several specialized multiply functions exist: they reduce overhead and aid compiler optimization in hot paths.
- `remove*Factors` explains canonical suffix reduction behavior in later serialization.

---

## `quantity.go`
**Purpose**
- Defines the public `Quantity` type: parsing, normalization, comparisons, scaling, string/JSON serialization, and format preservation across DecimalSI/BinarySI/DecimalExponent.

**Important symbols / configuration**
- `Quantity` fields: `i int64Amount`, `d infDecAmount`, cached string `s`, and `Format`.
- Formats: `DecimalExponent`, `BinarySI`, `DecimalSI`.
- Parsing: `parseQuantityString`, `ParseQuantity`, errors `ErrFormatWrong`, `ErrNumeric`, `ErrSuffix`.
- Core APIs: `CanonicalizeBytes`, `String`, `MarshalJSON`, `UnmarshalJSON`, `AsDec`, `AsInt64`, `ScaledValue`, constructors (`NewQuantity`, `NewMilliQuantity`, `NewScaledQuantity`).

**Dependencies**
- Internal: `amount.go`, `math.go`, `suffix.go`, `scale_int.go`.
- External: `gopkg.in/inf.v0`, `math/big`, `math`, `bytes`, `strconv`, `strings`.

**Integration role**
- This is the package’s main interface used by higher-level Kubernetes-style resource handling; everything else supports its semantics and performance.

**Risks**
- Canonicalization intentionally rewrites equivalent values; string stability depends on cached `s` and chosen `Format`.
- `BinarySI` handling can switch to `DecimalSI` for small magnitudes or precision-preservation paths, which may surprise strict-format consumers.
- `ScaledValue` warns about overflow; callers using `MilliValue` on large amounts can overflow silently.
- Parse fast path has tight precision/scale gates; crossing them changes behavior to `inf.Dec` path.

**Study notes**
- Follow `ParseQuantity` in two phases: fast int64 parse, then arbitrary-precision fallback with rounding/capping rules.
- `CanonicalizeBytes` contains most user-visible formatting policy (especially BinarySI edge behavior).

---

## `scale_int.go`
**Purpose**
- Implements `scaledValue`, converting a decimal `(unscaled, scale)` representation to a new scale as `int64`, always rounding up when scaling down.

**Important symbols / configuration**
- `scaledValue(unscaled *big.Int, scale, newScale int) int64`.
- Shared allocation optimization: `sync.Pool` (`intPool`) for temporary `big.Int`.
- `maxInt64` and fast-path threshold `log10MaxInt64=19`.

**Dependencies**
- `math`, `math/big`, `sync`.
- Uses `bigTen` from package globals in `math.go`.

**Integration role**
- Used by `Quantity.ScaledValue` for `inf.Dec`-backed quantities when int64 fast-path is unavailable.

**Risks**
- Returns `int64` even when mathematically overflowing; comments explicitly warn this “might overflow.”
- Rounding-up policy is asymmetric relative to truncation expectations.
- `math.Pow10` intermediate conversions can still overflow int64 on aggressive scale-up paths.

**Study notes**
- Distinguish scale-up (`dif < 0`, simple multiply) vs scale-down (`dif > 0`, division + remainder-based round-up).
- The pooled `big.Int` path is performance-oriented for large values beyond fast-path bounds.

---

## `suffix.go`
**Purpose**
- Encapsulates suffix parsing and construction for quantity formats (`n`, `m`, `k`, `Mi`, `e+N`, etc.).

**Important symbols / configuration**
- `suffixer` interface with `interpret`, `construct`, `constructBytes`.
- `quantitySuffixer` singleton via `newSuffixer()`.
- Tables in `listSuffixer` and hot-path `fastLookup` for common DecimalSI suffixes.
- `suffixHandler` supports DecimalSI, BinarySI, and DecimalExponent construction/parsing.

**Dependencies**
- `strconv` only.

**Integration role**
- Called by `ParseQuantity` and `CanonicalizeBytes` in `quantity.go` to map between textual suffixes and `(base, exponent, format)`.

**Risks**
- `fastLookup` must stay aligned with `newSuffixer` table entries (explicit maintenance warning in code).
- Exponent parsing (`e`/`E`) uses `int32` cast after `ParseInt`; very large exponents can stress assumptions upstream.
- Empty suffix is overloaded (`DecimalSI` base-10 zero exponent and helper mapping for `2^0` construction path).

**Study notes**
- Read `interpret` resolution order: DecimalSI table -> BinarySI table -> scientific notation parse.
- `constructBytes` has allocation-avoidance logic similar to other canonicalization code paths.

