# Research: sources/security/openssl/demos/cms/cms_uncomp.c

Source group: `group-026949-d8de953cd97e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/demos/cms/Makefile`
- **Purpose:** Standalone demo build/test driver for 9 CMS example binaries.
- **Important symbols/config:** `TESTS`, `CFLAGS=-I../../include -g -Wall`, `LDFLAGS=-L../..`, `LDLIBS=-lcrypto`, `test` target with `LD_LIBRARY_PATH=../..`.
- **Dependencies:** Relies on local OpenSSL build artifacts in parent dirs and shared-library runtime path setup.
- **Integration role:** Quick local workflow outside main OpenSSL build system; mirrors binaries listed in `build.info`.
- **Risks:** Runtime coupling to `LD_LIBRARY_PATH`; can accidentally run against wrong OpenSSL if env/path differs.

### `sources/security/openssl/demos/cms/build.info`
- **Purpose:** OpenSSL-native build metadata for the same CMS demo programs.
- **Important symbols/config:** `PROGRAMS{noinst}`, per-program `INCLUDE`, `SOURCE`, `DEPEND`.
- **Dependencies:** Declares `../../libcrypto ../../libssl` for each binary.
- **Integration role:** Hooks demos into OpenSSL’s unified build instead of ad-hoc `Makefile`.
- **Risks:** Drift possible if this file and `Makefile` are edited independently.

### `sources/security/openssl/demos/cms/cacert.pem`
- **Purpose:** Demo CA certificate used as trust anchor for CMS signature verification.
- **Important symbols/config:** PEM X.509 cert (`Test S/MIME Root CA`), long validity window.
- **Dependencies:** Loaded by `cms_ver.c` into `X509_STORE`.
- **Integration role:** Enables chain trust checks for demo signer certs.
- **Risks:** Test-only trust root; unsafe if reused in real trust stores.

### `sources/security/openssl/demos/cms/cakey.pem`
- **Purpose:** Private key matching `cacert.pem`.
- **Important symbols/config:** PEM RSA private key.
- **Dependencies:** Not consumed directly by listed demo programs; supports cert generation/signing workflows.
- **Integration role:** Repository fixture for demo PKI material.
- **Risks:** Private key in-repo is intentional for demos but must never be reused in production.

### `sources/security/openssl/demos/cms/cms_comp.c`
- **Purpose:** Compresses S/MIME content (`comp.txt` -> `smcomp.txt`).
- **Important symbols/config:** `CMS_compress(..., NID_zlib_compression, CMS_STREAM)`, `SMIME_write_CMS`.
- **Dependencies:** OpenSSL BIO/CMS/ERR APIs; zlib compression support in OpenSSL build.
- **Integration role:** Producer step for `cms_uncomp.c`.
- **Risks:** Hardcoded filenames; no CLI args; depends on compression algorithm availability.

### `sources/security/openssl/demos/cms/cms_ddec.c`
- **Purpose:** Decrypts CMS with detached content (`smencr.pem` + `smencr.out`).
- **Important symbols/config:** `PEM_read_bio_CMS`, `CMS_decrypt(cms, rkey, rcert, dcont, out, 0)`.
- **Dependencies:** `signer.pem` (cert+key), detached payload file produced by detached encrypt flow.
- **Integration role:** Consumer pair for `cms_denc.c`.
- **Risks:** Strict file coupling; missing detached content causes failure.

### `sources/security/openssl/demos/cms/cms_dec.c`
- **Purpose:** Standard S/MIME decrypt (`smencr.txt` -> `decout.txt`).
- **Important symbols/config:** `SMIME_read_CMS`, `CMS_decrypt(..., NULL, out, 0)`.
- **Dependencies:** `signer.pem`, output from `cms_enc.c`.
- **Integration role:** Basic decrypt counterpart to non-detached encrypt demo.
- **Risks:** Hardcoded crypto material and paths; no policy flags (e.g., stricter verification controls).

### `sources/security/openssl/demos/cms/cms_denc.c`
- **Purpose:** Detached CMS encryption (`encr.txt` -> `smencr.pem` + `smencr.out`).
- **Important symbols/config:** `flags = CMS_STREAM | CMS_DETACHED`, `CMS_encrypt(..., EVP_des_ede3_cbc(), flags)`, explicit `CMS_final`.
- **Dependencies:** Recipient cert from `signer.pem`; BIO outputs for detached structure/content.
- **Integration role:** Producer for `cms_ddec.c`.
- **Risks:** Uses legacy 3DES (`EVP_des_ede3_cbc`); example-only security posture.

### `sources/security/openssl/demos/cms/cms_enc.c`
- **Purpose:** Non-detached S/MIME encryption (`encr.txt` -> `smencr.txt`).
- **Important symbols/config:** `CMS_encrypt(... EVP_des_ede3_cbc(), CMS_STREAM)`, `SMIME_write_CMS`.
- **Dependencies:** `signer.pem` recipient cert.
- **Integration role:** Producer for `cms_dec.c`.
- **Risks:** Legacy cipher choice (3DES) and hardcoded single-recipient workflow.

### `sources/security/openssl/demos/cms/cms_sign.c`
- **Purpose:** Single-signer S/MIME signing (`sign.txt` -> `smout.txt`).
- **Important symbols/config:** `flags = CMS_DETACHED | CMS_STREAM`, `CMS_sign`, `SMIME_write_CMS`.
- **Dependencies:** `signer.pem` cert+private key.
- **Integration role:** Produces signed message verified by `cms_ver.c`.
- **Risks:** No optional signed attributes/policy tuning; file-based key handling only.

### `sources/security/openssl/demos/cms/cms_sign2.c`
- **Purpose:** Two-signer CMS signing flow.
- **Important symbols/config:** `CMS_sign(..., CMS_STREAM | CMS_PARTIAL)`, `CMS_add1_signer` twice, finalization via `SMIME_write_CMS`.
- **Dependencies:** `signer.pem`, `signer2.pem`, `sign.txt`.
- **Integration role:** Demonstrates incremental signer addition and multi-signer structure creation.
- **Risks:** Same fixed-input constraints; signer-order and cert material are static.

### `sources/security/openssl/demos/cms/cms_uncomp.c`
- **Purpose:** Uncompresses S/MIME compressed data (`smcomp.txt` -> `smuncomp.txt`).
- **Important symbols/config:** `SMIME_read_CMS`, `CMS_uncompress`.
- **Dependencies:** Output from `cms_comp.c`.
- **Integration role:** Consumer/completion step for compression demo.
- **Risks:** No content validation beyond API success/failure.

### `sources/security/openssl/demos/cms/cms_ver.c`
- **Purpose:** Verifies signed S/MIME (`smout.txt`) and writes verified content (`smver.txt`), also prints `signingTime` attributes.
- **Important symbols/config:** `X509_STORE`, `X509_STORE_add_cert`, `SMIME_read_CMS(in, &cont)`, `CMS_verify`, helper `print_signingTime`.
- **Dependencies:** `cacert.pem` trust anchor and signed message from signing demos.
- **Integration role:** Trust-validation endpoint for signing examples.
- **Risks:** `print_signingTime` does not guard `loc/attr` before dereference; malformed/missing attribute handling is fragile.

### `sources/security/openssl/demos/cms/comp.txt`
- **Purpose:** Plaintext compression input fixture.
- **Important symbols/config:** Contains simple repeated text with `Content-type: text/plain`.
- **Dependencies:** Read by `cms_comp.c`.
- **Integration role:** Deterministic sample content for compression behavior.
- **Risks:** Synthetic payload only; not representative of binary/multipart MIME edge cases.

### `sources/security/openssl/demos/cms/encr.txt`
- **Purpose:** Plaintext encryption input fixture.
- **Important symbols/config:** Minimal text body with MIME-like header line.
- **Dependencies:** Read by `cms_enc.c` and `cms_denc.c`.
- **Integration role:** Common input for detached and non-detached encryption flows.
- **Risks:** Tiny payload; does not exercise large-stream or non-text handling.

### `sources/security/openssl/demos/cms/sign.txt`
- **Purpose:** Plaintext signing input fixture.
- **Important symbols/config:** Simple test message with `Content-type` header.
- **Dependencies:** Read by `cms_sign.c` and `cms_sign2.c`.
- **Integration role:** Canonical signed content for verification demos.
- **Risks:** Limited coverage of MIME normalization/canonicalization edge cases.

### `sources/security/openssl/demos/cms/signer.pem`
- **Purpose:** Combined signer certificate and RSA private key for encryption/decryption/signing demos.
- **Important symbols/config:** PEM cert block + private key block in one file.
- **Dependencies:** Loaded by `cms_sign.c`, `cms_sign2.c`, `cms_enc.c`, `cms_dec.c`, `cms_denc.c`, `cms_ddec.c`.
- **Integration role:** Central actor identity for most demo workflows.
- **Risks:** Private key is intentionally public in repo; must be treated as non-secret test material only.

### `sources/security/openssl/demos/cms/signer2.pem`
- **Purpose:** Second signer identity (cert + private key) for multi-signer demo.
- **Important symbols/config:** PEM cert block + private key block.
- **Dependencies:** Used by `cms_sign2.c`.
- **Integration role:** Enables dual-signature CMS structure demonstration.
- **Risks:** Same key-exposure caveat as `signer.pem`; unsuitable outside demo context.

**Study notes across this group**
- The directory is a tightly coupled demo pipeline with hardcoded filenames, not a reusable CLI toolkit.
- Security posture is educational, not modern-hardening: embedded private keys, legacy 3DES encryption, minimal policy controls.
- Main conceptual split to study: detached vs non-detached CMS for both encryption and signatures, and where `CMS_STREAM`, `CMS_DETACHED`, `CMS_PARTIAL`, and `CMS_final` matter.

