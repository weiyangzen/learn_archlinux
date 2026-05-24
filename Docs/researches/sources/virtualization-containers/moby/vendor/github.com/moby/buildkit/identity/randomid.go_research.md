# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/identity/randomid.go

Source group: `group-033598-688ce11349e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/identity/randomid.go`

**Purpose**
- Implements `identity.NewID()` for generating opaque, fixed-length random IDs with low collision probability.
- Uses cryptographic randomness and base-36 encoding to produce a 25-character identifier.

**Important symbols / configuration**
- `idReader` (`io.Reader`): defaults to `crypto/rand.Reader`; package-level var intentionally swappable in tests.
- `randomIDEntropyBytes = 17`: reads 136 bits total.
- `randomIDBase = 36`: output encoding radix.
- `maxRandomIDLength = 25`: enforced output length.
- `NewID()` flow:
  1. Read 17 random bytes via `io.ReadFull`.
  2. `p[0] |= 0x80` to force high bit set (reduces leading-zero/padding bias in encoded text).
  3. Convert bytes to `big.Int`, encode as base-36 string.
  4. Slice `[1 : 26]` to return exactly 25 chars.

**Dependencies**
- `crypto/rand` for CSPRNG bytes.
- `io` (`ReadFull`) to guarantee full entropy byte count.
- `math/big` for arbitrary-precision integer conversion and base-N string formatting.

**Integration role**
- Core utility for ID generation in vendored BuildKit identity package.
- Intended for internal opaque identifiers (caller should not parse semantics from ID content/format).

**Risks / edge cases**
- Panics on RNG read failure instead of returning error; acceptable for invariant-critical infra paths but can crash process.
- Output format stability is explicitly not guaranteed by comments; downstream code must avoid relying on length/charset semantics beyond opacity.
- Relies on slice bounds assumptions from entropy/base configuration; current constants are coupled to guarantee sufficient encoded length.

**Study notes**
- Entropy claim (~129 bits effective) comes from fixed-length base36 truncation strategy plus high-bit forcing for distribution smoothing of leading character.
- The `[1:maxRandomIDLength+1]` trick intentionally discards the first base36 digit after setting high bit, yielding consistent length without left-padding.

