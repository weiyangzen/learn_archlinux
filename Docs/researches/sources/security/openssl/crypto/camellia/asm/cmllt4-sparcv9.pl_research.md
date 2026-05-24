# Research: sources/security/openssl/crypto/camellia/asm/cmllt4-sparcv9.pl

Source group: `group-026836-b4f4137ac0f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/camellia/asm/cmll-x86.pl`

**Purpose**
- Perl/perlasm generator for 32-bit x86 Camellia assembly in OpenSSL.
- Emits block encrypt/decrypt, key schedule generation, and CBC mode routines, plus OpenSSL-compatible wrappers.

**Important symbols/configuration**
- `$OPENSSL=1` enables OpenSSL API entry points (`Camellia_encrypt`, `Camellia_decrypt`, `Camellia_set_key`).
- Core routines: `_x86_Camellia_encrypt`, `_x86_Camellia_decrypt`, `Camellia_Feistel`, `Camellia_Ekeygen`.
- Key schedule metadata: `key[272]` stores `grandRounds` (3 for 128-bit, 4 for 192/256-bit).
- S-box layout is interleaved (`Camellia_SBOX` with offsets `SBOX1_1110/SBOX4_4404/SBOX2_0222/SBOX3_3033`) for code-size/perf balance.
- Stack frame is manually placed with modulo-1024 alignment to reduce cache-set conflicts with key schedule.

**Dependencies**
- Requires `x86asm.pl` from OpenSSL perlasm.
- Uses generated static tables `Camellia_SIGMA` and `Camellia_SBOX`.
- Assumes OpenSSL CAMELLIA key-table layout and ABI conventions.

**Integration role**
- Architecture-optimized backend for x86 builds, bridging legacy V1 API and newer “Rounds” API.
- CBC path includes in-place and out-of-place handling and tail handling logic.

**Risks**
- Hard-coded offsets and frame layout are brittle against struct/ABI changes.
- Complex tail/in-place CBC paths are high-risk for subtle correctness regressions.
- Table-based lookups are performance-focused but non-constant-memory-access by design.

**Study notes**
- Validate round/key transitions by tracing `Camellia_Feistel` calls in encrypt/decrypt loops.
- Cross-check key schedule slot usage in `_saveround/_loadround/_rotl128`.
- If auditing behavior, focus first on CBC tail branches and `grandRounds` derivation.

---

## `sources/security/openssl/crypto/camellia/asm/cmll-x86_64.pl`

**Purpose**
- Perl generator for x86_64 Camellia assembly (AT&T syntax output via translator), including block ops, key setup, CBC mode, and optional Win64 SEH metadata.

**Important symbols/configuration**
- Argument parsing selects `$flavour`, `$output`, and `$win64` mode.
- Uses `x86_64-xlate.pl` for final assembly emission.
- Core routines: `_x86_64_Camellia_encrypt`, `_x86_64_Camellia_decrypt`, `Camellia_Ekeygen`, `Camellia_cbc_encrypt`.
- V1 compatibility shims: `Camellia_EncryptBlock` / `Camellia_DecryptBlock`.
- Interleaved S-box table `.LCamellia_SBOX` and sigma constants `.LCamellia_SIGMA`.
- Non-`shld` 128-bit rotation path (`_rotl128`) is preferred for microarchitectural performance.

**Dependencies**
- Requires `x86_64-xlate.pl`.
- Depends on OpenSSL key schedule layout (`grandRounds` at offset 272).
- On Win64, depends on unwind runtime (`__imp_RtlVirtualUnwind`) and emits `.pdata/.xdata`.

**Integration role**
- Main x86_64 Camellia backend used by OpenSSL low-level cipher paths.
- Handles cross-platform ABI differences (SysV vs Win64) and exception-unwind integration.

**Risks**
- Win64 exception handlers must stay synchronized with prologue/epilogue labels and stack choreography.
- Hard-coded offsets and register contracts are fragile under structural changes.
- CBC tail/copy logic uses low-level `rep movsb` paths; easy area for edge-case bugs.

**Study notes**
- Review generated unwind boundaries (`.L*_prologue/.L*_epilogue`) when changing function layout.
- Compare encrypt/decrypt loop symmetry around FL/FLINV placement and key traversal direction.
- For regressions, verify key schedule slot mapping before instruction-level tuning.

---

## `sources/security/openssl/crypto/camellia/asm/cmllt4-sparcv9.pl`

**Purpose**
- SPARC T4-specific Camellia assembly generator using SPARC crypto instructions/macros for high-throughput encrypt/decrypt, key setup, and mode implementations.

**Important symbols/configuration**
- `$::evp=1` controls exported interface style.
  - `1`: EVP-oriented mode implementations (including CTR via shared mode helpers).
  - `0`: also emits classic OpenSSL-compatible `Camellia_encrypt/decrypt/set_key/cbc_encrypt`.
- Primary routines: `cmll_t4_encrypt`, `cmll_t4_decrypt`, `cmll_t4_set_key`.
- Includes dedicated 1x/2x interleave helpers for 128/256-bit paths (`_cmll128_*`, `_cmll256_*`).
- Uses SPARC floating-point/crypto ops (`camellia_f`, `camellia_fl`, `camellia_fli`) and alignment-aware load/store paths.

**Dependencies**
- Requires `sparcv9_modes.pl` and `arch/sparc_arch.h`.
- Relies on mode generator helpers: `alg_cbc_encrypt_implement`, `alg_cbc_decrypt_implement`, `alg_ctr32_implement`.
- Uses local `SIGMA` constants and OpenSSL-compatible key schedule layout (`rounds` stored at key+272).

**Integration role**
- Hardware-accelerated Camellia backend for SPARC T4/T4-capable builds.
- Shares mode framework with AES-oriented SPARC code for reuse and consistency.

**Risks**
- Highly platform-specific; unusable outside SPARC T4-compatible environments.
- Alignment and partial-store paths are intricate and error-prone if modified.
- Key schedule code is offset-dense and difficult to validate without vector tests.

**Study notes**
- Start with `cmll_t4_set_key` to map schedule layout, then follow load helpers used by mode kernels.
- Compare 1x vs 2x interleave helpers to understand throughput tradeoffs noted in header comments.
- If changing `$::evp`, re-verify exported symbols and ABI compatibility paths.

