# Research: sources/virtualization-containers/podman/vendor/golang.org/x/crypto/argon2/blamka_generic.go

Source group: `group-035791-6ddba625215d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/argon2/argon2.go`
- **Purpose**: Core Argon2 KDF orchestration (Argon2i via `Key`, Argon2id via `IDKey`) including parameter validation, memory layout, lane/slice scheduling, block processing, and final key extraction.
- **Important symbols/config**
  - `Version = 0x13` (Argon2 v1.3).
  - Modes: `argon2d`, `argon2i`, `argon2id`.
  - Constants: `blockLength=128` (`uint64` words = 1024-byte block), `syncPoints=4`.
  - `deriveKey(...)`: panics if `time < 1` or `threads < 1`; normalizes `memory` to multiples of `syncPoints*threads`; enforces minimum `2*syncPoints*threads`.
  - `initHash(...)`: parameter/domain separation hash using BLAKE2b with LE encoding.
  - `processBlocks(...)`: per-pass/per-slice parallel lane processing using `sync.WaitGroup` and goroutines.
  - `indexAlpha(...)` / `phi(...)`: reference block index selection logic.
- **Dependencies**
  - Stdlib: `encoding/binary`, `sync`.
  - External: `golang.org/x/crypto/blake2b`.
  - Internal: `blake2bHash`, `processBlock`, `processBlockXOR` from sibling files.
- **Integration role**: Main algorithm driver; architecture-specific mixing backend is injected via `processBlock*` build-selected implementations.
- **Risks**
  - API panics on invalid `time/threads` (caller must sanitize untrusted inputs).
  - High memory/CPU costs are deliberate but can cause resource pressure if parameters are mis-set.
  - Concurrency correctness relies on segment synchronization; subtle bugs here would be security-critical.
- **Study notes**
  - Trace flow: `Key/IDKey -> deriveKey -> initHash/initBlocks -> processBlocks -> extractKey`.
  - Compare Argon2i/Argon2id addressing branch in `processSegment` (`data-independent` vs mixed).

### `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/argon2/blake2b.go`
- **Purpose**: Implements Argon2’s variable-length hash function `H'` (`blake2bHash`) used for block initialization and final key extraction.
- **Important symbols/config**
  - Uses BLAKE2b with output-length prefix (`uint32(len(out))` LE).
  - If `len(out) <= 64`, single hash.
  - If longer, iterative chaining: emit 32-byte chunks from intermediate 64-byte digests, then finalize remainder with adjusted digest size.
- **Dependencies**
  - Stdlib: `encoding/binary`, `hash`.
  - External: `golang.org/x/crypto/blake2b`.
- **Integration role**: Utility primitive called by `initBlocks`, `extractKey`, and `initHash` workflow.
- **Risks**
  - Length-dependent logic is subtle; regressions here break KDF test vectors.
  - Ignores constructor errors (`b2, _ := ...`), assuming valid sizes.
- **Study notes**
  - Verify against Argon2 spec `H'` behavior and existing test vectors when modifying.

### `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/argon2/blamka_amd64.go`
- **Purpose**: amd64 optimized block-processing dispatcher using SSE2/SSE4 paths.
- **Important symbols/config**
  - Build tag: `amd64 && gc && !purego`.
  - `init()` sets `useSSE4` via `cpu.X86.HasSSE41`.
  - Declares assembly entry points: `mixBlocksSSE2`, `xorBlocksSSE2`, `blamkaSSE4`.
  - `processBlockSSE(...)` chooses SSE4 blamka or Go generic blamka rounds; then chooses XOR/non-XOR output combine.
- **Dependencies**
  - External: `golang.org/x/sys/cpu`.
  - Internal coupling to `block`, `blockLength`, `blamkaGeneric`.
  - Assembly file `blamka_amd64.s`.
- **Integration role**: Performance backend bound to generic API (`processBlock`, `processBlockXOR`) expected by `argon2.go`.
- **Risks**
  - Arch-specific correctness/perf tradeoffs; CPU feature detection must match assembly requirements.
  - Any mismatch between Go and asm semantics breaks deterministic KDF output.
- **Study notes**
  - Confirm parity with `processBlockGeneric` behavior (including XOR mode) when auditing.

### `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/argon2/blamka_amd64.s`
- **Purpose**: Generated amd64 assembly implementation of Argon2 block mixing/compression primitives.
- **Important symbols/config**
  - Generated file, marked “DO NOT EDIT”.
  - Build tag: `amd64 && gc && !purego`.
  - Exports:
    - `blamkaSSE4` (requires SSE2+SSSE3; performs rounds on 1024-byte block).
    - `mixBlocksSSE2` (out = a xor b xor c pattern).
    - `xorBlocksSSE2` (out ^= a xor b xor c pattern).
  - Includes shuffle constants `c40`, `c48`.
- **Dependencies**
  - Go asm toolchain (`textflag.h` ABI).
  - Called from `blamka_amd64.go`.
- **Integration role**: Hot path acceleration for memory-hard block transform.
- **Risks**
  - Extremely low-level and large; manual edits are unsafe and non-maintainable.
  - CPU-instruction assumptions must stay aligned with runtime feature gating in Go wrapper.
- **Study notes**
  - Treat as generated artifact; review generator/source-of-truth rather than hand-auditing instruction-by-instruction unless debugging a vector mismatch.

### `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/argon2/blamka_generic.go`
- **Purpose**: Portable Go implementation of Argon2 block compression/mixing (`G`-like blamka rounds).
- **Important symbols/config**
  - `useSSE4` global flag shared with amd64 wrapper.
  - `processBlockGeneric(...)`: computes temporary XOR state, runs row then column round structure, writes/XORs result depending on mode.
  - `blamkaGeneric(...)`: core quarter-round-like arithmetic with Argon2’s multiplication-enhanced addition and rotations.
- **Dependencies**
  - Internal only; no external imports.
- **Integration role**: Fallback path and semantic reference for optimized implementations.
- **Risks**
  - Bit-rotation/arithmetic details are security-critical; tiny changes alter outputs.
  - Dual output modes (`xor` true/false) must remain consistent with asm wrappers.
- **Study notes**
  - Use this file as correctness baseline when validating architecture-specific paths.

### `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/argon2/blamka_ref.go`
- **Purpose**: Build-selected reference binding for non-amd64 / purego / non-gc environments.
- **Important symbols/config**
  - Build tag: `!amd64 || purego || !gc`.
  - `processBlock` and `processBlockXOR` delegate directly to `processBlockGeneric`.
- **Dependencies**
  - Internal dependency on `blamka_generic.go`.
- **Integration role**: Ensures `argon2.go` always has `processBlock*` symbols regardless of platform/toolchain.
- **Risks**
  - Performance only (not algorithmic) relative to amd64 asm path.
- **Study notes**
  - Key file for portability matrix; confirms clean abstraction boundary between algorithm driver and block backend.

