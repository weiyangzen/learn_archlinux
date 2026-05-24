# Research: sources/virtualization-containers/moby/vendor/golang.org/x/crypto/chacha20/chacha_generic.go

Source group: `group-034238-8bd484035cf6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/chacha20/chacha_arm64.go`
- **Purpose**: ARM64-specific glue that routes block processing to vectorized assembly.
- **Important symbols/config**:
  - Build tag: `gc && !purego`.
  - `bufSize = 256` (4 ChaCha blocks per batch).
  - `xorKeyStreamVX(...)` declared with `//go:noescape`.
  - `(*Cipher).xorKeyStreamBlocks` calls assembly with `key/nonce/counter` pointers.
- **Dependencies**: Depends on `chacha_arm64.s` symbol `xorKeyStreamVX` and `Cipher` state from `chacha_generic.go`.
- **Integration role**: Selected on ARM64 builds to replace generic block loop for throughput.
- **Risks**: ABI/signature mismatch with assembly would be catastrophic; correctness tied to strict state layout and pointer passing.
- **Study notes**: This file is intentionally minimal; all algorithmic behavior is in assembly.

## `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/chacha20/chacha_arm64.s`
- **Purpose**: NEON/ASIMD ChaCha20 core that processes 256-byte chunks (4 blocks) and XORs with input.
- **Important symbols/config**:
  - `NUM_ROUNDS 10` => 20 ChaCha rounds via double-round loop.
  - Uses `constants` (`expand 32-byte k`) and `incRotMatrix` (counter increments + byte-rotation tables).
  - Updates counter via `ADD $4, R20` then stores back to `*counter`.
- **Dependencies**: Called only through Go wrapper; assumes input length is compatible with 256-byte batching (enforced by higher-level code).
- **Integration role**: High-performance backend for `Cipher.xorKeyStreamBlocks` on ARM64.
- **Risks**:
  - Heavy use of raw opcodes (`WORD`) and vector lane shuffles is maintenance-hostile.
  - Counter handling must stay aligned with generic overflow checks; local code only increments, does not enforce overflow safety itself.
- **Study notes**: Good file to map against RFC quarter-round order; vector transpose (`VZIP*`) section is key to understanding 4-way parallel layout.

## `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/chacha20/chacha_generic.go`
- **Purpose**: Portable ChaCha20/XChaCha20 implementation, state machine, API surface, and safety checks.
- **Important symbols/config**:
  - Public constants: `KeySize=32`, `NonceSize=12`, `NonceSizeX=24`, `blockSize=64`.
  - `Cipher` holds key/counter/nonce, buffered keystream (`buf`,`len`), overflow guard, and precomputed round values (`p*`).
  - `NewUnauthenticatedCipher` handles both ChaCha20 and XChaCha20 (via `HChaCha20`).
  - `SetCounter` prevents rollback; `XORKeyStream` enforces dst/src overlap rules and counter overflow panic.
  - `xorKeyStreamBlocksGeneric` implements core rounds and increments counter per block.
- **Dependencies**:
  - `crypto/cipher`, `encoding/binary`, `math/bits`, `errors`.
  - `golang.org/x/crypto/internal/alias` for overlap detection.
  - Arch-specific `xorKeyStreamBlocks` implementations via per-arch files.
- **Integration role**: Canonical logic and fallback path; assembly backends plug into this buffering/overflow framework.
- **Risks**:
  - Stream cipher misuse risk is documented (no authentication).
  - Counter exhaustion is fatal by design (`panic`), so callers must rotate nonce/key before `2^32` blocks.
  - `SetCounter` semantics depend on buffered state; misuse can panic.
- **Study notes**: This is the reference behavior; any assembly path must be validated against this file’s state transitions and overflow policy.

## `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/chacha20/chacha_noasm.go`
- **Purpose**: Non-assembly fallback selector.
- **Important symbols/config**:
  - Build tag excludes arm64/s390x/ppc64/ppc64le or enables on `!gc`/`purego`.
  - `bufSize = blockSize` (single-block batching).
  - `xorKeyStreamBlocks` delegates to `xorKeyStreamBlocksGeneric`.
- **Dependencies**: `blockSize` and generic core from `chacha_generic.go`.
- **Integration role**: Guarantees functional implementation when optimized asm is unavailable.
- **Risks**: Lower throughput only; no special correctness risk beyond generic path.
- **Study notes**: `bufSize` difference is important for buffering behavior and performance characteristics.

## `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/chacha20/chacha_ppc64x.go`
- **Purpose**: PPC64/PPC64LE Go wrapper for VSX assembly implementation.
- **Important symbols/config**:
  - Build tag: `gc && !purego && (ppc64 || ppc64le)`.
  - `bufSize = 256`.
  - Exports `chaCha20_ctr32_vsx(...)` with `//go:noescape`.
- **Dependencies**: `chacha_ppc64x.s` and `Cipher` state.
- **Integration role**: Architecture dispatch hook for high-throughput PPC vector path.
- **Risks**: Assumes non-empty `dst/src` (`&dst[0]`, `&src[0]`); caller must satisfy invariants (done in generic `XORKeyStream`).
- **Study notes**: Mirrors ARM64 pattern: tiny wrapper + all logic in assembly.

## `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/chacha20/chacha_ppc64x.s`
- **Purpose**: VSX ChaCha20 CTR32 implementation (cryptogams-derived) for PPC64 family.
- **Important symbols/config**:
  - Large `consts<>` table includes ChaCha constants, counter increments, byte-permute masks.
  - Handles endianness via `BE_XXBRW_*` macros on big-endian `ppc64`.
  - Main symbol: `chaCha20_ctr32_vsx`; updates counter at end by processed 64-byte blocks.
  - Contains dedicated tail path for non-multiple-of-64 lengths.
- **Dependencies**: Called from Go wrapper; relies on Go assembler macros/instructions and ABI register conventions.
- **Integration role**: Vectorized backend, processing multiple blocks per outer loop with per-platform endian adaptation.
- **Risks**:
  - Assembly complexity is high; portability and reviewability are limited.
  - One instruction in snippet uses `(OUT)(V10)` where surrounding code uses `(OUT)(R10)`; this inconsistency is worth verifying against upstream source/toolchain acceptance.
- **Study notes**: Trace flow in three phases: state init, round loop, post-round shuffle/XOR/store; endian macros are central for correctness on `ppc64` (big-endian).

## `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/chacha20/chacha_s390x.go`
- **Purpose**: s390x runtime dispatch between vector assembly and generic implementation.
- **Important symbols/config**:
  - Build tag: `gc && !purego`.
  - `haveAsm = cpu.S390X.HasVX`.
  - `bufSize = 256`.
  - `xorKeyStreamVX` must only run when vector facility exists.
- **Dependencies**: `golang.org/x/sys/cpu` feature detection; assembly symbol in `chacha_s390x.s`.
- **Integration role**: Safe capability gating on s390x hardware; preserves correctness on non-VX CPUs.
- **Risks**: Feature detection mismatch would crash or corrupt; code mitigates by runtime branch to generic path.
- **Study notes**: Unlike ARM64/PPC wrappers, this path includes runtime CPU feature check in method body.

## `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/chacha20/chacha_s390x.s`
- **Purpose**: s390x vector-facility ChaCha20, computing 4 blocks in parallel (256 bytes).
- **Important symbols/config**:
  - Global constants include byte-swap mask and ChaCha constants.
  - Macroized core: `ROUND4`, `PERMUTE`, `ADDV`, `XORV`, `SHUFFLE`.
  - `NUM_ROUNDS 20` with loop count `NUM_ROUNDS/2`.
  - Counter vector initialized from `*counter`, incremented by `[0..3]` lanes and then by 4 each batch; final counter persisted via `VSTEF`.
- **Dependencies**: Invoked only when `HasVX`; depends on Go asm headers (`go_asm.h`, `textflag.h`).
- **Integration role**: s390x accelerated backend aligned to 256-byte `bufSize`.
- **Risks**:
  - Macro-heavy assembly is difficult to audit for subtle lane-order mistakes.
  - Assumes input length matches caller batching contract.
- **Study notes**: The `SHUFFLE`+`PERMUTE(BSWAP,...)` steps are the key to understanding vector lane layout and memory byte order.

## `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/chacha20/xor.go`
- **Purpose**: Helper to XOR plaintext with `(state_word + initial_word)` in little-endian order.
- **Important symbols/config**:
  - `unaligned` arch whitelist (`386`, `amd64`, `arm64`, `ppc64le`, `s390x`).
  - `addXor(dst, src, a, b)` has two paths: unaligned-load/store optimized path and byte-wise portable path.
- **Dependencies**: `runtime.GOARCH`.
- **Integration role**: Used by generic block function for final keystream mixing/output.
- **Risks**:
  - Performance depends on compiler optimizing unaligned path as intended.
  - Correctness relies on little-endian assembly of `v`; implementation is explicit and straightforward.
- **Study notes**: Micro-optimization shim with clear fallback; comments reference compiler behavior concerns (`issue #25111`).

