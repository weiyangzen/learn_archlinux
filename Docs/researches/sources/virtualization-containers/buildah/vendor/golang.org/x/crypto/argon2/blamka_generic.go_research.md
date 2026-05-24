# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/argon2/blamka_generic.go

Source group: `group-028060-b39162da0c9b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/argon2/argon2.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/argon2/argon2.go)
- **Purpose**: Main Argon2 implementation and public API (`Key` for Argon2i, `IDKey` for Argon2id), including parameter hashing, memory matrix setup, lane/slice processing, and final key extraction.
- **Important symbols/config**:  
  - `Version = 0x13` (Argon2 v1.3).  
  - Modes: `argon2d`, `argon2i`, `argon2id` (internal enum).  
  - `blockLength = 128` (`uint64`s per block = 1024 bytes), `syncPoints = 4`.  
  - `deriveKey(...)` enforces `time>=1`, `threads>=1` (panic otherwise), aligns memory to `syncPoints*threads`, and enforces a minimum of `2*syncPoints*threads`.
  - `processBlocks` launches `threads` goroutines per slice, synchronizing with `WaitGroup`.
  - `indexAlpha`/`phi` implement reference block indexing logic.
- **Dependencies**: `encoding/binary`, `sync`, `golang.org/x/crypto/blake2b`, plus internal `blake2bHash`, `processBlock`, `processBlockXOR`.
- **Integration role**: Orchestrator of the whole KDF; architecture-specific compression path is abstracted behind `processBlock*`.
- **Risks**:
  - Panics on invalid parameters can crash callers if inputs are untrusted.
  - High `memory/time/threads` can cause heavy CPU/RAM consumption (DoS risk if user-controlled).
  - `secret` and `data` are supported internally but not exposed by public wrappers.
  - No explicit memory zeroization of sensitive intermediate buffers.
- **Study notes**:
  - Good file to understand end-to-end Argon2 flow before reading SIMD/backend files.
  - Compare `indexAlpha/phi` with RFC 9106 indexing rules when auditing correctness.

### [sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/argon2/blake2b.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/argon2/blake2b.go)
- **Purpose**: Implements Argon2’s variable-length hash function `H'` on top of BLAKE2b (`blake2bHash`), used both for initial block derivation and final key expansion.
- **Important symbols/config**:
  - Prepends output length (little-endian uint32) to hash input.
  - For `len(out) <= 64`, does single BLAKE2b hash.
  - For longer outputs, iteratively chains hashes and copies 32-byte chunks, with special final digest size logic.
- **Dependencies**: `encoding/binary`, `hash`, `golang.org/x/crypto/blake2b`.
- **Integration role**: Shared primitive for `initBlocks` and `extractKey` in `argon2.go`.
- **Risks**:
  - Correctness depends on subtle length/chunk math; regressions here break KDF compatibility.
  - Ignores hash constructor errors (safe in current usage, but still implicit assumption).
- **Study notes**:
  - Treat as spec-critical: verify against Argon2 `H'` definition when upgrading dependencies.

### [sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/argon2/blamka_amd64.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/argon2/blamka_amd64.go)
- **Purpose**: amd64 optimized block processing dispatcher using SSE2/SSE4 paths.
- **Important symbols/config**:
  - Build tag: `amd64 && gc && !purego`.
  - `init()` sets `useSSE4` based on `x/sys/cpu` feature detection.
  - Declares assembly entrypoints: `mixBlocksSSE2`, `xorBlocksSSE2`, `blamkaSSE4`.
  - `processBlockSSE` chooses full SSE4 transform when available; otherwise uses generic `blamkaGeneric` rounds but still SSE2 block mixing/XOR.
- **Dependencies**: `golang.org/x/sys/cpu`, assembly functions in `blamka_amd64.s`, generic fallback helper in `blamka_generic.go`.
- **Integration role**: Performance-critical backend for `processBlock`/`processBlockXOR` on amd64.
- **Risks**:
  - CPU feature gating must stay correct; mis-detection can crash with illegal instructions.
  - Mixed assembly+Go path increases maintenance/audit complexity.
- **Study notes**:
  - Useful to map public `processBlock*` calls to concrete SIMD behavior.

### [sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/argon2/blamka_amd64.s](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/argon2/blamka_amd64.s)
- **Purpose**: Generated amd64 assembly for Argon2 block mixing/compression routines.
- **Important symbols/config**:
  - Build tag matches amd64 optimized path.
  - Exports `blamkaSSE4`, `mixBlocksSSE2`, `xorBlocksSSE2`.
  - Includes static shuffle constants `c40`, `c48`.
  - `blamkaSSE4` is heavily unrolled SIMD round code over 1024-byte blocks.
- **Dependencies**: Go assembler runtime ABI (`textflag.h`), called from `blamka_amd64.go`.
- **Integration role**: Hot path acceleration for block transformation; directly affects throughput.
- **Risks**:
  - Large generated assembly is hard to review manually; correctness relies on generator and tests.
  - Architecture/compiler-specific constraints (`gc`, SSE requirements) may complicate portability/debugging.
- **Study notes**:
  - Since marked generated, focus review on generator provenance and cross-impl test vectors rather than line-by-line hand-audit.

### [sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/argon2/blamka_generic.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/argon2/blamka_generic.go)
- **Purpose**: Pure Go block processing and the core `blamkaGeneric` round function.
- **Important symbols/config**:
  - `processBlockGeneric(..., xor bool)` performs input xor, then two round phases (row-style then column-style indexing), then combine-back (`out=` vs `out^=` mode).
  - `blamkaGeneric` implements 64-bit ARX-like operations with extra multiply term `2*low32(a)*low32(b)` and rotations (32/24/16/63).
  - Declares package-level `useSSE4` flag used by amd64 dispatcher.
- **Dependencies**: none external.
- **Integration role**: Reference/fallback implementation and partial fallback for amd64 without SSE4.
- **Risks**:
  - Subtle arithmetic/rotation logic; small mistakes would silently break derived keys.
  - Not constant-time in a strict microarchitectural sense, but algorithm mode controls data-dependent access at higher level.
- **Study notes**:
  - Best file to understand algorithm semantics before reading SIMD assembly.

### [sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/argon2/blamka_ref.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/argon2/blamka_ref.go)
- **Purpose**: Build-tagged fallback binding for non-amd64, `purego`, or non-`gc` toolchains.
- **Important symbols/config**:
  - Build tag: `!amd64 || purego || !gc`.
  - `processBlock` and `processBlockXOR` both delegate to `processBlockGeneric`.
- **Dependencies**: `blamka_generic.go`.
- **Integration role**: Ensures portable behavior and deterministic output across unsupported SIMD environments.
- **Risks**:
  - Performance significantly lower than amd64 SIMD path.
- **Study notes**:
  - Key file for understanding how build tags select backend implementations without changing high-level logic.

