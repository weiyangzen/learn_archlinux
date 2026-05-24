# Research: sources/security/openssl/demos/digest/EVP_MD_stdin.c

Source group: `group-026950-07703ed74ba9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/demos/digest/BIO_f_md.c`
- **Purpose:** Demonstrates digesting streamed `stdin` data via a digest BIO filter (`BIO_f_md`) rather than direct `EVP_Digest*` calls.
- **Important symbols/config:** `OSSL_LIB_CTX_new`, `EVP_MD_fetch(..., "SHA3-512", NULL)`, `BIO_new(BIO_f_md())`, `BIO_set_md`, `BIO_push`, `BIO_gets` (used to extract final digest bytes).
- **Dependencies:** OpenSSL `libcrypto` (`bio.h`, `evp.h`, `err.h`), C stdio/string, `fileno(stdin)` (`_fileno` shim on Windows).
- **Integration role:** Demo companion to other digest examples; highlights BIO chaining pattern for transparent hash update during reads.
- **Risks/quirks:** CLI comment says digest name may be passed, but code always hardcodes `"SHA3-512"`; read loop ignores distinction between EOF and read errors; digest buffer typed `char *` (works, but semantically should be `unsigned char *`).
- **Study notes:** Key takeaway is finalization through `BIO_gets` on the digest BIO after draining input through the chain.

### `sources/security/openssl/demos/digest/EVP_MD_demo.c`
- **Purpose:** Demonstrates multi-part hashing with `EVP_DigestUpdate` on two static buffers and verifies against a known SHA3-512 answer.
- **Important symbols/config:** `hamlet_1`/`hamlet_2`, `known_answer[]`, `EVP_MD_fetch("SHA3-512")`, `EVP_DigestInit/Update/Final`, `memcmp` verification.
- **Dependencies:** OpenSSL EVP/error APIs and `libcrypto`; standard C I/O/string.
- **Integration role:** Canonical “known-answer test” demo for provider-based digest fetch plus incremental updates.
- **Risks/quirks:** Non-ASCII text in source literal can create encoding/toolchain sensitivity; not constant-time compare (acceptable for non-secret demo data); variable naming/comments have typos (“soliloqy”).
- **Study notes:** Useful minimal template for fetched digest lifecycle: fetch → size → alloc → ctx init/update/final → verify → cleanup.

### `sources/security/openssl/demos/digest/EVP_MD_stdin.c`
- **Purpose:** Demonstrates streaming digest computation from `stdin` via `BIO_read` + `EVP_DigestUpdate`.
- **Important symbols/config:** `demonstrate_digest(BIO *input)`, fixed `SHA3-512`, 512-byte read buffer, hex output of final digest.
- **Dependencies:** OpenSSL BIO/EVP/error APIs; `BIO_new_fd(fileno(stdin), 1)` in `main`.
- **Integration role:** Streaming counterpart to `EVP_MD_demo.c`; shows chunked update pattern suitable for file/pipeline input.
- **Risks/quirks:** `ii` is `unsigned int` but receives `BIO_read` return (`int`), so `-1` read error can wrap to large positive and wrongly feed `EVP_DigestUpdate`; no Windows `fileno` compatibility macro here (unlike `BIO_f_md.c`); some duplicate error printing paths.
- **Study notes:** Good example structure, but the signed/unsigned `BIO_read` handling is a critical correctness point to flag in review.

### `sources/security/openssl/demos/digest/EVP_MD_xof.c`
- **Purpose:** Demonstrates XOF hashing with SHAKE256 and variable-length output via `EVP_DigestFinalXOF`.
- **Important symbols/config:** `message[]`, `known_answer[20]`, `digest_len` from CLI, `EVP_MD_fetch("SHAKE256", propq)`, `EVP_DigestFinalXOF`, `CRYPTO_memcmp`.
- **Dependencies:** OpenSSL EVP/core-names/error APIs and `BIO_dump_indent_fp` for formatted digest dump.
- **Integration role:** Complements fixed-length digest demos by covering extendable-output hash usage and output-length control.
- **Risks/quirks:** `libctx` is never created (NULL default context is used implicitly); `atoi` parsing is weak/unchecked; condition rejects `0` despite message saying “non-negative”; `EVP_DigestUpdate(..., sizeof(message))` includes trailing NUL, which is unusual and must match known-answer intent.
- **Study notes:** Highlights the distinct XOF finalize API and safe compare guidance (`CRYPTO_memcmp`) for cryptographic outputs.

### `sources/security/openssl/demos/digest/Makefile`
- **Purpose:** Standalone build/run harness for digest demos outside the main OpenSSL build system.
- **Important symbols/config:** `TESTS = EVP_MD_demo EVP_MD_stdin EVP_MD_xof BIO_f_md`, compile/link flags (`-I../../include`, `-L../..`, `-lcrypto`), `test` target piping each `*.c` into each executable.
- **Dependencies:** System `make`/`cc`, local OpenSSL tree layout, runtime shared-library path setup (`LD_LIBRARY_PATH=../..` note).
- **Integration role:** Developer convenience for local demo compilation and smoke testing.
- **Risks/quirks:** `test` feeds source code into all executables, so it is functional smoke rather than known-answer validation; platform/runtime linker path assumptions may fail without environment setup.
- **Study notes:** Mirrors demo intent quickly, but not a robust cryptographic regression test rig.

### `sources/security/openssl/demos/digest/build.info`
- **Purpose:** Declares these demos to OpenSSL’s unified build metadata.
- **Important symbols/config:** `PROGRAMS{noinst}` list, per-target `INCLUDE`, `SOURCE`, `DEPEND=../../libcrypto`.
- **Dependencies:** OpenSSL build framework consuming `build.info`.
- **Integration role:** Ensures all four demo programs build with `libcrypto` in-tree but are not installed artifacts.
- **Risks/quirks:** Minimal risk; correctness depends on source list staying in sync with directory contents.
- **Study notes:** This is the authoritative integration point for OpenSSL’s native build, whereas `Makefile` is auxiliary/manual.

