# Research: sources/gaming/wine/libs/tomcrypt/src/mac/xcbc/xcbc_memory_multi.c

Source group: `group-020212-0799e4a6bda3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/tomcrypt/src/mac/xcbc/xcbc_done.c`
- **Purpose:** Finalizes an `xcbc_state` and emits the XCBC-MAC tag.
- **Important symbols/config:** `xcbc_done`, `xcbc_state`, `LTC_XCBC`, optional `LTC_CLEAN_STACK`.
- **Behavior:** Validates cipher/state bounds, selects final subkey (`K[1]` for full final block, `K[2]` with `0x80` padding for partial), does final ECB encryption, truncates output to caller-provided `*outlen`, then sets `*outlen` to actual bytes written.
- **Dependencies:** `cipher_is_valid`, `cipher_descriptor[..].ecb_encrypt`, `cipher_descriptor[..].done`, `zeromem`.
- **Integration role:** Terminal step of `init -> process -> done`; used directly and by one-shot wrappers.
- **Risks:** No `LTC_ARGCHK(outlen != NULL)` before dereference; relies on caller correctness. State validity checks use signed comparisons on values that represent sizes.
- **Study notes:** The “leave last block unencrypted until done” contract is critical; this function applies XCBC’s K2/K3 finalization rule.

## FILE: `sources/gaming/wine/libs/tomcrypt/src/mac/xcbc/xcbc_init.c`
- **Purpose:** Initializes XCBC state and derives/loads the 3 XCBC subkeys.
- **Important symbols/config:** `xcbc_init`, `LTC_XCBC_PURE`, `LTC_FAST`, `K[0..2]`, `xcbc->key`.
- **Behavior:** Validates cipher; in “pure” mode interprets `keylen` flag-bit and splits provided key material into `K1/K2/K3`; otherwise derives keys by encrypting constant blocks (`01`, `02`, `03`) under user key, then schedules `K1` for MAC processing and zeros IV.
- **Dependencies:** `cipher_descriptor[..].setup/ecb_encrypt/done`, `XCALLOC/XFREE`, `XMEMCPY`, `zeromem`.
- **Integration role:** Entry point for all XCBC flows (`xcbc_memory`, `xcbc_memory_multi`, streaming callers).
- **Risks:** Calls `cipher_descriptor[cipher].done(skey)` even when `skey == NULL`; safety depends on cipher implementation. `LTC_XCBC_PURE` encoded in `keylen` is API-fragile if caller mishandles the flag.
- **Study notes:** Key-derivation path matches XCBC construction; pure mode expects caller-managed three-key material.

## FILE: `sources/gaming/wine/libs/tomcrypt/src/mac/xcbc/xcbc_memory.c`
- **Purpose:** One-shot XCBC over a single contiguous buffer.
- **Important symbols/config:** `xcbc_memory`, accelerator hook `cipher_descriptor[cipher].xcbc_memory`.
- **Behavior:** Validates cipher; dispatches to cipher-specific accelerated implementation if present; otherwise allocates state and runs `xcbc_init -> xcbc_process -> xcbc_done`.
- **Dependencies:** All core XCBC routines plus allocator macros.
- **Integration role:** Convenience API for callers that do not need streaming.
- **Risks:** No explicit argument checks for `key/in/out/outlen`; correctness depends on lower layers and/or accelerator behavior.
- **Study notes:** Useful control point when comparing generic vs accelerated backend behavior.

## FILE: `sources/gaming/wine/libs/tomcrypt/src/mac/xcbc/xcbc_memory_multi.c`
- **Purpose:** One-shot XCBC across multiple `(ptr,len)` segments via varargs.
- **Important symbols/config:** `xcbc_memory_multi`, `va_list`, terminator `(NULL, x)`.
- **Behavior:** Initializes state once, processes first `in/inlen`, then iterates additional vararg tuples until `curptr == NULL`, then finalizes MAC.
- **Dependencies:** `xcbc_init`, `xcbc_process`, `xcbc_done`, `stdarg.h`, memory macros.
- **Integration role:** Scatter/gather-friendly wrapper without requiring caller-side concatenation.
- **Risks:** Varargs contract is type/order sensitive (UB on misuse). `va_end(args)` is called even if `va_start` was never reached (init failure path), which is non-portable/undefined by strict C rules.
- **Study notes:** When auditing call sites, verify strict `(const unsigned char*, unsigned long)` pairing and NULL termination.

## FILE: `sources/gaming/wine/libs/tomcrypt/src/mac/xcbc/xcbc_process.c`
- **Purpose:** Streaming update function; folds input bytes/blocks into XCBC state.
- **Important symbols/config:** `xcbc_process`, optional `LTC_FAST` block XOR path.
- **Behavior:** Validates state, fast-path XOR+encrypts full blocks when buffer empty, then byte-wise absorbs remaining data; encrypts when buffer becomes full before accepting next byte, leaving final block pending for `xcbc_done`.
- **Dependencies:** `cipher_is_valid`, `cipher_descriptor[..].ecb_encrypt`, `LTC_FAST_TYPE` helpers.
- **Integration role:** Core incremental engine used by both wrappers and any manual streaming use.
- **Risks:** No internal rekey/reset; misuse after finalization is caller bug. Correctness depends on consistent `blocksize/buflen` invariants.
- **Study notes:** The `inlen > blocksize` fast-loop condition intentionally preserves one trailing block for XCBC finalization semantics.

