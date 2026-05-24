# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/blake2b/blake2bAVX2_amd64.go

Source group: `group-028062-aacc6eb8d1ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/blake2b/blake2b.go`
- **Purpose:** Main BLAKE2b API and state machine (`Sum*`, `New*`, streaming `digest`, state marshal/unmarshal).
- **Important symbols/config:** `BlockSize=128`, `Size=64`, `Size384`, `Size256`, IV constants, `errKeySize`, `errHashSize`, `digest` fields (`h`, counters `c`, buffer, key state), marshaling `magic="b2b"`.
- **Dependencies:** `encoding/binary`, `errors`, `hash`; compression is delegated to `hashBlocks(...)` (arch-specific or generic).
- **Integration role:** Central implementation used by fixed-size hashes, keyed MAC mode, and as the base primitive for BLAKE2X (`blake2x.go`).
- **Risks/edge cases:** `UnmarshalBinary` validates framing but trusts embedded `size`/`offset` values; keyed states cannot be marshaled; key bytes persist in struct memory (no zeroization); final-block counter math is subtle and correctness-critical.
- **Study notes:** Parameter block bits are injected via `h[0]` XOR in `Reset`/`checkSum`; `Write` intentionally leaves one final block uncompressed until finalize.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/blake2b/blake2bAVX2_amd64.go`
- **Purpose:** amd64 runtime dispatch to SIMD compression backends.
- **Important symbols/config:** Build tag `amd64 && gc && !purego`; globals `useAVX2/useAVX/useSSE4`; `init()` probes CPU features via `x/sys/cpu`.
- **Dependencies:** `golang.org/x/sys/cpu`; assembly entry points `hashBlocksAVX2`, `hashBlocksAVX`, `hashBlocksSSE4`; fallback `hashBlocksGeneric`.
- **Integration role:** Single selector used by `blake2b.go`/`blake2x.go` through `hashBlocks`.
- **Risks/edge cases:** Correctness depends on feature detection and matching assembly requirements; global flags are process-wide and fixed after init.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/blake2b/blake2bAVX2_amd64.s`
- **Purpose:** Generated high-performance amd64 SIMD compression implementations for AVX2 and AVX.
- **Important symbols/config:** `TEXT ·hashBlocksAVX2`, `TEXT ·hashBlocksAVX`; large unrolled round logic; constant tables (`AVX2_c40/c48`, `AVX2_iv*`, `AVX_c40/c48`, `AVX_iv*`).
- **Dependencies:** Called only via dispatcher in `blake2bAVX2_amd64.go`; uses Go assembler + raw `BYTE` opcodes for some instructions.
- **Integration role:** Hot-path compressor for block processing on capable x86_64 CPUs.
- **Risks/edge cases:** Very hard to audit manually; generated file must stay in sync with algorithm/reference; assembler/toolchain/CPU-instruction compatibility is critical.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/blake2b/blake2b_amd64.s`
- **Purpose:** Generated SSE4/SSSE3 compression backend (`hashBlocksSSE4`) for amd64.
- **Important symbols/config:** Build tag `amd64 && gc && !purego`; `TEXT ·hashBlocksSSE4`; constant tables `iv*`, `c40`, `c48`.
- **Dependencies:** Invoked by runtime dispatch layer when SSE4 path is selected.
- **Integration role:** Mid-tier optimized path when AVX2/AVX are unavailable.
- **Risks/edge cases:** Same generated-assembly maintainability risk; correctness/security depend on exact parity with generic round function.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/blake2b/blake2b_generic.go`
- **Purpose:** Portable reference compression function used as fallback and correctness baseline.
- **Important symbols/config:** `precomputed [12][16]byte` (sigma-derived message schedule), `hashBlocksGeneric`, 128-byte block counter handling (`c0/c1`), 12-round G-function sequence using `bits.RotateLeft64`.
- **Dependencies:** `encoding/binary` for little-endian message words; `math/bits` rotations; IV from `blake2b.go`.
- **Integration role:** Used on non-optimized platforms and as fallback from optimized dispatch.
- **Risks/edge cases:** Performance is lower than SIMD paths; round logic is dense and sensitive to any ordering/rotation mistake.
- **Study notes:** Last two `precomputed` rows intentionally repeat first two (BLAKE2b’s 12-round schedule pattern).

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/blake2b/blake2b_ref.go`
- **Purpose:** Build-tag fallback stub binding `hashBlocks` to `hashBlocksGeneric`.
- **Important symbols/config:** Build tag `!amd64 || purego || !gc`.
- **Dependencies:** Only `hashBlocksGeneric`.
- **Integration role:** Ensures package compiles and runs correctly on unsupported/non-assembly configurations.
- **Risks/edge cases:** None beyond generic-path performance.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/blake2b/blake2x.go`
- **Purpose:** Implements BLAKE2Xb variable-length output (XOF) on top of BLAKE2b.
- **Important symbols/config:** `XOF` interface, `OutputLengthUnknown=0`, sentinel `magicUnknownOutputLength=2^32-1`, hard cap `maxOutputLength=(2^32)*64` (256 GiB), `xof` state (`cfg`, `root`, `block`, `nodeOffset`, `readMode`).
- **Dependencies:** `encoding/binary`, `errors`, `io`; reuses `digest` internals (`finalize`, `initConfig`, `Write`).
- **Integration role:** Extends fixed-output hash into streaming arbitrary-length output, including keyed mode.
- **Risks/edge cases:** `Write` after `Read` panics by design; unknown-length mode is bounded; config/counter math is nuanced; comment says key must be `<=32` bytes while code allows up to `Size` (`64`) via `len(key) > Size` check (doc/code mismatch to verify).
- **Study notes:** First `Read` finalizes root hash, then derives output blocks by hashing root with per-node config (`nodeOffset` increments per block).

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/blake2b/go125.go`
- **Purpose:** Go 1.25+ compile-time interface assertion.
- **Important symbols/config:** Build tag `go1.25`; `var _ hash.XOF = (*xof)(nil)`.
- **Dependencies:** Standard `hash` package’s `hash.XOF`.
- **Integration role:** Ensures this package’s `xof` matches stdlib XOF contract on newer toolchains.
- **Risks/edge cases:** Build-version gated; no runtime behavior.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/blake2b/register.go`
- **Purpose:** Registers BLAKE2b variants in `crypto` hash registry during init.
- **Important symbols/config:** `crypto.RegisterHash` for `BLAKE2b_256`, `_384`, `_512`; constructors wrap `New*`.
- **Dependencies:** `crypto`, `hash`, local constructors.
- **Integration role:** Enables consumers to obtain these hashes through generic `crypto.Hash` APIs.
- **Risks/edge cases:** Constructor errors are ignored, but with fixed valid sizes and nil keys these calls are expected to succeed.

