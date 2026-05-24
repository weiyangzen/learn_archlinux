# Research: sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/rsa_1_sha512-cert.pub

Source group: `group-004307-48f95abdfb37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ecdsa_1`
- Purpose: PEM EC private key fixture (legacy `BEGIN EC PRIVATE KEY`). Key data: ECDSA P-256 material. Depends on: `ecdsa_1.pub`, `ecdsa_1.fp*`, `ecdsa_1.param.*`. Integration: parse/load/sign tests for legacy EC PEM. Risks/study: test-only secret in repo; compare derived pubkey with `.param.pub` for parser correctness.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ecdsa_1-cert.fp`
- Purpose: expected SHA256 fingerprint for cert fixture. Key data: `SHA256:8ty77f...`. Depends on: `ecdsa_1-cert.pub`. Integration: deterministic fingerprint assertion. Risks/study: drift if cert blob regenerated.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ecdsa_1-cert.pub`
- Purpose: OpenSSH ECDSA certificate public blob. Key data: `ecdsa-sha2-nistp256-cert-v01@openssh.com`. Depends on: `ecdsa_1` keypair and external CA-signing fixture. Integration: cert parse/print/verify-path tests. Risks/study: certificate metadata (validity/options) is opaque unless decoded in test helpers.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ecdsa_1.fp`
- Purpose: expected SHA256 fingerprint for `ecdsa_1.pub`. Depends on: `ecdsa_1.pub`. Integration: fingerprint output verification. Risks/study: hash algorithm/output format regressions are caught here.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ecdsa_1.fp.bb`
- Purpose: Bubble Babble fingerprint expectation. Depends on: `ecdsa_1.pub`. Integration: alternate fingerprint format tests (`-B`). Risks/study: catches encoding/wordlist formatting bugs.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ecdsa_1.param.curve`
- Purpose: canonical curve name expectation. Key data: `prime256v1`. Depends on: `ecdsa_1`. Integration: low-level EC parameter extraction tests. Risks/study: naming differences (`nistp256` vs `prime256v1`) are intentional mapping checks.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ecdsa_1.param.priv`
- Purpose: expected private scalar (hex). Depends on: `ecdsa_1`. Integration: verifies EC private component decoding. Risks/study: leading-zero handling is important in bigint parsing.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ecdsa_1.param.pub`
- Purpose: expected uncompressed EC public point (hex, `04...`). Depends on: `ecdsa_1`. Integration: checks derived/public point serialization. Risks/study: point format/endianness errors surface here.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ecdsa_1.pub`
- Purpose: OpenSSH public key line for `ecdsa_1`. Key data: `ecdsa-sha2-nistp256`. Depends on: `ecdsa_1`. Integration: parse/render/fingerprint reference. Risks/study: comment field (`ECDSA test key #1`) may be asserted by text-based tests.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ecdsa_1_pw`
- Purpose: passphrase-encrypted legacy EC PEM fixture. Key data: `Proc-Type` + `DEK-Info AES-128-CBC`. Depends on: `pw`. Integration: legacy PEM decryption tests. Risks/study: ensures OpenSSL-style PEM path still works.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ecdsa_2`
- Purpose: second EC private key fixture, larger curve. Key data: ECDSA secp521r1 material. Depends on: `ecdsa_2.pub`, `.fp*`, `.param.*`. Integration: multi-curve coverage. Risks/study: big-number boundaries for P-521.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ecdsa_2.fp`
- Purpose: SHA256 fingerprint expectation for `ecdsa_2.pub`. Integration: deterministic fingerprint check. Risks/study: validates high-bit/long-key hashing path.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ecdsa_2.fp.bb`
- Purpose: Bubble Babble fingerprint expectation for `ecdsa_2.pub`. Integration: alternate fingerprint formatter coverage. Risks/study: word-segmentation bugs detectable.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ecdsa_2.param.curve`
- Purpose: expected curve name. Key data: `secp521r1`. Integration: EC curve identification test. Risks/study: alias normalization path.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ecdsa_2.param.priv`
- Purpose: expected private scalar hex for `ecdsa_2`. Integration: EC private parse validation. Risks/study: long-scalar zero-padding behavior.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ecdsa_2.param.pub`
- Purpose: expected uncompressed public point hex for `ecdsa_2`. Integration: point serialization correctness. Risks/study: coordinate length checks for P-521.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ecdsa_2.pub`
- Purpose: OpenSSH public key line (`ecdsa-sha2-nistp521`). Integration: parser and formatter test input. Risks/study: confirms curve label emitted as `nistp521`.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ecdsa_n`
- Purpose: unencrypted OpenSSH private-key-v1 format fixture for ECDSA. Depends on: same key material as `ecdsa_1`. Integration: modern key container parsing. Risks/study: tests format conversion from legacy PEM to new container.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ecdsa_n_pw`
- Purpose: encrypted OpenSSH private-key-v1 ECDSA fixture. Key data: bcrypt KDF + `aes256-cbc`. Depends on: `pw`. Integration: new-format decryption/KDF handling tests. Risks/study: cipher/KDF metadata parsing regressions.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ecdsa_sk1`
- Purpose: security-key-backed ECDSA private-key reference (OpenSSH format). Key data: `sk-ecdsa-sha2-nistp256@openssh.com`, app string `ssh:`. Depends on: `ecdsa_sk1.pub`, `.fp*`, cert variant. Integration: FIDO/U2F key-handle parsing (not raw secret key). Risks/study: blob contains attestation/handle-like payload; format is special-case vs normal ECDSA.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ecdsa_sk1-cert.fp`
- Purpose: SHA256 fingerprint expectation for SK cert. Depends on: `ecdsa_sk1-cert.pub`. Integration: cert fingerprint stability checks for SK key type.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ecdsa_sk1-cert.pub`
- Purpose: OpenSSH cert for SK-ECDSA key. Key data: `sk-ecdsa-sha2-nistp256-cert-v01@openssh.com`. Depends on: SK pubkey + CA fixture. Integration: certificate parsing for hardware-backed key type. Risks/study: verifies cert path supports `sk-*` algorithms.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ecdsa_sk1.fp`
- Purpose: SHA256 fingerprint expectation for `ecdsa_sk1.pub`. Integration: fingerprinting of SK pubkey blobs.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ecdsa_sk1.fp.bb`
- Purpose: Bubble Babble fingerprint expectation for SK-ECDSA key. Integration: alternate format support for SK keys.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ecdsa_sk1.pub`
- Purpose: OpenSSH SK-ECDSA public key line. Key data: algorithm `sk-ecdsa-sha2-nistp256@openssh.com`. Integration: parser/serializer coverage for SK key type. Risks/study: includes application binding data.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ecdsa_sk1_pw`
- Purpose: encrypted OpenSSH private-key-v1 for SK-ECDSA. Depends on: `pw`. Integration: decryption tests for SK key blobs. Risks/study: large encrypted payload exercises robust keyfile reader.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ecdsa_sk2`
- Purpose: second SK-ECDSA private fixture for non-equality/selection tests. Depends on: `ecdsa_sk2.pub`, `.fp*`. Integration: multi-fixture differentiation checks. Risks/study: prevents accidental hard-coding to one SK blob.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ecdsa_sk2.fp`
- Purpose: SHA256 fingerprint expectation for `ecdsa_sk2.pub`. Integration: deterministic identity check.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ecdsa_sk2.fp.bb`
- Purpose: Bubble Babble fingerprint for second SK-ECDSA key. Integration: formatter coverage.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ecdsa_sk2.pub`
- Purpose: OpenSSH SK-ECDSA public key #2. Integration: parser/fingerprint tests with distinct SK key.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ed25519_1`
- Purpose: unencrypted OpenSSH private key fixture for Ed25519. Depends on: `ed25519_1.pub`, `.fp*`, cert variant. Integration: Ed25519 keyfile parse/sign tests. Risks/study: contains seed+public concatenation semantics specific to Ed25519.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ed25519_1-cert.fp`
- Purpose: expected SHA256 fingerprint for Ed25519 cert. Depends on: `ed25519_1-cert.pub`. Integration: cert fingerprint assertions.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ed25519_1-cert.pub`
- Purpose: OpenSSH Ed25519 certificate blob. Key data: `ssh-ed25519-cert-v01@openssh.com`. Depends on: Ed25519 key + CA fixture. Integration: cert parsing and display for Ed25519. Risks/study: options/principals live inside encoded blob.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ed25519_1.fp`
- Purpose: SHA256 fingerprint for `ed25519_1.pub`. Integration: baseline fingerprint stability.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ed25519_1.fp.bb`
- Purpose: Bubble Babble fingerprint for `ed25519_1.pub`. Integration: alternate output path.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ed25519_1.pub`
- Purpose: OpenSSH Ed25519 public key line. Integration: parse/render reference and matching target for private key tests.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ed25519_1_pw`
- Purpose: encrypted OpenSSH private key for Ed25519. Key data: bcrypt + `aes256-ctr`. Depends on: `pw`. Integration: passphrase unlock tests for Ed25519. Risks/study: cipher mode differs from some other fixtures (`cbc` vs `ctr`) to broaden coverage.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ed25519_2`
- Purpose: second Ed25519 private key fixture. Depends on: `ed25519_2.pub`, `.fp*`. Integration: non-equality and selection tests across multiple Ed25519 keys. Risks/study: embedded comment text appears same style as key #1; avoid relying on comment uniqueness.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ed25519_2.fp`
- Purpose: SHA256 fingerprint expectation for `ed25519_2.pub`. Integration: distinct identity verification.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ed25519_2.fp.bb`
- Purpose: Bubble Babble fingerprint for second Ed25519 key. Integration: formatter path with alternate input.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ed25519_2.pub`
- Purpose: OpenSSH Ed25519 public key #2. Integration: parser/fingerprint comparisons against key #1.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ed25519_sk1`
- Purpose: OpenSSH private-key-v1 fixture for SK-Ed25519 handle. Key data: `sk-ssh-ed25519@openssh.com`, app `ssh:`. Depends on: `ed25519_sk1.pub`, `.fp*`, cert variant. Integration: SK Ed25519 parsing/serialization tests. Risks/study: key file stores handle/metadata, not exportable hardware private key.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ed25519_sk1-cert.fp`
- Purpose: SHA256 fingerprint expectation for SK-Ed25519 cert. Depends on: `ed25519_sk1-cert.pub`. Integration: cert fingerprint checks for SK Ed25519.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ed25519_sk1-cert.pub`
- Purpose: OpenSSH certificate for SK-Ed25519 key. Key data: `sk-ssh-ed25519-cert-v01@openssh.com`. Depends on: SK pubkey + CA fixture. Integration: cert handling path for `sk-ssh-ed25519`. Risks/study: verifies cert logic is algorithm-agnostic across SK/non-SK classes.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ed25519_sk1.fp`
- Purpose: SHA256 fingerprint expectation for `ed25519_sk1.pub`. Integration: deterministic fingerprinting of SK Ed25519 blob.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ed25519_sk1.fp.bb`
- Purpose: Bubble Babble fingerprint for `ed25519_sk1.pub`. Integration: alternate fingerprint output coverage.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ed25519_sk1.pub`
- Purpose: OpenSSH SK-Ed25519 public key line. Integration: parser and key-type dispatch tests.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ed25519_sk1_pw`
- Purpose: encrypted OpenSSH private key fixture for SK-Ed25519. Depends on: `pw`. Integration: encrypted read path for SK keyfiles. Risks/study: large ciphertext helps catch truncation/IO bugs.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ed25519_sk2`
- Purpose: second SK-Ed25519 private fixture. Depends on: `ed25519_sk2.pub`, `.fp*`. Integration: multi-fixture differentiation for SK Ed25519.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ed25519_sk2.fp`
- Purpose: SHA256 fingerprint for `ed25519_sk2.pub`. Integration: identity assertion for second SK key.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ed25519_sk2.fp.bb`
- Purpose: Bubble Babble fingerprint for second SK Ed25519 key. Integration: alternate formatter check.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/ed25519_sk2.pub`
- Purpose: OpenSSH SK-Ed25519 public key #2. Integration: second input for parser/equality tests.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/pw`
- Purpose: shared passphrase fixture text. Key data: `mekmitasdigoat`. Depends on: all `*_pw` encrypted key files. Integration: deterministic decryption in unit tests. Risks/study: hard-coded plaintext is intentional in testdata, never production pattern.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/rsa_1`
- Purpose: legacy PEM RSA private key fixture (PKCS#1). Depends on: `rsa_1.pub`, `.fp*`, `.param.*`, cert variants. Integration: RSA parse/sign/serialize tests for classic format. Risks/study: includes full private factors; ensure tests treat as non-secret fixture.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/rsa_1-cert.fp`
- Purpose: SHA256 fingerprint expectation for RSA cert. Depends on: `rsa_1-cert.pub`. Integration: cert fingerprint regression check.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/rsa_1-cert.pub`
- Purpose: OpenSSH RSA certificate for key #1. Key data: `ssh-rsa-cert-v01@openssh.com`. Depends on: `rsa_1.pub` and CA signing fixture (appears Ed25519-signed by blob type). Integration: RSA cert parse/verify metadata tests. Risks/study: mixed algorithm paths (RSA subject, non-RSA CA possible) are important interoperability coverage.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/rsa_1.fp`
- Purpose: SHA256 fingerprint for `rsa_1.pub`. Integration: baseline fingerprint output checks.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/rsa_1.fp.bb`
- Purpose: Bubble Babble fingerprint for `rsa_1.pub`. Integration: alternate fingerprint renderer coverage.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/rsa_1.param.n`
- Purpose: expected RSA modulus `n` (hex). Depends on: `rsa_1`. Integration: RSA component extraction correctness.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/rsa_1.param.p`
- Purpose: expected prime factor `p` (hex). Depends on: `rsa_1`. Integration: private-factor parsing checks. Risks/study: bigint leading-zero normalization.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/rsa_1.param.q`
- Purpose: expected prime factor `q` (hex). Depends on: `rsa_1`. Integration: RSA CRT component validation path.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/rsa_1.pub`
- Purpose: OpenSSH RSA public key line for key #1. Integration: parser and fingerprint source fixture.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/rsa_1_pw`
- Purpose: encrypted legacy RSA PEM fixture. Key data: `Proc-Type` + `DEK-Info AES-128-CBC`. Depends on: `pw`. Integration: passphrase decryption path for PEM/PKCS#1.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/rsa_1_sha1`
- Purpose: duplicate RSA private key used specifically for SHA-1 cert-signature scenario. Depends on: `rsa_1_sha1.pub`, `rsa_1_sha1-cert.pub`. Integration: signature-algorithm policy tests. Risks/study: isolates algorithm behavior without changing key bits.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/rsa_1_sha1-cert.pub`
- Purpose: RSA certificate fixture whose signature algorithm path targets SHA-1 naming/policy. Depends on: `rsa_1_sha1` and CA fixture. Integration: acceptance/rejection behavior for legacy `ssh-rsa` cert signatures/options. Risks/study: high-value regression target as SHA-1 handling changed across OpenSSH releases.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/rsa_1_sha1.pub`
- Purpose: public key companion for `rsa_1_sha1`. Integration: keeps algorithm test set self-contained though key bytes match `rsa_1.pub`.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/rsa_1_sha512`
- Purpose: duplicate RSA private key used for SHA-512 cert-signature scenario. Depends on: `rsa_1_sha512.pub`, `rsa_1_sha512-cert.pub`. Integration: stronger RSA-SHA2 cert algorithm coverage.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/rsa_1_sha512-cert.pub`
- Purpose: RSA certificate fixture for `rsa-sha2-512` signature path. Depends on: `rsa_1_sha512` and CA fixture. Integration: verifies parser/validator supports modern RSA-SHA2 cert signatures. Risks/study: compare behavior directly with `_sha1-cert.pub` in policy tests.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/rsa_1_sha512.pub`
- Purpose: public key companion for `rsa_1_sha512`. Integration: algorithm-specific test fixture pairing.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/rsa_2`
- Purpose: larger RSA private key fixture (PKCS#1) distinct from `rsa_1`. Depends on: `rsa_2.pub`, `.fp*`, `.param.*`. Integration: key-size/CRT path coverage and non-equality checks. Risks/study: catches assumptions tied to one modulus size/value.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/rsa_2.fp`
- Purpose: SHA256 fingerprint expectation for `rsa_2.pub`. Integration: deterministic fingerprint for second RSA key.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/rsa_2.fp.bb`
- Purpose: Bubble Babble fingerprint expectation for `rsa_2.pub`. Integration: alternate formatter with second RSA vector.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/rsa_2.param.n`
- Purpose: expected modulus `n` for `rsa_2`. Integration: RSA parameter extraction test.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/rsa_2.param.p`
- Purpose: expected prime `p` for `rsa_2`. Integration: private-factor parser validation.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/rsa_2.param.q`
- Purpose: expected prime `q` for `rsa_2`. Integration: CRT-related parameter checks.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/rsa_2.pub`
- Purpose: OpenSSH RSA public key #2. Integration: parser/fingerprint and comparison tests versus `rsa_1.pub`.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/rsa_n`
- Purpose: unencrypted OpenSSH private-key-v1 RSA fixture for key #1 material. Depends on: `rsa_1`-equivalent pub/fingerprint data. Integration: modern container parse/load tests for RSA. Risks/study: validates conversion-equivalence between PEM and OpenSSH v1 encodings.

### `sources/base-system/openssh-portable/regress/unittests/sshkey/testdata/rsa_n_pw`
- Purpose: encrypted OpenSSH private-key-v1 RSA fixture. Key data: bcrypt KDF + `aes256-cbc`. Depends on: `pw`. Integration: encrypted new-format reader tests for RSA. Risks/study: useful for KDF/cipher compatibility regression coverage.

