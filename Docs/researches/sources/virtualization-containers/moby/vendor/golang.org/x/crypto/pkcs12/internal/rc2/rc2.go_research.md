# Research: sources/virtualization-containers/moby/vendor/golang.org/x/crypto/pkcs12/internal/rc2/rc2.go

Source group: `group-034252-0df4d02c927f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/pkcs12/internal/rc2/rc2.go`

### Purpose
Implements the RC2 block cipher (8-byte block) for Go’s `cipher.Block` interface, including key expansion with configurable effective key length (`t1`), block `Encrypt`, and `Decrypt`.

### Important Symbols / Configuration
- `const BlockSize = 8`: RC2 block size in bytes.
- `type rc2Cipher struct { k [64]uint16 }`: expanded working key (64 16-bit words).
- `New(key []byte, t1 int) (cipher.Block, error)`: constructs cipher using `expandKey`; currently always returns `nil` error.
- `piTable [256]byte`: fixed RC2 permutation table used in key schedule.
- `expandKey(key, t1)`: RC2 key expansion:
  - Expands key material to 128 bytes.
  - Applies effective-key-length reduction via `t1`, `t8`, `tm`.
  - Produces 64 little-endian 16-bit words.
- `Encrypt` / `Decrypt`:
  - Operate on four 16-bit registers (`r0..r3`).
  - Implement RC2 mix/mash and inverse unmix/unmash rounds with data-dependent key indexing (`k[r?&63]`).

### Dependencies
- Standard library only:
  - `crypto/cipher` (`cipher.Block` contract),
  - `encoding/binary` (little-endian loads/stores),
  - `math/bits` (16-bit rotations).

### Integration Role
Vendored as an internal primitive under PKCS#12 path (`.../pkcs12/internal/rc2`), likely used to handle legacy PKCS#12 RC2-encrypted content in Moby’s vendored crypto stack.

### Risks / Caveats
- `New` has `TODO` for key-length validation; malformed inputs are not rejected.
- No bounds checks on `src`/`dst`; slices shorter than 8 bytes will panic.
- No overlap checks between `src`/`dst` (behavior depends on caller discipline).
- RC2 is legacy/weak by modern standards; should be compatibility-only, not new design.
- `t1` handling relies on bit math with no explicit range checks; extreme/invalid `t1` values may cause undefined/unsafe behavior expectations.

### Study Notes
- Round structure matches RFC 2268 style: grouped mixing phases with two mash steps.
- Decrypt correctly mirrors encrypt by reverse order, inverse rotations, and subtraction.
- Endianness is explicitly little-endian throughout (important for test vector matching).

