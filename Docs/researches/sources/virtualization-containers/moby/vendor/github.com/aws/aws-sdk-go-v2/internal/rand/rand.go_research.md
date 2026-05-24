# Research: sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/internal/rand/rand.go

Source group: `group-032994-72205b91a8f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/internal/rand/rand.go`

### Purpose
Provides a small internal wrapper for generating cryptographically secure random `float64` values in `[0.0, 1.0)`, with a swappable reader to support testing.

### Important symbols / configuration
- `var Reader io.Reader`
  - Package-level random source used by `CryptoRandFloat64`.
  - Initialized in `init()` to `crypto/rand.Reader`.
  - Explicitly designed to be replaceable during tests.
- `var floatMaxBigInt = big.NewInt(1 << 53)`
  - Upper bound for integer sampling; matches `float64` mantissa precision boundary.
- `Float64(reader io.Reader) (float64, error)`
  - Uses `crypto/rand.Int(reader, floatMaxBigInt)` to sample an integer in `[0, 2^53)`.
  - Converts to float via division by `1 << 53`.
- `CryptoRandFloat64() (float64, error)`
  - Convenience API using package `Reader`.

### Dependencies
- `crypto/rand` for secure random integer generation.
- `math/big` for bounded big integer sampling.
- `io` for reader abstraction.
- `fmt` for wrapped error formatting.

### Integration role
- Sits in AWS SDK v2 internal utility namespace (`internal/rand`) vendored inside Moby.
- Likely consumed by retry/jitter/backoff or probabilistic internal logic needing secure randomness with test override capability.
- `CryptoRandFloat64` centralizes source selection via `Reader`, making deterministic tests possible by reader injection.

### Risks / edge cases
- `Reader` is mutable global state; concurrent test mutation could cause race conditions if not isolated.
- Error wrapping uses `%v` rather than `%w`, so callers cannot unwrap underlying errors.
- Security characteristics depend on `Reader`; replacing it with weak/non-random sources in production paths would degrade guarantees.

### Study notes
- The `2^53` bound is deliberate: it preserves exact integer-to-`float64` mapping before normalization.
- Sampling integer then dividing avoids bias from direct byte-to-float tricks when done correctly with bounded uniform integer generation.


