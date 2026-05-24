# Research: sources/gaming/wine/libs/tomcrypt/src/modes/lrw/lrw_decrypt.c

Source group: `group-020224-834ba15e22c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/tomcrypt/src/modes/lrw/lrw_decrypt.c`

- **Purpose**: LRW-mode decrypt entrypoint; validates inputs/state, then dispatches to either a cipher-specific accelerated LRW decrypt routine or generic LRW processing.
- **Important symbols/config**: `lrw_decrypt`, `LTC_LRW_MODE`, `LRW_DECRYPT`, `cipher_descriptor[].accel_lrw_decrypt`.
- **Dependencies**: `cipher_is_valid`, global `cipher_descriptor`, `lrw_process`, `symmetric_LRW` fields (`cipher`, `IV`, `tweak`, `key`).
- **Integration role**: Public decryption API layer over shared core (`lrw_process`), with optional hardware/optimized backend.
- **Risks**: No explicit block-size check here; correctness relies on accelerator/generic path enforcing LRW constraints (`len % 16 == 0` in generic path).
- **Study notes**: Compare accelerator behavior with `lrw_process` semantics to ensure IV/pad evolution compatibility.

## `sources/gaming/wine/libs/tomcrypt/src/modes/lrw/lrw_done.c`

- **Purpose**: Finalizer for LRW context; releases cipher key schedule resources via underlying block cipher `done`.
- **Important symbols/config**: `lrw_done`, `cipher_descriptor[].done`.
- **Dependencies**: `cipher_is_valid`, `symmetric_LRW.cipher`, `symmetric_LRW.key`.
- **Integration role**: Lifecycle endpoint after `lrw_start`; prevents leaking cipher-specific state.
- **Risks**: Assumes `done` is safe/idempotent per cipher implementation; no scrubbing of LRW buffers (`IV`, `tweak`, `pad`) here.
- **Study notes**: Check library-wide policy for sensitive memory zeroization and whether caller must clear `symmetric_LRW`.

## `sources/gaming/wine/libs/tomcrypt/src/modes/lrw/lrw_encrypt.c`

- **Purpose**: LRW-mode encrypt entrypoint; mirrors decrypt structure with optional accelerated backend.
- **Important symbols/config**: `lrw_encrypt`, `LRW_ENCRYPT`, `cipher_descriptor[].accel_lrw_encrypt`.
- **Dependencies**: `cipher_is_valid`, `cipher_descriptor`, `lrw_process`, LRW state internals.
- **Integration role**: Public encryption API that shares core block-walk logic with decryption (`lrw_process`).
- **Risks**: Same as decrypt: block-multiple validation is delegated to backend path behavior.
- **Study notes**: Keep in sync with `lrw_decrypt` for argument checks/dispatch policy to avoid asymmetric behavior.

## `sources/gaming/wine/libs/tomcrypt/src/modes/lrw/lrw_getiv.c`

- **Purpose**: Exposes current LRW IV to caller with output-length negotiation pattern.
- **Important symbols/config**: `lrw_getiv`, `CRYPT_BUFFER_OVERFLOW`, fixed IV size `16`.
- **Dependencies**: `XMEMCPY`, `symmetric_LRW.IV`.
- **Integration role**: State inspection API for sequencing/persistence of LRW stream position.
- **Risks**: No cipher/state validity check here; reads raw `lrw->IV` assuming initialized context.
- **Study notes**: Matches common LibTomCrypt “query required length via `*len`” contract.

## `sources/gaming/wine/libs/tomcrypt/src/modes/lrw/lrw_process.c`

- **Purpose**: Core LRW block transform used by both encrypt/decrypt when accelerators are unavailable.
- **Important symbols/config**: `lrw_process`, `LRW_ENCRYPT`/decrypt mode switch, `LTC_LRW_TABLES`, `LTC_FAST`, `gcm_gf_mult`.
- **Dependencies**: `cipher_descriptor[].ecb_encrypt/ecb_decrypt`, LRW state (`IV`, `pad`, `tweak`, optional `PC` tables), GF(2^128) math helpers.
- **Integration role**: Central implementation of per-block LRW tweak/pad update, XOR-whitening, ECB call, post-XOR.
- **Risks**: Mutates `lrw->IV` and `lrw->pad` in-place per block (stateful, non-reentrant on shared context); strict `len % 16` requirement; correctness depends on pad update logic matching `lrw_setiv`.
- **Study notes**: IV is incremented before pad update each block; `prod` captures previous pad for whitening. Review this ordering against LRW spec/test vectors.

## `sources/gaming/wine/libs/tomcrypt/src/modes/lrw/lrw_setiv.c`

- **Purpose**: Sets LRW IV and recomputes pad (or skips when both accel paths exist and pad is unused).
- **Important symbols/config**: `lrw_setiv`, `LTC_LRW_TABLES`, accel short-circuit condition requiring both `accel_lrw_encrypt` and `accel_lrw_decrypt`.
- **Dependencies**: `cipher_is_valid`, `cipher_descriptor`, `gcm_gf_mult`, precomputed `lrw->PC` tables when enabled.
- **Integration role**: Repositioning/reset API; also called by `lrw_start` to initialize first pad.
- **Risks**: If only one accel function exists, generic pad path still used; mixed-path correctness depends on caller using consistent encrypt/decrypt API paths.
- **Study notes**: Table path XOR-combines `PC[x][IV[x]]` across 16 bytes; non-table path computes direct GF multiply of `tweak * IV`.

## `sources/gaming/wine/libs/tomcrypt/src/modes/lrw/lrw_start.c`

- **Purpose**: LRW context initializer: validates cipher, sets up key schedule, stores tweak, optionally builds LRW tables, initializes IV/pad.
- **Important symbols/config**: `lrw_start`, `LTC_FAST` alignment guard, `LTC_LRW_TABLES`, `gcm_shift_table`, `gcm_gf_mult`.
- **Dependencies**: `cipher_is_valid`, `cipher_descriptor[].block_length/setup`, `lrw_setiv`, GF helper tables/functions.
- **Integration role**: Required constructor before encrypt/decrypt; defines runtime path performance characteristics (table vs non-table).
- **Risks**: Requires 128-bit block cipher only; table generation is nontrivial and correctness-critical; memory footprint of `PC` tables can be significant.
- **Study notes**: `PC[0]` is built from direct tweak multiplications; `PC[1..15]` derived by byte-shift/reduction using `gcm_shift_table`, then `lrw_setiv` computes initial pad.

