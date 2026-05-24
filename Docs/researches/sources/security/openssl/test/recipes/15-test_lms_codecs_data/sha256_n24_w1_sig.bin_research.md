# Research: sources/security/openssl/test/recipes/15-test_lms_codecs_data/sha256_n24_w1_sig.bin

Source group: `group-027138-f193a34c44fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sha256_n24_w1_msg.bin`
- **Purpose / role:** Opaque message test vector paired with `sha256_n24_w1_sig.bin` and `sha256_n24_w1_pub.*` for LMS codec/signature tests.
- **Important config:** Name encodes parameter set `SHA256`, `N24`, `W1`.
- **Dependencies:** Consumed by OpenSSL LMS test recipe data loader; interpreted as raw bytes (not text).
- **Risks:** Any byte change/newline conversion breaks deterministic verification.
- **Study notes:** Treat as binary fixture; inspect only via hex tools when debugging.

### `sha256_n24_w1_pub.der`
- **Purpose / role:** DER-encoded LMS public key fixture for parser/codec coverage.
- **Important config:** Binary ASN.1/SPKI form corresponding to the same key as `.pem` and `.txt`.
- **Dependencies:** DER decoder path in OpenSSL key loading and LMS key codec tests.
- **Risks:** ASN.1 length/tag corruption causes parse failures not crypto failures.
- **Study notes:** Compare decoded key bytes against `sha256_n24_w1_pub.txt` `pub` field.

### `sha256_n24_w1_pub.pem`
- **Purpose / role:** PEM wrapper of the same LMS public key for PEM loader tests.
- **Important config:** Base64 block between `BEGIN/END PUBLIC KEY`.
- **Dependencies:** PEM->DER decode path + LMS key decode.
- **Risks:** Line-wrap/whitespace edits can invalidate fixture.
- **Study notes:** Should decode byte-identical to `sha256_n24_w1_pub.der`.

### `sha256_n24_w1_pub.txt`
- **Purpose / role:** Human-readable canonical description of the LMS public key parameters.
- **Important config:** `lms-type=SHA256-N24-H5 (0xa)`, `lm-ots-type=SHA256-N24-W1 (0x5)`, 16-byte `Id`, `K` value.
- **Dependencies:** Used as reference during fixture generation/validation; maps directly to binary key fields.
- **Risks:** Manual edits can desynchronize with `.der/.pem`.
- **Study notes:** `K` is the trailing key material; `pub` includes LMS type + OTS type + `Id` + `K`.

### `sha256_n24_w1_sig.bin`
- **Purpose / role:** Raw LMS signature fixture for the `sha256_n24_w1_*` tuple.
- **Important config:** Encodes LMS/LM-OTS signature structure in binary form (opaque here).
- **Dependencies:** LMS signature decoder + verify path in recipe tests.
- **Risks:** Truncation/byte drift causes verify mismatch; easy to mis-handle as text due size.
- **Study notes:** Validate only against matching message/public key set.

---

### `shake_n24_w1_msg.bin`
- **Purpose / role:** Message fixture for SHAKE/N24/W1 LMS parameter set tests.
- **Important config:** File name ties it to `shake_n24_w1_sig.bin` and `shake_n24_w1_pub.*`.
- **Dependencies:** Raw input bytes for LMS verify/sign codec tests.
- **Risks:** Binary corruption invalidates expected signature result.
- **Study notes:** Keep pairing strict within same prefix.

### `shake_n24_w1_pub.der`
- **Purpose / role:** DER LMS public key fixture for SHAKE-N24-W1 set.
- **Important config:** Binary SPKI representation matching `.pem/.txt`.
- **Dependencies:** ASN.1/DER key loader + LMS key decode paths.
- **Risks:** Subtle ASN.1 damage can look like algorithm support issues.
- **Study notes:** Cross-check with `.txt` type IDs `0x18` / `0x0d`.

### `shake_n24_w1_pub.pem`
- **Purpose / role:** PEM form of the same SHAKE-N24-W1 LMS public key.
- **Important config:** Encapsulated public key block.
- **Dependencies:** PEM parser, base64 decode, LMS key decoder.
- **Risks:** Header/footer or base64 edits break fixture loading.
- **Study notes:** Decode and compare to `.der` for equality.

### `shake_n24_w1_pub.txt`
- **Purpose / role:** Readable reference for SHAKE-N24-W1 key fields.
- **Important config:** `lms-type=SHAKE-N24-H25 (0x18)`, `lm-ots-type=SHAKE-N24-W1 (0xd)`, `Id`, `K`.
- **Dependencies:** Reference mapping for expected key bytes.
- **Risks:** Inconsistent textual values can mislead debugging if binary files unchanged.
- **Study notes:** `pub` field composition mirrors LMS public key serialization.

### `shake_n24_w1_sig.bin`
- **Purpose / role:** Signature fixture for SHAKE-N24-W1 message/key pair.
- **Important config:** Raw LMS signature bytes for this parameter set.
- **Dependencies:** LMS signature decode + verify implementation.
- **Risks:** Wrong pairing with other W/N variants yields false failures.
- **Study notes:** Use alongside `shake_n24_w1_msg.bin` only.

---

### `shake_n24_w2_msg.bin`
- **Purpose / role:** Message vector for SHAKE/N24/W2 tests.
- **Important config:** Prefix links to W2 signature/public key fixtures.
- **Dependencies:** Input to LMS verification test cases.
- **Risks:** Byte-level mutation breaks deterministic expected result.
- **Study notes:** Keep binary-safe handling in VCS/tools.

### `shake_n24_w2_pub.der`
- **Purpose / role:** DER key fixture for SHAKE-N24-W2 set.
- **Important config:** SPKI binary form of the public key.
- **Dependencies:** DER decode + LMS key parser.
- **Risks:** ASN.1 parsing errors can mask as LMS logic bugs.
- **Study notes:** Should match PEM decode and TXT fields.

### `shake_n24_w2_pub.pem`
- **Purpose / role:** PEM-encoded equivalent of `shake_n24_w2_pub.der`.
- **Important config:** Base64 key body under standard PUBLIC KEY headers.
- **Dependencies:** PEM loader and LMS key codec.
- **Risks:** Whitespace/base64 edits produce parse failures.
- **Study notes:** Use for PEM-vs-DER interoperability checks.

### `shake_n24_w2_pub.txt`
- **Purpose / role:** Parameter/reference dump for SHAKE-N24-W2 public key.
- **Important config:** `lms-type=SHAKE-N24-H20 (0x17)`, `lm-ots-type=SHAKE-N24-W2 (0xe)`, `Id`, `K`.
- **Dependencies:** Human-verifiable mapping to binary key representation.
- **Risks:** Drift from `.der/.pem` makes triage harder.
- **Study notes:** Compare `K` length/bytes with N24 expectations.

### `shake_n24_w2_sig.bin`
- **Purpose / role:** Signature vector for the W2/N24 SHAKE key/message set.
- **Important config:** Raw LMS signature payload (opaque from text view).
- **Dependencies:** Verify path expecting SHAKE-N24-W2 parameters.
- **Risks:** Pairing with wrong key type causes deterministic failure.
- **Study notes:** Best debug path is decode signature structure with LMS-aware tooling.

---

### `shake_n24_w4_msg.bin`
- **Purpose / role:** Message fixture for SHAKE/N24/W4 test scenario.
- **Important config:** Parameter tuple encoded in filename.
- **Dependencies:** LMS codec/verify tests for W4 chain.
- **Risks:** Non-binary-safe edits invalidate signature checks.
- **Study notes:** Keep synchronized with matching `*_sig.bin`.

### `shake_n24_w4_pub.der`
- **Purpose / role:** DER LMS public key fixture for SHAKE-N24-W4.
- **Important config:** ASN.1/SPKI binary key data.
- **Dependencies:** DER parser and LMS key import path.
- **Risks:** Corrupted DER often fails before LMS-level checks.
- **Study notes:** Validate parity against PEM/TXT.

### `shake_n24_w4_pub.pem`
- **Purpose / role:** PEM-form LMS public key for same W4 dataset.
- **Important config:** Public key base64 encapsulation.
- **Dependencies:** PEM decoder + LMS key codec.
- **Risks:** Formatting drift can break loading.
- **Study notes:** Useful for testing text-based key transport path.

### `shake_n24_w4_pub.txt`
- **Purpose / role:** Human-readable key metadata for SHAKE-N24-W4.
- **Important config:** `lms-type=SHAKE-N24-H10 (0x15)`, `lm-ots-type=SHAKE-N24-W4 (0xf)`, `Id`, `K`.
- **Dependencies:** Reference for expected serialized fields.
- **Risks:** Manual mismatch with binary fixtures.
- **Study notes:** Type IDs differentiate this set from W1/W2/W8 cases.

### `shake_n24_w4_sig.bin`
- **Purpose / role:** Signature fixture corresponding to W4 message/public key.
- **Important config:** Raw signature bytes; includes LMS/LM-OTS structured data.
- **Dependencies:** LMS verification path for SHAKE-N24-W4.
- **Risks:** Very sensitive to any byte change; large opaque blob increases accidental edit risk.
- **Study notes:** Verify only with same-prefix message/key files.

---

### `shake_n24_w8_msg.bin`
- **Purpose / role:** Message vector for SHAKE/N24/W8 tests.
- **Important config:** W8 variant marker in filename.
- **Dependencies:** Input fixture for verify/sign codec tests.
- **Risks:** Encoding/tooling may mis-handle non-text bytes.
- **Study notes:** Keep immutable across runs for reproducibility.

### `shake_n24_w8_pub.der`
- **Purpose / role:** DER public key fixture for SHAKE-N24-W8.
- **Important config:** Binary SPKI key representation.
- **Dependencies:** DER key decode + LMS key interpretation.
- **Risks:** ASN.1 corruption triggers loader errors.
- **Study notes:** Should decode to same material as PEM and TXT `pub`.

### `shake_n24_w8_pub.pem`
- **Purpose / role:** PEM-encoded LMS public key for W8 set.
- **Important config:** Standard PUBLIC KEY envelope.
- **Dependencies:** PEM decode and LMS parser integration tests.
- **Risks:** Line-ending/base64 changes break fixture.
- **Study notes:** Compare decoded bytes with `.der` for fixture integrity.

### `shake_n24_w8_pub.txt`
- **Purpose / role:** Textual key specification for SHAKE-N24-W8.
- **Important config:** `lms-type=SHAKE-N24-H15 (0x16)`, `lm-ots-type=SHAKE-N24-W8 (0x10)`, `Id`, `K`.
- **Dependencies:** Reference for parameter and key-byte validation.
- **Risks:** Divergence from DER/PEM confuses root-cause analysis.
- **Study notes:** Confirms this is N24 with W8 LM-OTS variant.

### `shake_n24_w8_sig.bin`
- **Purpose / role:** Signature fixture for the `shake_n24_w8` set.
- **Important config:** Opaque binary LMS signature payload.
- **Dependencies:** LMS verifier expecting W8/N24 parameters.
- **Risks:** Cross-using with other W variants fails by design.
- **Study notes:** Useful for regression coverage of larger Winternitz setting.

---

### `shake_n32_w1_msg.bin`
- **Purpose / role:** Message fixture for SHAKE/N32/W1 tests.
- **Important config:** `N32` indicates larger hash/output size family than N24.
- **Dependencies:** LMS verify tests for corresponding key/signature.
- **Risks:** Binary mutation invalidates expected result.
- **Study notes:** Distinguish N32 vectors from N24; they are not interchangeable.

### `shake_n32_w1_pub.der`
- **Purpose / role:** DER LMS public key for SHAKE-N32-W1.
- **Important config:** SPKI binary form; larger key material relative to N24 sets.
- **Dependencies:** DER/ASN.1 parser and LMS key decode.
- **Risks:** Parse-layer failures can hide parameter mismatch issues.
- **Study notes:** Decode and compare with TXT fields (`0x11`, `0x09` types).

### `shake_n32_w1_pub.pem`
- **Purpose / role:** PEM representation of same N32/W1 LMS public key.
- **Important config:** Base64-encoded SPKI under PUBLIC KEY headers.
- **Dependencies:** PEM parser path in key-loading tests.
- **Risks:** Formatting changes can break deterministic tests.
- **Study notes:** Should be byte-equivalent to DER after decode.

### `shake_n32_w1_pub.txt`
- **Purpose / role:** Human-readable reference for N32/W1 key parameters.
- **Important config:** `lms-type=SHAKE-N32-H15 (0x11)`, `lm-ots-type=SHAKE-N32-W1 (0x9)`, `Id`, 32-byte `K`.
- **Dependencies:** Used to reason about expected serialized key fields.
- **Risks:** If edited independently, can mislead while binaries remain correct.
- **Study notes:** `K` length reflects N32 family (larger than N24).

### `shake_n32_w1_sig.bin`
- **Purpose / role:** Raw signature fixture for the N32/W1 tuple.
- **Important config:** Binary LMS signature bound to matching msg/pub set.
- **Dependencies:** LMS signature decode + verify code paths.
- **Risks:** Large opaque blob is high-risk for accidental corruption in tooling.
- **Study notes:** Keep strict tuple consistency (`msg`, `pub`, `sig` same prefix).

---

### `shake_n32_w8_msg.bin`
- **Purpose / role:** Message fixture for SHAKE/N32/W8 parameter set tests.
- **Important config:** Filename encodes `N32` and `W8`.
- **Dependencies:** Input bytes for LMS verification fixture.
- **Risks:** Any text-mode processing changes bytes.
- **Study notes:** Use binary diff/hex for integrity checks.

### `shake_n32_w8_pub.der`
- **Purpose / role:** DER-encoded public key fixture for N32/W8.
- **Important config:** SPKI binary key; corresponds to `.pem` and `.txt`.
- **Dependencies:** DER parse + LMS key codec tests.
- **Risks:** Structural ASN.1 damage leads to key-load failures.
- **Study notes:** Cross-check decoded key bytes against TXT `pub`.

### `shake_n32_w8_pub.pem`
- **Purpose / role:** PEM form of the same N32/W8 LMS public key.
- **Important config:** Public key encapsulation with base64 body.
- **Dependencies:** PEM import path and LMS key decode.
- **Risks:** Header/footer or base64 edits break parser.
- **Study notes:** Use as transport-format counterpart to DER fixture.

### `shake_n32_w8_pub.txt`
- **Purpose / role:** Readable key metadata/reference for N32/W8.
- **Important config:** `lms-type=SHAKE-N32-H25 (0x13)`, `lm-ots-type=SHAKE-N32-W8 (0xc)`, `Id`, 32-byte `K`.
- **Dependencies:** Parameter sanity reference for this fixture set.
- **Risks:** Text/binary desync complicates debugging.
- **Study notes:** Confirms N32+W8 variant and exact key identifier.

### `shake_n32_w8_sig.bin`
- **Purpose / role:** Signature fixture for SHAKE-N32-W8 message/public key pair.
- **Important config:** Opaque LMS signature encoding, tied to this parameter set.
- **Dependencies:** LMS decoder/verify code in recipe `15-test_lms_codecs_data`.
- **Risks:** Wrong tuple pairing or accidental byte edits create hard-to-read failures.
- **Study notes:** When triaging failures, first verify fixture integrity across all three files (`msg`, `pub`, `sig`).

