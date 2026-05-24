# Research: sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/internal/byteutil/byteutil.go

Source group: `group-032936-2ac53eafdf28`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/internal/byteutil/byteutil.go`

**Purpose**
Utility byte-slice primitives for authenticated-encryption internals (explicitly EAX/OCB-oriented), especially GF(2^128) doubling and XOR/shift helpers.

**Important symbols / behavior**
- `GfnDouble(input []byte) []byte`
  - Implements doubling in GF(2^128) with reduction polynomial `0x87`.
  - Enforces 16-byte input (`panic` otherwise).
  - Uses branchless reduction byte update: `shifted[15] ^= ((input[0] >> 7) * 0x87)`.
- `ShiftBytesLeft(x []byte) []byte`
  - Bitwise left-shift of entire byte array by 1, carrying MSB between adjacent bytes.
- `ShiftNBytesLeft(dst, x []byte, n int)`
  - In-place-style multi-bit left shift into `dst` using byte offset + bit carry.
- `XorBytesMut(X, Y []byte)` / `XorBytes(Z, X, Y []byte)`
  - XOR helpers with caller-responsible length constraints.
- `RightXor(X, Y []byte) []byte`
  - Right-aligns `Y` within `X` before XOR.
- `SliceForAppend(in []byte, n int) (head, tail []byte)`
  - Standard append-growth helper returning expanded head + writable tail window.

**Dependencies**
- No external imports; pure Go slice/byte operations.
- Semantically depended on by AEAD mode internals (per file header comment).

**Integration role**
- Low-level building blocks for cryptographic mode math and block/tweak manipulation in vendored `go-crypto`.
- Being in `internal/byteutil` enforces package-local usage boundaries in module layout.

**Risks / edge cases**
- `GfnDouble` panics on non-128-bit input; callers must pre-validate lengths.
- XOR functions do not check bounds; misuse can panic or produce truncated logic errors.
- `ShiftNBytesLeft` has subtle semantics:
  - It appends trailing zeros to local `dst` slice variable without returning it, so length growth is not observable by caller.
  - If callers expect explicit output extension behavior, this can be surprising; correctness depends on caller’s `dst` sizing conventions.
  - When `n%8==0`, loop still executes with `>> 8`; valid in Go, but worth careful review for intended bit-carry semantics.

**Study notes**
- Verify where `ShiftNBytesLeft` is called and what `dst` length/capacity contracts are assumed.
- Add/inspect tests around boundary shifts (`n=0`, `n=8`, `n=127`, `n>=len(x)*8`) and mismatched slice lengths.
- Confirm constant-time expectations are only required for `GfnDouble` path, not necessarily all helpers.

