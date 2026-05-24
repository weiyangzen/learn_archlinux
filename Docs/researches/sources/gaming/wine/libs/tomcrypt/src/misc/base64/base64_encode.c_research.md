# Research: sources/gaming/wine/libs/tomcrypt/src/misc/base64/base64_encode.c

Source group: `group-020216-551fa6ecc078`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/tomcrypt/src/misc/base64/base64_decode.c`

**Purpose**
Implements Base64 and Base64URL decoding for LibTomCrypt, with both relaxed and strict modes, behind compile-time feature flags.

**Important symbols/configuration**
- `LTC_BASE64`, `LTC_BASE64_URL`: gate which alphabets/APIs are compiled.
- `map_base64[256]`, `map_base64url[256]`: byte-to-6bit lookup tables.
- Sentinel values in maps:
  - `254` means `'='` padding.
  - `255` means invalid/ignored (depending on mode).
- `enum { relaxed, strict }`: mode selector.
- `_base64_decode_internal(...)`: shared decoder used by all exported decode functions.
- Exported APIs:
  - `base64_decode`, `base64_strict_decode`
  - `base64url_decode`, `base64url_strict_decode`

**Dependencies**
- `tomcrypt.h` for `LTC_ARGCHK` and return codes like `CRYPT_OK`, `CRYPT_INVALID_PACKET`, `CRYPT_BUFFER_OVERFLOW`.

**Integration role**
Provides core decode primitives used by higher-level components that need RFC 4648 Base64 or URL-safe Base64 handling, with stricter validation available when input trust is low.

**Risks / edge behavior**
- Relaxed mode silently skips invalid characters; convenient for noisy input but can mask malformed data.
- Strict mode rejects invalid chars and non-terminal padding.
- Special-case check allows unpadded Base64URL even in strict mode (`map == map_base64url` bypasses `(y+g)==4` requirement), which is standards-friendly for URL variant but differs from classic padded strictness.
- Output buffer must be pre-sized; function returns `CRYPT_BUFFER_OVERFLOW` when too small.
- A single leftover sextet (`y == 1`) is always invalid.

**Study notes**
- Decode accumulates 24-bit groups via `t=(t<<6)|c`, emits 3 bytes per 4 sextets.
- Tail handling uses `y` (sextet count) and `g` (padding count) to validate and emit 1–2 trailing bytes.


## `sources/gaming/wine/libs/tomcrypt/src/misc/base64/base64_encode.c`

**Purpose**
Implements Base64 and Base64URL encoding for LibTomCrypt, including padded and unpadded URL-safe variants.

**Important symbols/configuration**
- `LTC_BASE64`, `LTC_BASE64_URL`: compile-time feature gates.
- `codes_base64`, `codes_base64url`: encoding alphabets.
- `_base64_encode_internal(...)`: shared encoder with `pad` toggle.
- Exported APIs:
  - `base64_encode` (padded, classic alphabet)
  - `base64url_encode` (URL-safe, no padding)
  - `base64url_strict_encode` (URL-safe, with padding)

**Dependencies**
- `tomcrypt.h` for `LTC_ARGCHK` and status codes.

**Integration role**
Supplies canonical text encoding for binary data across cryptographic and protocol-facing code paths, including JWT-style unpadded Base64URL output.

**Risks / edge behavior**
- Requires caller buffer sized to `4 * ((inlen + 2) / 3) + 1`; returns `CRYPT_BUFFER_OVERFLOW` and writes required size into `*outlen` on failure.
- Always appends NUL terminator (`*p='\0'`), but reported `*outlen` excludes that terminator (encoded length only).
- URL-safe default API is unpadded; consumers expecting padded Base64URL must call `base64url_strict_encode`.

**Study notes**
- Main loop processes 3-byte blocks into 4 chars.
- Tail logic handles 1 or 2 remaining bytes; padding controlled solely by `pad` flag.
- Implementation is binary-safe on input and C-string-friendly on output due to terminator.

