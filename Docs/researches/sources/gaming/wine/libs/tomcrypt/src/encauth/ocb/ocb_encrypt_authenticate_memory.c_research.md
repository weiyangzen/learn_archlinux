# Research: sources/gaming/wine/libs/tomcrypt/src/encauth/ocb/ocb_encrypt_authenticate_memory.c

Source group: `group-020204-31704b258af8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/ocb/ocb_decrypt.c`
- **Purpose:** Decrypts one full OCB block and updates running authentication state (`checksum`).
- **Important symbols/config:** `ocb_decrypt`, `ocb_shift_xor`, `ocb->block_len`, `ocb->checksum`; gated by `LTC_OCB_MODE`, optional scrubbing under `LTC_CLEAN_STACK`.
- **Dependencies:** `cipher_is_valid`, `cipher_descriptor[...].ecb_decrypt`, `ocb_state` fields prepared by `ocb_init`.
- **Integration role:** Core per-block primitive used by higher-level memory helper and finalization path.
- **Risks:** Requires exact full-block input; misuse with partial blocks is invalid. Correctness depends on synchronized `block_index/Li` evolution.
- **Study notes:** Mirror image of `ocb_encrypt` except checksum update happens after decryption (over plaintext).

### `sources/gaming/wine/libs/tomcrypt/src/encauth/ocb/ocb_decrypt_verify_memory.c`
- **Purpose:** One-shot OCB decrypt+verify API for whole buffers.
- **Important symbols/config:** `ocb_decrypt_verify_memory`, `ocb_init`, loop over full blocks, `ocb_done_decrypt`, `stat`.
- **Dependencies:** Heap via `XMALLOC/XFREE`; block primitive `ocb_decrypt`; final verify in `ocb_done_decrypt`.
- **Integration role:** Convenience wrapper for callers that do not manage streaming `ocb_state`.
- **Risks:** Returns `CRYPT_OK` even when tag mismatch; caller must check `*stat`. Allocates transient state each call.
- **Study notes:** Processes `ctlen > block_len` in loop and leaves tail (`<= block_len`) for shared finalize logic.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/ocb/ocb_done_decrypt.c`
- **Purpose:** Finalizes decrypt side and constant-time compares produced tag with provided tag.
- **Important symbols/config:** `ocb_done_decrypt`, internal `s_ocb_done(..., mode=1)`, `XMEM_NEQ`, `stat`.
- **Dependencies:** Temporary `tagbuf` allocation; depends on `s_ocb_done` for tail processing and tag generation.
- **Integration role:** Verification boundary between ciphertext processing and authentication decision.
- **Risks:** Accepts truncated tags (`taglen <= tagbuflen`), which is intentional but lowers auth strength if caller chooses small tags.
- **Study notes:** Explicitly initializes `*stat = 0`; only flips to `1` on compare success.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/ocb/ocb_done_encrypt.c`
- **Purpose:** Encrypt-side finalization wrapper for last partial block + tag generation.
- **Important symbols/config:** `ocb_done_encrypt` forwards to `s_ocb_done(..., mode=0)`.
- **Dependencies:** Entire behavior delegated to `s_ocb_done`.
- **Integration role:** Public API symmetry with `ocb_done_decrypt`.
- **Risks:** No extra validation beyond `LTC_ARGCHK`; all semantic checks occur in shared helper.
- **Study notes:** Thin adapter, useful to keep encrypt/decrypt public APIs distinct while sharing core logic.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/ocb/ocb_encrypt.c`
- **Purpose:** Encrypts one full OCB block and updates running checksum.
- **Important symbols/config:** `ocb_encrypt`, checksum XOR of plaintext, `ocb_shift_xor`, ECB encrypt then post-XOR.
- **Dependencies:** `cipher_is_valid`, `cipher_descriptor[...].ecb_encrypt`, initialized `ocb_state`.
- **Integration role:** Core block primitive used by one-shot and streaming OCB encryption flows.
- **Risks:** Only valid for full blocks; partial block must go through finalization. State misuse/order errors break tag correctness.
- **Study notes:** Structural dual of `ocb_decrypt`; checksum timing differs (before encryption).

### `sources/gaming/wine/libs/tomcrypt/src/encauth/ocb/ocb_encrypt_authenticate_memory.c`
- **Purpose:** One-shot OCB encrypt+tag API for whole buffers.
- **Important symbols/config:** `ocb_encrypt_authenticate_memory`, `ocb_init`, block loop, `ocb_done_encrypt`.
- **Dependencies:** Dynamic `ocb_state` allocation; per-block `ocb_encrypt`; shared finalize helper via wrapper.
- **Integration role:** High-level convenience entrypoint for non-streaming callers.
- **Risks:** Per-call allocation overhead; caller must provide `taglen` capacity and check resulting length.
- **Study notes:** Loop handles only full blocks (`ptlen > block_len`), tail is finalized with CTR-like last-block handling.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/ocb/ocb_init.c`
- **Purpose:** Initializes OCB state from cipher/key/nonce and precomputes offsets/masks.
- **Important symbols/config:** `ocb_init`; polynomial table `polys[]` for 64/128-bit blocks; computes `L`, `R`, `Ls[0..31]`, `Lr`, zeroes `Li/checksum`, sets `block_index=1`.
- **Dependencies:** `cipher_descriptor` (`setup`, `ecb_encrypt`, block length), finite-field shift/XOR math.
- **Integration role:** Mandatory setup step for all OCB operations; establishes all derived values consumed by block/finalize routines.
- **Risks:** Supports only block sizes present in `polys` (8,16). Nonce length is assumed equal to block length by caller/API contract.
- **Study notes:** `Ls` precompute enables fast per-block offset updates via `ntz(block_index)` in `ocb_shift_xor`.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/ocb/ocb_ntz.c`
- **Purpose:** Returns count of trailing zero bits (LSB-side) for block index scheduling.
- **Important symbols/config:** `ocb_ntz(unsigned long x)`; masks to 32-bit (`x &= 0xFFFFFFFFUL`).
- **Dependencies:** Used by `ocb_shift_xor`.
- **Integration role:** Determines which precomputed `L_i` delta (`Ls[y]`) to apply each block.
- **Risks:** `x==0` would loop forever; safety relies on `block_index` never being zero when called.
- **Study notes:** Comment says “leading zero bits,” but implementation is trailing-zero count.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/ocb/ocb_shift_xor.c`
- **Purpose:** Advances per-block offset state and emits `Z` mask for current block.
- **Important symbols/config:** `ocb_shift_xor`, `y = ocb_ntz(ocb->block_index++)`, updates `Li ^= Ls[y]`, outputs `Z = Li ^ R`.
- **Dependencies:** `ocb_ntz`, initialized `Ls`, `R`, `Li`, `block_index`.
- **Integration role:** Shared internal primitive used by both full-block and final-block processing.
- **Risks:** Depends on valid `y` range for `Ls[32]`; long runs with index growth/wrap can stress assumptions.
- **Study notes:** Encapsulates OCB offset evolution, reducing duplicated bit-math across encrypt/decrypt/finalize paths.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/ocb/s_ocb_done.c`
- **Purpose:** Shared finalization core for both encrypt and decrypt, including last partial block handling and tag computation.
- **Important symbols/config:** `s_ocb_done(..., mode)`; allocates `X/Y/Z`; computes length-dependent tweak, encrypts it, handles mode-specific checksum ordering, final tag from encrypted checksum.
- **Dependencies:** `ocb_shift_xor`, `cipher_descriptor[...].ecb_encrypt`, `cipher_descriptor[...].done`, `Lr/checksum/R/Li` state.
- **Integration role:** Central correctness point for authentication tag generation/verification path.
- **Risks:** Casts `ptlen` to `int` in checks/loops; direct external misuse with extreme `ptlen` could be problematic. Frees cipher key schedule via `done`, so state should be considered terminal afterward.
- **Study notes:** The mode switch only changes whether input/output bytes are folded into checksum before or after XOR with keystream, matching OCB encrypt/decrypt asymmetry.

