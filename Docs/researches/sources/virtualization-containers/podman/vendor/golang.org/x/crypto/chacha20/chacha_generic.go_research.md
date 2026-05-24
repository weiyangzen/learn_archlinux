# Research: sources/virtualization-containers/podman/vendor/golang.org/x/crypto/chacha20/chacha_generic.go

Source group: `group-035795-42bbce4b8bc4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/chacha20/chacha_arm64.go`
- **Purpose:** ARM64 Go shim that binds `Cipher.xorKeyStreamBlocks` to an assembly backend (`xorKeyStreamVX`).
- **Important symbols/config:** `//go:build gc && !purego`; `bufSize = 256` (4 blocks of ChaCha20); `//go:noescape` on asm entrypoint.
- **Dependencies:** `Cipher` state from `chacha_generic.go` (`key`, `nonce`, `counter`) and ARM64 assembly file.
- **Integration role:** Platform-specialized fast path used by `XORKeyStream` for full/multi-block work.
- **Risks:** Correctness depends entirely on ABI/register agreement with assembly signature.
- **Study notes:** Minimal wrapper; all algorithmic behavior is in `chacha_arm64.s`.

### FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/chacha20/chacha_arm64.s`
- **Purpose:** NEON-vectorized ChaCha20 core/XOR routine processing 256-byte chunks (4 blocks) per loop.
- **Important symbols/config:** `NUM_ROUNDS 10` (10 double-rounds = 20 ChaCha rounds); constants table (`"expand 32-byte k"` words); `incRotMatrix` for counter lanes and byte-rotate tables.
- **Dependencies:** Called by `xorKeyStreamVX`; updates shared `counter` pointer; expects lengths aligned by caller for main loop.
- **Integration role:** High-throughput ARM64 backend for `Cipher.xorKeyStreamBlocks`, with counter increment by 4 blocks/iteration.
- **Risks:** Highly nontrivial SIMD lane shuffles/zip steps are fragile; any mismatch breaks keystream. Counter update semantics must remain synchronized with Go-side overflow checks.
- **Study notes:** Read as phases: load state -> 10 double-round loop -> add original state -> transpose lanes -> XOR with source -> store -> increment counter.

### FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/chacha20/chacha_generic.go`
- **Purpose:** Core portable ChaCha20/XChaCha20 implementation, stream state machine, counter handling, and HChaCha20 key derivation.
- **Important symbols/config:**
  - Sizes: `KeySize=32`, `NonceSize=12`, `NonceSizeX=24`, `blockSize=64`.
  - `Cipher` fields: key/counter/nonce, buffered keystream (`buf`, `len`), overflow guard, precompute cache (`p*` fields).
  - API: `NewUnauthenticatedCipher`, `SetCounter`, `XORKeyStream`, `HChaCha20`.
- **Dependencies:** `crypto/cipher`, `encoding/binary`, `math/bits`, `errors`, `golang.org/x/crypto/internal/alias`, plus arch-specific `xorKeyStreamBlocks`.
- **Integration role:** Single source of truth for semantics/safety (overlap checks, overflow panic behavior, buffering) across all architectures.
- **Risks:** Stateful usage hazards (nonce/counter reuse outside this package). `SetCounter` rollback panic is strict; misuse can crash callers. Overflow boundary logic is subtle and security-critical.
- **Study notes:** `XORKeyStream` dispatches to arch path in `bufSize` multiples, then handles remainder with padded buffer; generic block function precomputes counter-independent first-round parts for reuse.

### FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/chacha20/chacha_noasm.go`
- **Purpose:** Fallback for non-asm or `purego` builds; routes block processing to generic implementation.
- **Important symbols/config:** Build tag excludes arm64/s390x/ppc64/ppc64le or requires `!gc`/`purego`; `bufSize = blockSize`.
- **Dependencies:** `xorKeyStreamBlocksGeneric` in generic file.
- **Integration role:** Ensures deterministic portable behavior when no architecture acceleration is available.
- **Risks:** Performance-only downside; functionally safest/clearest path.
- **Study notes:** `bufSize` reduced to 64 keeps remainder logic simple and avoids multi-block asm assumptions.

### FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/chacha20/chacha_ppc64x.go`
- **Purpose:** PPC64/PPC64LE Go shim for VSX assembly routine.
- **Important symbols/config:** `//go:build gc && !purego && (ppc64 || ppc64le)`; `bufSize = 256`; asm entry `chaCha20_ctr32_vsx(out, inp *byte, len int, key *[8]uint32, counter *uint32)`.
- **Dependencies:** `Cipher` state and `chacha_ppc64x.s`.
- **Integration role:** Platform-optimized block XOR invoked by `XORKeyStream` on PPC64.
- **Risks:** Assumes non-empty slices (`&dst[0]`, `&src[0]`); caller currently guarantees this.
- **Study notes:** Very thin dispatch layer; semantics enforced mostly by shared generic wrapper logic.

### FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/chacha20/chacha_ppc64x.s`
- **Purpose:** VSX-optimized ChaCha20 implementation (derived from CRYPTOGAMS/OpenSSL lineage), processing multiple blocks per outer loop.
- **Important symbols/config:** Large constant table (`consts<>`) for sigma words, counter increments, rotate/permutation masks; endian-handling macros `BE_XXBRW_*`; function `chaCha20_ctr32_vsx`.
- **Dependencies:** Go ABI argument layout; called from PPC64 Go shim.
- **Integration role:** Primary high-performance backend for PPC64 family.
- **Risks:** Very high maintenance complexity (macro-heavy, endian branches, tail path stack staging). In this excerpt, one store uses `(OUT)(V10)` while nearby stores use `(OUT)(R10)`, which is suspicious and worth verification against upstream.
- **Study notes:** Structure is: setup constants/state -> inner 20-round loop -> lane reorder/add-original-state -> XOR/store 4 blocks -> tail byte loop for remainder.

### FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/chacha20/chacha_s390x.go`
- **Purpose:** s390x dispatcher selecting vector assembly only when hardware vector facility is present.
- **Important symbols/config:** `haveAsm = cpu.S390X.HasVX`; `bufSize = 256`; runtime branch in `xorKeyStreamBlocks`.
- **Dependencies:** `golang.org/x/sys/cpu` feature detection; asm function `xorKeyStreamVX`; generic fallback.
- **Integration role:** Adds runtime capability gating (not just build-tag gating), preventing illegal instruction use on older s390x CPUs.
- **Risks:** `haveAsm` variable is redundant with direct `cpu.S390X.HasVX` check (minor clarity issue only).
- **Study notes:** Unlike arm64/ppc64 paths, s390x has a runtime feature fallback to generic.

### FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/chacha20/chacha_s390x.s`
- **Purpose:** z/Architecture vector implementation computing 4 ChaCha blocks (256 bytes) in parallel, then XORing with input.
- **Important symbols/config:** Vector constant blob includes byte-swap mask and sigma words; macros `ROUND4`, `PERMUTE`, `ADDV`, `XORV`, `SHUFFLE`; `NUM_ROUNDS 20`.
- **Dependencies:** Requires vector facility (guarded in Go); uses ABI pointers to key/nonce/counter/src/dst.
- **Integration role:** High-speed s390x backend aligned with Go-side `bufSize=256` batching.
- **Risks:** Macro abstraction can obscure subtle lane-order bugs; endianness handling (`BSWAP`, permutes) is correctness-critical.
- **Study notes:** Loop model: initialize CTR lanes (+0..+3), run 20 rounds, shuffle/add original state, XOR/store 4x64-byte blocks, bump CTR by 4, repeat.

### FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/chacha20/xor.go`
- **Purpose:** Utility `addXor` combines keystream word addition and XOR into destination bytes.
- **Important symbols/config:** `unaligned` arch constant enables fast path on `386/amd64/arm64/ppc64le/s390x`.
- **Dependencies:** `runtime.GOARCH`; used by generic block implementation.
- **Integration role:** Hot-path primitive in portable ChaCha block generation/output.
- **Risks:** Low-level byte math must preserve little-endian semantics exactly; divergence between fast/slow paths would be catastrophic.
- **Study notes:** Fast path manually constructs/stores `uint32` to coax efficient unaligned loads/stores; slow path XORs per byte from `a+b`.

