# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/chacha20/chacha_generic.go

Source group: `group-028065-39bb49325565`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/chacha20/chacha_arm64.go`
- **Purpose:** Go stub wiring `Cipher.xorKeyStreamBlocks` to the ARM64 vectorized assembly implementation.
- **Important symbols/config:** `bufSize = 256` (4 ChaCha blocks at once), `//go:build gc && !purego`, `xorKeyStreamVX(...)` declared `//go:noescape`.
- **Dependencies:** Paired with `chacha_arm64.s`; relies on `Cipher` state (`key`, `nonce`, `counter`) from generic code.
- **Integration role:** Architecture-specific fast path selected at build time for ARM64 with gc compiler.
- **Risks:** ABI/signature mismatch with assembly would silently corrupt output/counter handling.
- **Study notes:** `bufSize` contract is central: higher layer assumes block processor consumes multiples of this.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/chacha20/chacha_arm64.s`
- **Purpose:** NEON-based ChaCha20 core + XOR routine processing 256 bytes per loop.
- **Important symbols/config:** `NUM_ROUNDS=10` (10 double-rounds = 20 rounds), constants table (`"expand 32-byte k"` words), `incRotMatrix` for counter lanes and byte-rotation tables.
- **Dependencies:** Called by `xorKeyStreamVX` declaration in Go file; uses Go assembler ARM64 conventions and `textflag.h`.
- **Integration role:** Updates `*counter` by `+4` per 256-byte chunk; emits ciphertext/plaintext XOR directly.
- **Risks:** Highly sensitive to register choreography and end-condition math (`R12`/length masks). Any off-by-one/counter update bug breaks correctness/security.
- **Study notes:** Implements 4 parallel blocks: loads counter broadcast + lane increments, does transpose (`VZIP*`) before XOR/stores.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/chacha20/chacha_generic.go`
- **Purpose:** Portable ChaCha20/XChaCha20 implementation, API surface, state management, and fallback block function.
- **Important symbols/config:** `KeySize=32`, `NonceSize=12`, `NonceSizeX=24`, `blockSize=64`; `Cipher` fields include buffered keystream (`buf`, `len`), overflow guard, precompute cache (`p*`).
- **Dependencies:** `crypto/cipher`, `encoding/binary`, `math/bits`, `golang.org/x/crypto/internal/alias`; arch files provide `xorKeyStreamBlocks`.
- **Integration role:** Core control plane: validates sizes, handles XChaCha key derivation (`HChaCha20`), enforces overlap/counter safety, chooses full-buffer vs partial paths.
- **Risks:**  
  - Stream cipher misuse risk is documented (no authentication).  
  - Counter overflow panics by design; callers must manage nonce/counter lifecycle.  
  - `SetCounter` semantics depend on buffered state; misuse can panic.
- **Study notes:** Performance trick: caches 3/4 of first round independent of counter for generic path; partial tails are padded to `bufSize`.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/chacha20/chacha_noasm.go`
- **Purpose:** Non-assembly fallback for unsupported arch/toolchain or `purego`.
- **Important symbols/config:** Build tag excludes `arm64/s390x/ppc64/ppc64le` asm cases; sets `bufSize = blockSize` (64).
- **Dependencies:** Calls `xorKeyStreamBlocksGeneric`.
- **Integration role:** Guarantees functional portability and simplifies tail behavior to single-block buffering.
- **Risks:** Throughput drop vs SIMD implementations.
- **Study notes:** `bufSize` shrink changes batching behavior in shared `XORKeyStream` logic.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/chacha20/chacha_ppc64x.go`
- **Purpose:** PPC64/PPC64LE Go stub for VSX assembly implementation.
- **Important symbols/config:** `bufSize=256`; `chaCha20_ctr32_vsx(out, inp *byte, len int, key *[8]uint32, counter *uint32)`.
- **Dependencies:** Bound to `chacha_ppc64x.s`.
- **Integration role:** Fast path for gc builds on PPC64 family.
- **Risks:** Raw pointer entrypoint assumes non-empty slices and correct lengths from caller (`XORKeyStream` invariants).
- **Study notes:** Counter is passed by pointer and mutated in asm, aligning with generic state model.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/chacha20/chacha_ppc64x.s`
- **Purpose:** VSX ChaCha20 implementation (cryptogams-derived) processing multiple blocks with vector permute/rotate ops.
- **Important symbols/config:** Large `consts<>` table (sigma words, increments, permute masks), big-endian conditional byte-swap macros (`BE_XXBRW_*`), `TEXT ... NOSPLIT`.
- **Dependencies:** Called by `chaCha20_ctr32_vsx`; uses `textflag.h` and PPC64 vector instructions.
- **Integration role:** Performs round function, XOR with input, block-loop/tail handling, and writes back incremented counter.
- **Risks:**  
  - Assembly complexity + endian conditionals create high maintenance risk.  
  - In the provided snippet, one store uses `(OUT)(V10)` while surrounding code uses `(OUT)(R10)`; if real, this is a correctness/build-risk hotspot.
- **Study notes:** Tail path spills generated keystream to stack, byte-copies remaining length, then zeroes spilled vectors.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/chacha20/chacha_s390x.go`
- **Purpose:** s390x dispatcher: use vector asm when hardware VX facility is present, otherwise generic path.
- **Important symbols/config:** `haveAsm = cpu.S390X.HasVX`, `bufSize=256`, build tag `gc && !purego`.
- **Dependencies:** `golang.org/x/sys/cpu` feature detection; `xorKeyStreamVX` in s390x assembly.
- **Integration role:** Runtime capability gating (not just compile-time arch gating).
- **Risks:** Divergence between `haveAsm` variable and direct check usage could confuse maintainers (both effectively same source of truth here).
- **Study notes:** This file is the only arch path here doing runtime fallback inside arch-specific build.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/chacha20/chacha_s390x.s`
- **Purpose:** s390x vector ChaCha20 implementation computing 4 blocks (256 bytes) per iteration.
- **Important symbols/config:** Macroized round pipeline (`ROUND4`), permutation/shuffle helpers, constants table includes byte-swap mask and sigma constants, `NUM_ROUNDS=20`.
- **Dependencies:** Go asm headers (`go_asm.h`, `textflag.h`), called by Go stub.
- **Integration role:** Maintains vectorized counter lanes, shuffles state back to block layout, XORs with plaintext, updates scalar counter word.
- **Risks:** Macro-heavy assembly is hard to audit; correctness hinges on endian swaps and shuffle macros.
- **Study notes:** Uses `VSTEF $0, CTR, (R7)` to persist updated counter after loop; length loop expects exact 256-byte batching from caller.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/chacha20/xor.go`
- **Purpose:** Helper `addXor` to combine ChaCha state words with plaintext bytes in little-endian form.
- **Important symbols/config:** `unaligned` arch whitelist controls fast byte-pack/unpack path vs generic bytewise XOR path.
- **Dependencies:** `runtime.GOARCH` only.
- **Integration role:** Used by generic block function for each 32-bit word output.
- **Risks:** Arch list must stay accurate with compiler/codegen assumptions; wrong assumptions can hurt performance (typically not correctness).
- **Study notes:** Fast path intentionally manual to encourage unaligned 32-bit load/store optimization (historic compiler workaround).

