# Research: sources/gaming/wine/libs/tomcrypt/src/stream/rc4/rc4_stream.c

Source group: `group-020248-45219e357d80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/gaming/wine/libs/tomcrypt/src/stream/rc4/rc4_stream.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/libs/tomcrypt/src/stream/rc4/rc4_stream.c)

**Purpose**
- Implements LibTomCrypt’s RC4 stream-cipher lifecycle: key scheduling, byte-wise encrypt/decrypt, raw keystream generation, and state wipe.
- Compiled only when `LTC_RC4_STREAM` is enabled.

**Important symbols / configuration**
- `rc4_stream_setup(rc4_state *st, const unsigned char *key, unsigned long keylen)`: RC4 KSA initialization of `st->buf[256]`; enforces `keylen >= 5` (comment says 40–2048 bits).
- `rc4_stream_crypt(rc4_state *st, const unsigned char *in, unsigned long inlen, unsigned char *out)`: RC4 PRGA; XORs keystream with input; updates `st->x`/`st->y`.
- `rc4_stream_keystream(rc4_state *st, unsigned char *out, unsigned long outlen)`: fills `out` with keystream by zeroing then calling `rc4_stream_crypt` in-place.
- `rc4_stream_done(rc4_state *st)`: zeroizes full `rc4_state`.
- Macros/APIs used: `LTC_ARGCHK`, `CRYPT_OK`, `XMEMSET`; types `rc4_state`.

**Dependencies**
- `#include "tomcrypt.h"` for state/type/macro declarations.
- Relies on LibTomCrypt memory/check macros and error-code conventions.
- No external I/O or OS dependencies in this unit.

**Integration role**
- Low-level RC4 primitive backend for any higher-level LibTomCrypt/Wine codepaths selecting RC4 stream mode.
- Designed for incremental streaming: caller can invoke `rc4_stream_crypt` repeatedly with preserved state.

**Risks / caveats**
- RC4 is cryptographically deprecated in modern protocols due to known keystream biases and practical attacks.
- No explicit upper-bound check for `keylen` in this function despite comment claiming max 256 bytes; assumes caller/framework validation.
- Early RC4 keystream-drop hardening is not implemented here.
- In-place operation is used in `rc4_stream_keystream`; safe here but worth noting for aliasing assumptions.
- Minor comment typo: "`RC420 state`" in `rc4_stream_keystream` docstring.

**Study notes**
- KSA loop: `y = (y + s[x] + key[j]) mod 256`, cyclic key index `j`.
- PRGA loop: increment `x`, update `y`, swap `s[x]`/`s[y]`, output `s[(s[x]+s[y]) mod 256]`.
- State cleanup is explicit (`XMEMSET`), useful for sensitive-key hygiene.

