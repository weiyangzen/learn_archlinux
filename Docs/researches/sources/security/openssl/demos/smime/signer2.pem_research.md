# Research: sources/security/openssl/demos/smime/signer2.pem

Source group: `group-026964-31a4c8c99a61`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/demos/smime/Makefile`
- **Purpose:** Builds and runs five S/MIME demo binaries (`smenc`, `smdec`, `smsign`, `smsign2`, `smver`) against local OpenSSL build artifacts.
- **Important config/symbols:** `CFLAGS=-I../../include -g -Wall`, `LDFLAGS=-L../..`, `LDLIBS=-lcrypto`, `TESTS` list, `test` target with explicit run order.
- **Dependencies:** C compiler, `libcrypto` in `../..`, runtime loader path via `LD_LIBRARY_PATH=../..`.
- **Integration role:** Standalone demo build path outside main OpenSSL build system; mirrors `build.info` program set.
- **Risks:** Hardcoded relative paths and `LD_LIBRARY_PATH` assumptions; no portability handling for non-Linux loader env vars.
- **Study notes:** Good quick harness to observe encrypt/decrypt/sign/verify flow end-to-end.

## `sources/security/openssl/demos/smime/build.info`
- **Purpose:** Declares the same demo programs for OpenSSL’s unified build system.
- **Important config/symbols:** `PROGRAMS{noinst}` plus per-target `INCLUDE`, `SOURCE`, `DEPEND=../../libcrypto`.
- **Dependencies:** OpenSSL build infrastructure and `libcrypto`.
- **Integration role:** Canonical build metadata when compiling demos through OpenSSL’s top-level build, versus manual `Makefile`.
- **Risks:** Duplication with `Makefile` can drift if one is edited without the other.
- **Study notes:** Useful for mapping demo sources to build graph quickly.

## `sources/security/openssl/demos/smime/cacert.pem`
- **Purpose:** Test root CA certificate used as trust anchor in signature verification demo.
- **Important config/symbols:** PEM X.509 cert; subject/issuer indicate self-signed test S/MIME root.
- **Dependencies:** Loaded by `smver.c` via `PEM_read_bio_X509`, inserted into `X509_STORE`.
- **Integration role:** Establishes verification trust chain for `smout.txt` signatures.
- **Risks:** Test-only trust material; must not be reused in production trust stores.
- **Study notes:** Pair with signer cert chain assumptions in `signer.pem`/`signer2.pem`.

## `sources/security/openssl/demos/smime/cakey.pem`
- **Purpose:** Private key corresponding to the test CA certificate.
- **Important config/symbols:** PEM RSA private key block.
- **Dependencies:** Not directly consumed by shown C demos, but supports cert generation/signing workflows.
- **Integration role:** Ancillary fixture for test PKI lifecycle.
- **Risks:** Sensitive key material committed in plaintext; acceptable for demo fixtures only.
- **Study notes:** Confirms this directory includes full test PKI, not just end-entity certs.

## `sources/security/openssl/demos/smime/encr.txt`
- **Purpose:** Plaintext input payload for encryption demo.
- **Important config/symbols:** MIME-style header `Content-type: text/plain` plus sample body.
- **Dependencies:** Read by `smenc.c`.
- **Integration role:** Source data transformed into `smencr.txt`.
- **Risks:** None significant; static fixture.
- **Study notes:** Header presence helps show S/MIME-style content handling.

## `sources/security/openssl/demos/smime/sign.txt`
- **Purpose:** Plaintext input payload for signing demos.
- **Important config/symbols:** MIME-style text content.
- **Dependencies:** Read by `smsign.c` and `smsign2.c`.
- **Integration role:** Signed into `smout.txt`, later verified by `smver.c`.
- **Risks:** None significant; static fixture.
- **Study notes:** Shared input makes single- and dual-signer outputs comparable.

## `sources/security/openssl/demos/smime/signer.pem`
- **Purpose:** Combined signer certificate + private key for primary signer.
- **Important config/symbols:** First PEM block is X.509 cert, second is RSA private key.
- **Dependencies:** Used by `smsign.c`, `smsign2.c`, `smenc.c` (recipient cert), `smdec.c` (recipient cert+key).
- **Integration role:** Central credential fixture enabling sign/encrypt/decrypt demos.
- **Risks:** Embedded private key in repo; demo-only practice.
- **Study notes:** File reuse across multiple demos reduces setup but hardwires identities.

## `sources/security/openssl/demos/smime/signer2.pem`
- **Purpose:** Second signer certificate + private key for multi-signer example.
- **Important config/symbols:** Same cert+key PEM pattern as `signer.pem`.
- **Dependencies:** Used by `smsign2.c`.
- **Integration role:** Demonstrates `PKCS7_sign_add_signer` for multiple signatures.
- **Risks:** Same plaintext key exposure caveat.
- **Study notes:** Enables studying signer list composition and verification behavior.

## `sources/security/openssl/demos/smime/smdec.c`
- **Purpose:** Decrypts an S/MIME encrypted message (`smencr.txt`) into `encrout.txt`.
- **Important symbols/config:** `SMIME_read_PKCS7`, `PKCS7_decrypt`, reads cert/key from `signer.pem`.
- **Dependencies:** OpenSSL `pem`, `pkcs7`, `err` APIs; input produced by `smenc`.
- **Integration role:** Decryption half of encrypt/decrypt demo loop.
- **Risks:** Misleading error text (`"Error Signing Data"`), fixed filenames, no CLI args, deprecated-style init calls.
- **Study notes:** Good minimal example of envelope decrypt path and BIO-based IO lifecycle.

## `sources/security/openssl/demos/smime/smenc.c`
- **Purpose:** Encrypts `encr.txt` to S/MIME output `smencr.txt`.
- **Important symbols/config:** `PKCS7_encrypt(recips, in, EVP_des_ede3_cbc(), PKCS7_STREAM)`, recipient stack via `sk_X509_*`.
- **Dependencies:** Recipient cert from `signer.pem`; OpenSSL PKCS#7 API.
- **Integration role:** Produces encrypted artifact consumed by `smdec`.
- **Risks:** Uses 3DES (`EVP_des_ede3_cbc`) which is legacy/weak by modern standards; fixed file paths and init API age.
- **Study notes:** Shows ownership transfer pattern (`rcert=NULL` after `sk_X509_push`) to avoid double-free.

## `sources/security/openssl/demos/smime/smsign.c`
- **Purpose:** Creates a (detached, streamed) S/MIME signature over `sign.txt` into `smout.txt`.
- **Important symbols/config:** `flags = PKCS7_DETACHED | PKCS7_STREAM`, `PKCS7_sign`, `SMIME_write_PKCS7`.
- **Dependencies:** Signer cert/key from `signer.pem`, OpenSSL PKCS#7 and BIO APIs.
- **Integration role:** Primary signing producer for verification demo.
- **Risks:** Hardcoded files, no policy/attribute customization, legacy init calls.
- **Study notes:** Clear illustration of detached vs streaming behavior through flag comments.

## `sources/security/openssl/demos/smime/smsign2.c`
- **Purpose:** Produces one S/MIME message signed by two signers.
- **Important symbols/config:** `PKCS7_sign(..., PKCS7_STREAM|PKCS7_PARTIAL)`, then `PKCS7_sign_add_signer` twice.
- **Dependencies:** `signer.pem`, `signer2.pem`, `sign.txt`.
- **Integration role:** Demonstrates incremental signer addition workflow.
- **Risks:** Limited input validation and static paths; error output still generic.
- **Study notes:** `PKCS7_PARTIAL` pattern is key for staged message construction.

## `sources/security/openssl/demos/smime/smver.c`
- **Purpose:** Verifies S/MIME signature in `smout.txt` and writes verified content to `smver.txt`.
- **Important symbols/config:** `X509_STORE_new`, `X509_STORE_add_cert(cacert)`, `SMIME_read_PKCS7`, `PKCS7_verify`.
- **Dependencies:** Trust anchor `cacert.pem`, signed message from `smsign`/`smsign2`.
- **Integration role:** Verification endpoint of demo chain, validates signer chain against local test CA.
- **Risks:** Single hardcoded CA and no revocation/time-policy checks; static filenames; no CLI control.
- **Study notes:** Good minimal trust-store setup example for local PKCS#7 verification flows.

