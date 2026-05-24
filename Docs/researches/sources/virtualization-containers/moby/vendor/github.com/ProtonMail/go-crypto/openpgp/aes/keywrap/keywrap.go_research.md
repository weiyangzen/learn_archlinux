# Research: sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/aes/keywrap/keywrap.go

Source group: `group-032939-151d82e89d55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/aes/keywrap/keywrap.go`

**Purpose**
Implements RFC 3394 AES Key Wrap for OpenPGP usage (notably EC-related key material wrapping), providing deterministic key wrapping (`Wrap`) and integrity-checked unwrapping (`Unwrap`) of 64-bit-block-aligned data.

**Important symbols / configuration**
- `Wrap(key, plainText []byte) ([]byte, error)`
- `Unwrap(key, cipherText []byte) ([]byte, error)`
- Errors:
  - `ErrWrapPlaintext`: plaintext length not multiple of 8 bytes.
  - `ErrUnwrapCiphertext`: ciphertext length not multiple of 8 bytes.
  - `ErrUnwrapFailed`: unwrap integrity check failed (A register mismatch).
  - `ErrInvalidKey`: AES key length invalid.
- Constants/algorithm details encoded in logic:
  - AES block size (`aes.BlockSize`, 16 bytes).
  - RFC 3394 initial value `A = 0xA6A6A6A6A6A6A6A6`.
  - 6 wrapping/unwrapping rounds.
  - `t` counter computed as `j*n + i + 1` (implemented via loop indices).

**Dependencies**
- `crypto/aes` for block cipher primitive.
- `encoding/binary` for big-endian 64-bit XOR/counter operations.
- `errors` for exported error values.
- No external state, I/O, randomness, or config files.

**Integration role**
- Vendored cryptographic utility under OpenPGP tree.
- Likely called by higher-level OpenPGP packet/key handling code to wrap symmetric key material for transport/storage with asymmetric workflows.
- Self-contained and reusable as a low-level primitive inside vendored crypto stack.

**Risks / edge cases**
- `Unwrap` accepts any ciphertext length multiple of 8, including too-short inputs; for length `< 16`, `nblocks` can be `0` or negative-derived logic, causing rounds to skip and likely fail only at IV check. Functional failure is expected, but explicit minimum-length validation would be clearer.
- Error text typo: `ErrUnwrapCiphertext` says “must by a multiple”.
- Integrity check is only RFC 3394 IV equality, as expected for KW; this is not AEAD and should not be treated as general-purpose authenticated encryption.
- Deterministic wrapping leaks equality of wrapped plaintext under same KEK (inherent to RFC 3394).

**Study notes**
- Implementation closely mirrors RFC 3394 step numbering/comments, making audit against spec straightforward.
- In-place use of `block` and `intermediate` minimizes allocations.
- Counter/XOR uses big-endian 64-bit operations on the MSB half (`A`) exactly per spec.

