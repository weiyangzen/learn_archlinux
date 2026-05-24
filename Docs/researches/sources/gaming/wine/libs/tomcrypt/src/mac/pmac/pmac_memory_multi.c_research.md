# Research: sources/gaming/wine/libs/tomcrypt/src/mac/pmac/pmac_memory_multi.c

Source group: `group-020211-7d747dbbe7cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/tomcrypt/src/mac/pmac/pmac_done.c`
- **Purpose:** Finalizes PMAC state, applies final-block rule (full block vs padded partial), encrypts checksum, writes tag.
- **Important symbols/config:** `pmac_done`, `state->buflen/block_len/block/checksum/Lr`, `*outlen` truncation behavior, `LTC_CLEAN_STACK`.
- **Dependencies:** `cipher_is_valid`, `cipher_descriptor[idx].ecb_encrypt`, `cipher_descriptor[idx].done`, `LTC_ARGCHK`.
- **Integration role:** Terminal step after `pmac_process`; also used by `pmac_memory` and `pmac_memory_multi`.
- **Risks:** Silent tag truncation if caller provides small `*outlen` (no error, just shorter tag); mutates state and calls cipher `done`, so state reuse after finalize is unsafe.
- **Study notes:** Verify caller policy on minimum tag size; confirm all call sites treat truncated tags as intentional.

### `sources/gaming/wine/libs/tomcrypt/src/mac/pmac/pmac_init.c`
- **Purpose:** Initializes PMAC context, sets cipher key schedule, computes `L`, `Ls[0..31]` (doublings), and `Lr` (division by `x`).
- **Important symbols/config:** `polys[]` reduction constants for block sizes 8 and 16; `pmac->Ls`, `pmac->Lr`, `pmac->Li`, `pmac->checksum`, `pmac->block_index=1`; guarded by `LTC_PMAC` and `LTC_FAST`.
- **Dependencies:** `cipher_descriptor[cipher].block_length/setup/ecb_encrypt`, `XMALLOC/XFREE`, `zeromem`, `XMEMCPY`.
- **Integration role:** Required constructor for all PMAC flows before any `pmac_process`.
- **Risks:** Rejects unsupported block lengths (only 8/16 via `polys`); temporary `L` allocation failure returns `CRYPT_MEM`; correctness depends on polynomial constants and bit-shift logic.
- **Study notes:** Cross-check polynomial constants against PMAC spec and test vectors; inspect `pmac_state` dimensions for `Ls` bounds consistency.

### `sources/gaming/wine/libs/tomcrypt/src/mac/pmac/pmac_memory.c`
- **Purpose:** One-shot PMAC API for a single contiguous input buffer.
- **Important symbols/config:** `pmac_memory`, local heap `pmac_state`, `LBL_ERR` cleanup path.
- **Dependencies:** `pmac_init`, `pmac_process`, `pmac_done`, `XMALLOC/XFREE`, optional `zeromem` under `LTC_CLEAN_STACK`.
- **Integration role:** Convenience wrapper over streaming API.
- **Risks:** No streaming reuse (always alloc/free); error propagation is straightforward but caller must inspect returned `err`.
- **Study notes:** Good reference for minimal correct PMAC call order.

### `sources/gaming/wine/libs/tomcrypt/src/mac/pmac/pmac_memory_multi.c`
- **Purpose:** One-shot PMAC over variadic `(ptr,len)` segments terminated by `(NULL, x)`.
- **Important symbols/config:** `pmac_memory_multi`, `va_list args`, sentinel protocol `(NULL, don't-care)`.
- **Dependencies:** Same core PMAC functions plus `<stdarg.h>`.
- **Integration role:** Convenience API for fragmented input without manual streaming loop.
- **Risks:** `va_end(args)` is called on the error path even if `va_start` was never reached (if `pmac_init` fails), which is undefined behavior in C; variadic API is type-fragile at call sites.
- **Study notes:** Cleanup structure should guard `va_end` with a “started” flag; this is the main correctness hotspot in this file.

### `sources/gaming/wine/libs/tomcrypt/src/mac/pmac/pmac_ntz.c`
- **Purpose:** Returns number of trailing zero bits (`ntz`) for PMAC block-index scheduling.
- **Important symbols/config:** `pmac_ntz(unsigned long x)`, explicit mask `x &= 0xFFFFFFFFUL`.
- **Dependencies:** Called by `pmac_shift_xor`.
- **Integration role:** Selects which precomputed `Ls[y]` offset to XOR into `Li`.
- **Risks:** `x==0` causes infinite loop; masked-to-32-bit behavior intentionally caps effective domain to 32-bit semantics.
- **Study notes:** Safe in normal flow while `block_index` stays nonzero; overflow-to-zero edge should be documented/guarded for extreme message lengths.

### `sources/gaming/wine/libs/tomcrypt/src/mac/pmac/pmac_process.c`
- **Purpose:** Incrementally absorbs input, processes full blocks with PMAC offset update + block cipher, accumulates checksum.
- **Important symbols/config:** `pmac_process`, local `Z[MAXBLOCKSIZE]`, `pmac_shift_xor`, `pmac->buflen/block_len/block/checksum/Li`; `LTC_FAST` optimized path.
- **Dependencies:** `cipher_is_valid`, `cipher_descriptor[idx].ecb_encrypt`, `XMEMCPY`, `MIN`.
- **Integration role:** Core streaming update function used by both one-shot wrappers and potential incremental callers.
- **Risks:** `LTC_FAST` branch is hardcoded to 16-byte chunking, potentially incompatible with 8-byte block ciphers; alias/alignment assumptions in fast pointer casts.
- **Study notes:** Validate fast-path behavior for non-128-bit block ciphers; ensure test coverage includes partial-block boundaries and multi-call streaming.

### `sources/gaming/wine/libs/tomcrypt/src/mac/pmac/pmac_shift_xor.c`
- **Purpose:** Updates PMAC offset state `Li` by XORing the appropriate `Ls[ntz(block_index)]`.
- **Important symbols/config:** `pmac_shift_xor`, `pmac->block_index++`, `pmac_ntz`, `pmac->Li`, `pmac->Ls[y]`, optional `LTC_FAST` vectorized XOR.
- **Dependencies:** `pmac_ntz`, `LTC_FAST_TYPE` cast macros.
- **Integration role:** Internal state-transition primitive called per processed full block.
- **Risks:** Relies on `y` staying within precomputed `Ls` range; correctness tied to `pmac_ntz` edge behavior and block index overflow assumptions.
- **Study notes:** This function is tiny but algorithm-critical; pair review with `pmac_init`’s `Ls` generation to confirm algebraic consistency.

