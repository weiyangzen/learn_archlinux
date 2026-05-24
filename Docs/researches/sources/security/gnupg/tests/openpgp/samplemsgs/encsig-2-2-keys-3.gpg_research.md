# Research: sources/security/gnupg/tests/openpgp/samplemsgs/encsig-2-2-keys-3.gpg

Source group: `group-026503-9c15922fce8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnupg/tests/openpgp/samplemsgs/clearsig-1-key-1.asc`
- Purpose: ASCII-armored cleartext signature sample with one signer.
- Important symbols/configuration: `BEGIN PGP SIGNED MESSAGE`, `Hash: SHA256`, one `PGP SIGNATURE` block, `Version: GnuPG v2`.
- Dependencies: OpenPGP cleartext-signature parser and SHA-256 verification path.
- Integration role: Baseline fixture for single-signature cleartext verification tests.
- Risks: Header canonicalization and line-ending handling can cause false verification failures.
- Study notes: Good reference for minimal one-signer cleartext format.

## `sources/security/gnupg/tests/openpgp/samplemsgs/clearsig-2-keys-1.asc`
- Purpose: Cleartext signature sample carrying two signatures.
- Important symbols/configuration: One signed text body, then concatenated signature packets in same armor block.
- Dependencies: Multi-signature parsing and per-signer verification logic.
- Integration role: Tests accepting multiple valid signers over identical canonicalized text.
- Risks: Implementations may stop after first signature or mishandle packet boundaries.
- Study notes: Useful for “all/any signer” policy behavior checks.

## `sources/security/gnupg/tests/openpgp/samplemsgs/clearsig-2-keys-2.asc`
- Purpose: Two-signature cleartext sample with reversed signature ordering relative to peer fixture.
- Important symbols/configuration: Contains both EdDSA-like (`iHsE...`) and RSA-like (`iQE0...`) packet encodings.
- Dependencies: Algorithm-agnostic multi-sig verification.
- Integration role: Confirms verifier does not rely on signer order.
- Risks: Order-sensitive bugs in signature iteration.
- Study notes: Pair with `clearsig-2-keys-1.asc` for permutation tests.

## `sources/security/gnupg/tests/openpgp/samplemsgs/enc-1-key-1.asc`
- Purpose: Armored encrypted message to one recipient.
- Important symbols/configuration: `BEGIN PGP MESSAGE`, `Version: GnuPG v2`.
- Dependencies: Public-key decryption path and armor decoder.
- Integration role: Canonical single-recipient encrypted fixture (ASCII).
- Risks: Armor corruption vs packet corruption need distinct error handling.
- Study notes: Compare with `.gpg` sibling for binary/ASCII parity.

## `sources/security/gnupg/tests/openpgp/samplemsgs/enc-1-key-1.gpg`
- Purpose: Binary form of one-recipient encrypted sample.
- Important symbols/configuration: Raw OpenPGP packet bytes (non-armored).
- Dependencies: Binary packet parser and decryption flow.
- Integration role: Ensures behavior parity between armored and binary inputs.
- Risks: Encoding assumptions (UTF-8/text) can break binary parsing.
- Study notes: Useful for parser fuzz-baseline comparisons.

## `sources/security/gnupg/tests/openpgp/samplemsgs/enc-1-key-2.asc`
- Purpose: Alternate one-recipient encrypted sample (different recipient/key material).
- Important symbols/configuration: Larger armored payload than key-1 variant.
- Dependencies: Recipient key lookup and session key unwrap.
- Integration role: Broadens key-algorithm/packet-shape coverage.
- Risks: Key-ID matching issues if test keyring setup is incomplete.
- Study notes: Validate recipient selection diagnostics.

## `sources/security/gnupg/tests/openpgp/samplemsgs/enc-1-key-2.gpg`
- Purpose: Binary counterpart for `enc-1-key-2.asc`.
- Important symbols/configuration: Raw encrypted packet stream.
- Dependencies: Binary OpenPGP decoder.
- Integration role: Confirms decryption path consistency across transport encoding.
- Risks: Truncated-byte handling differences from armor path.
- Study notes: Pairwise diff at packet level can help parser debugging.

## `sources/security/gnupg/tests/openpgp/samplemsgs/enc-2-keys-1.asc`
- Purpose: Encrypted message addressed to two regular recipients.
- Important symbols/configuration: Multiple PKESK packets before encrypted data.
- Dependencies: Multi-recipient recipient-list parsing; any matching secret key can decrypt.
- Integration role: Tests recipient fan-out and decryption with either private key.
- Risks: Parser may incorrectly bind only first recipient packet.
- Study notes: Good fixture for recipient enumeration output.

## `sources/security/gnupg/tests/openpgp/samplemsgs/enc-2-keys-1.gpg`
- Purpose: Binary form of two-recipient encrypted sample.
- Important symbols/configuration: Raw multi-recipient packet sequence.
- Dependencies: Binary packet iteration over multiple key-encrypted session keys.
- Integration role: Coverage for non-armored multi-recipient decrypt.
- Risks: Packet-boundary bugs more visible in binary mode.
- Study notes: Useful with low-level packet dump tooling.

## `sources/security/gnupg/tests/openpgp/samplemsgs/enc-2-keys-2.asc`
- Purpose: Another two-recipient encrypted sample (different packet composition).
- Important symbols/configuration: Includes two recipient sections with distinct encodings.
- Dependencies: Robust handling of mixed recipient packet variants.
- Integration role: Expands interoperability coverage beyond single fixture.
- Risks: Assumptions about packet ordering/algorithm homogeneity.
- Study notes: Use to verify key preference fallback paths.

## `sources/security/gnupg/tests/openpgp/samplemsgs/enc-2-keys-2.gpg`
- Purpose: Binary counterpart to `enc-2-keys-2.asc`.
- Important symbols/configuration: Raw multi-recipient encrypted packets.
- Dependencies: Binary parser + decryptor.
- Integration role: Confirms equivalent semantics to armored version.
- Risks: Incomplete EOF checks can silently accept truncation.
- Study notes: Good negative-test base when byte-flipped.

## `sources/security/gnupg/tests/openpgp/samplemsgs/enc-2-keys-hh-1.asc`
- Purpose: Two-recipient encrypted sample with both recipients hidden (anonymous).
- Important symbols/configuration: Human-readable preface indicates key IDs `0000000000000000`.
- Dependencies: Hidden-recipient decryption logic (trial decrypt across secret keys).
- Integration role: Tests privacy-preserving recipient metadata behavior.
- Risks: Leaking recipient IDs in logs/UI despite hidden packets.
- Study notes: Critical for “throw-keyids” style feature validation.

## `sources/security/gnupg/tests/openpgp/samplemsgs/enc-2-keys-hr-1.asc`
- Purpose: Mixed recipient privacy sample: one hidden, one regular recipient.
- Important symbols/configuration: Preface lists one zero key ID and one explicit key ID.
- Dependencies: Hybrid recipient matching (explicit + anonymous).
- Integration role: Ensures mixed-mode recipient handling works.
- Risks: Incorrectly treating hidden recipient as malformed.
- Study notes: Good test for UX recipient reporting.

## `sources/security/gnupg/tests/openpgp/samplemsgs/enc-2-keys-rh-1.asc`
- Purpose: Mixed privacy sample with regular first, hidden second recipient.
- Important symbols/configuration: Preface order differs from `hr` fixture.
- Dependencies: Order-independent recipient packet processing.
- Integration role: Catches order-sensitive bugs in mixed recipient parsing.
- Risks: Early-exit logic may skip trailing hidden recipient packet.
- Study notes: Pair with `enc-2-keys-hr-1.asc` for permutation coverage.

## `sources/security/gnupg/tests/openpgp/samplemsgs/enc-sym-cfb-1.asc`
- Purpose: Symmetric encryption sample using passphrase and AES128.CFB.
- Important symbols/configuration: Embedded comment states plaintext and passphrase (`password`).
- Dependencies: S2K processing + CFB decryption path.
- Integration role: Deterministic regression fixture for legacy symmetric mode.
- Risks: Passphrase fixtures must remain test-only; never production secrets.
- Study notes: Useful for compatibility with older OpenPGP implementations.

## `sources/security/gnupg/tests/openpgp/samplemsgs/enc-sym-cfb-2.asc`
- Purpose: Symmetric sample using AES256.CFB.
- Important symbols/configuration: Explicit mode/cipher note in preface.
- Dependencies: AES-256 CFB implementation and passphrase KDF path.
- Integration role: Cipher-strength variant of symmetric CFB tests.
- Risks: Confusing cipher mismatch with wrong-passphrase errors.
- Study notes: Compare outputs/metadata with AES128 counterpart.

## `sources/security/gnupg/tests/openpgp/samplemsgs/enc-sym-ocb-1.asc`
- Purpose: Symmetric AEAD sample using AES128.OCB.
- Important symbols/configuration: Preface says it matches rfc4880bis sample.
- Dependencies: AEAD OCB parser/decryptor, nonce/tag validation.
- Integration role: Standards-aligned AEAD interoperability fixture.
- Risks: Incorrect AAD/tag handling can produce unsafe acceptances.
- Study notes: High-value fixture for spec conformance.

## `sources/security/gnupg/tests/openpgp/samplemsgs/enc-sym-ocb-2.asc`
- Purpose: Symmetric AEAD sample using AES256.OCB.
- Important symbols/configuration: Same plaintext/passphrase pattern as OCB-1 with stronger key size.
- Dependencies: AES-256 OCB path.
- Integration role: Confirms AEAD implementation across key sizes.
- Risks: Mode support gating may silently fall back.
- Study notes: Pair with OCB-1 for algorithm matrix tests.

## `sources/security/gnupg/tests/openpgp/samplemsgs/encsig-2-2-keys-3.asc`
- Purpose: Large encrypted+signed sample involving two recipients/two-key context.
- Important symbols/configuration: Very long armored payload; likely combines encryption and signatures.
- Dependencies: Decryption then signature extraction/verification pipeline.
- Integration role: Stress fixture for nested packet handling.
- Risks: Memory/streaming edge cases due to payload size.
- Study notes: Good for performance and incremental parser tests.

## `sources/security/gnupg/tests/openpgp/samplemsgs/encsig-2-2-keys-3.gpg`
- Purpose: Binary counterpart of previous large encrypted+signed sample.
- Important symbols/configuration: Raw packets likely containing multiple PKESK + signed literal data.
- Dependencies: Binary parser, streaming decrypt, signature verify.
- Integration role: Non-armored stress coverage.
- Risks: Subtle parser desync on malformed/truncated binary chunks.
- Study notes: Prefer packet-dump tools for triage.

## `sources/security/gnupg/tests/openpgp/samplemsgs/encsig-2-2-keys-4.asc`
- Purpose: Variant large encrypted+signed sample with different content/packet structure.
- Important symbols/configuration: Multi-block armored message with substantial ciphertext length.
- Dependencies: Same nested decrypt+verify path; potential algorithm variance.
- Integration role: Additional regression vector for complex message handling.
- Risks: Hidden assumptions from one fixture may fail on this variant.
- Study notes: Use alongside `...-3.*` to catch brittle parsing logic.

## `sources/security/gnupg/tests/openpgp/samplemsgs/encsig-2-2-keys-4.gpg`
- Purpose: Binary form of `encsig-2-2-keys-4.asc`.
- Important symbols/configuration: Raw encrypted/signed packet stream.
- Dependencies: Binary OpenPGP decoding and signature verification after decrypt.
- Integration role: Confirms parity with armored large variant.
- Risks: Binary-specific truncation and packet-length parsing bugs.
- Study notes: Useful corpus seed for robustness testing.

## `sources/security/gnupg/tests/openpgp/samplemsgs/encsig-2-keys-1.asc`
- Purpose: Encrypted+signed sample with two-key context (smaller than `2-2-keys-*`).
- Important symbols/configuration: Armored `PGP MESSAGE`, mid-size payload.
- Dependencies: Combined decrypt + verify logic.
- Integration role: Core fixture for standard sign-then-encrypt workflows.
- Risks: Signature status may be lost if decrypt API only returns plaintext.
- Study notes: Good baseline before testing very large fixtures.

## `sources/security/gnupg/tests/openpgp/samplemsgs/encsig-2-keys-1.gpg`
- Purpose: Binary counterpart for `encsig-2-keys-1.asc`.
- Important symbols/configuration: Raw mixed packets.
- Dependencies: Binary decryption plus signature extraction.
- Integration role: Ensures transport encoding does not alter trust result.
- Risks: Different codepaths for armor/binary can diverge in status output.
- Study notes: Validate identical verification metadata across pair.

## `sources/security/gnupg/tests/openpgp/samplemsgs/encsig-2-keys-2.asc`
- Purpose: Alternate encrypted+signed sample (two-key context).
- Important symbols/configuration: Different ciphertext/signature packet mix from `...-1`.
- Dependencies: Same combined pipeline with broader packet-shape tolerance.
- Integration role: Regression breadth for sign+encrypt.
- Risks: Assumptions about preferred cipher/compression/signature algorithms.
- Study notes: Add to matrix for cross-algo acceptance tests.

## `sources/security/gnupg/tests/openpgp/samplemsgs/encsig-2-keys-2.gpg`
- Purpose: Binary version of `encsig-2-keys-2.asc`.
- Important symbols/configuration: Raw bytes for same semantic message class.
- Dependencies: Binary parser and decrypt+verify implementation.
- Integration role: Completes paired coverage.
- Risks: Harder manual inspection without packet dump.
- Study notes: Useful for byte-level mutation tests.

## `sources/security/gnupg/tests/openpgp/samplemsgs/encsig-2-keys-3.asc`
- Purpose: Third encrypted+signed armored variant in two-key family.
- Important symbols/configuration: Mid-large payload with distinct packet ordering.
- Dependencies: Robust nested packet traversal.
- Integration role: Prevents overfitting to first two fixtures.
- Risks: Order-sensitive signature detection bugs.
- Study notes: Compare verification outputs across `encsig-2-keys-{1,2,3,4}`.

## `sources/security/gnupg/tests/openpgp/samplemsgs/encsig-2-keys-3.gpg`
- Purpose: Binary counterpart of `encsig-2-keys-3.asc`.
- Important symbols/configuration: Raw sign+encrypt packet stream.
- Dependencies: Binary decode/decrypt/verify.
- Integration role: Binary parity for variant 3.
- Risks: Parser robustness under large binary payload.
- Study notes: Candidate for integration test timeout tuning.

## `sources/security/gnupg/tests/openpgp/samplemsgs/encsig-2-keys-4.asc`
- Purpose: Fourth armored encrypted+signed variant.
- Important symbols/configuration: Long ciphertext; likely exercises additional packet combinations.
- Dependencies: End-to-end decrypt+verify path.
- Integration role: Final broad regression vector in this family.
- Risks: Complex fixtures can hide flaky tests if assertions are too weak.
- Study notes: Ensure assertions check both plaintext and signature identity/status.

## `sources/security/gnupg/tests/openpgp/samplemsgs/encsig-2-keys-4.gpg`
- Purpose: Binary version of `encsig-2-keys-4.asc`.
- Important symbols/configuration: Raw packet stream.
- Dependencies: Binary parser and crypto pipeline.
- Integration role: Completes sign+encrypt binary fixture set.
- Risks: Diagnostic opacity without structured packet dumps.
- Study notes: Keep paired expected outputs synchronized with `.asc`.

## `sources/security/gnupg/tests/openpgp/samplemsgs/encz0-1-key-1.asc`
- Purpose: Encrypted sample likely targeting `z0` (no/zero compression) path.
- Important symbols/configuration: One-recipient armored message.
- Dependencies: Public-key decryption and literal-data handling with minimal compression transforms.
- Integration role: Regression for compression-related encryption edge cases.
- Risks: Filename semantics (`z0`) must match test harness expectations.
- Study notes: Compare with non-`z0` encrypted fixtures.

## `sources/security/gnupg/tests/openpgp/samplemsgs/encz0-1-key-2.asc`
- Purpose: Alternate `z0` one-recipient encrypted sample.
- Important symbols/configuration: Different recipient/key packet profile.
- Dependencies: Same as above with recipient variation.
- Integration role: Ensures `z0` behavior independent of recipient key.
- Risks: Misclassified fixture could mask compression bugs.
- Study notes: Validate decompression flags/status in test logs.

## `sources/security/gnupg/tests/openpgp/samplemsgs/issue2419.asc`
- Purpose: Minimal armored file reproducer for issue-specific parser behavior.
- Important symbols/configuration: `BEGIN PGP ARMORED FILE`, tiny payload `AA==`.
- Dependencies: Armor frame parser, dearmor tool path.
- Integration role: Regression guard for issue #2419 handling.
- Risks: Tiny inputs can trigger boundary bugs (empty packet/body handling).
- Study notes: Good negative/edge-case fixture.

## `sources/security/gnupg/tests/openpgp/samplemsgs/mail-test-1.eml`
- Purpose: Plaintext MIME mail sample for mail integration tests.
- Important symbols/configuration: Standard RFC 5322 headers; `Content-Type: text/plain`.
- Dependencies: Mail parser and text extraction pipeline.
- Integration role: Baseline for `gpg-mail-tube`/mail workflow tests.
- Risks: Header-date/timezone normalization differences.
- Study notes: Useful control sample without attachments.

## `sources/security/gnupg/tests/openpgp/samplemsgs/mail-test-2.eml`
- Purpose: Multipart MIME test mail with attachment.
- Important symbols/configuration: `multipart/mixed` boundary and base64 attachment `lucky.txt`.
- Dependencies: MIME part parsing, attachment extraction/decoding.
- Integration role: Tests mail handling beyond simple body-only messages.
- Risks: Boundary parsing and transfer-encoding decoding bugs.
- Study notes: Attachment decodes to emoji/text payload; good UTF-8 path check.

## `sources/security/gnupg/tests/openpgp/samplemsgs/pqc-sample-1.enc.asc`
- Purpose: PQC-hybrid encrypted sample (`ky768_cv25519`) with embedded diagnostics.
- Important symbols/configuration: Includes key fingerprints/keygrips and `--debug=crypto` traces (`DEK`, ECC/Kyber shared values, KEK, nonce/authdata).
- Dependencies: Hybrid OpenPGP recipient support (classical ECDH + Kyber), AES256.OCB decryption.
- Integration role: Reference vector for PQC implementation and debugging.
- Risks: Debug section exposes sensitive intermediate secrets; must stay test-only.
- Study notes: High-value for step-by-step crypto pipeline validation.

## `sources/security/gnupg/tests/openpgp/samplemsgs/pqc-sample-2.enc.asc`
- Purpose: PQC-hybrid sample with `ky1024_cv448`.
- Important symbols/configuration: X448 curve parameters plus Kyber diagnostics and session key trace.
- Dependencies: X448 ECDH + Kyber hybrid KEM and OCB data decryption.
- Integration role: Broadens PQC coverage across larger classical curve variant.
- Risks: Verbose debug content could be mishandled in production logging.
- Study notes: Compare with sample-1 to verify curve-dependent behavior.

## `sources/security/gnupg/tests/openpgp/samplemsgs/pqc-sample-3.enc.asc`
- Purpose: PQC-hybrid sample using `ky768_bp256`.
- Important symbols/configuration: brainpoolP256r1 ECC diagnostics plus Kyber traces.
- Dependencies: Brainpool ECDH + Kyber hybrid path.
- Integration role: Confirms non-Curve25519 classical component support.
- Risks: Curve/OID mapping bugs can break decryption despite valid packets.
- Study notes: Good for testing multi-curve negotiation tables.

## `sources/security/gnupg/tests/openpgp/samplemsgs/pqc-sample-4.enc.asc`
- Purpose: PQC-hybrid sample using `ky1024_bp384`.
- Important symbols/configuration: brainpoolP384r1 diagnostics, hybrid KEK derivation traces.
- Dependencies: BrainpoolP384 + Kyber1024 handling.
- Integration role: Extends PQC fixtures to larger brainpool curve.
- Risks: Big-number and buffer-size assumptions.
- Study notes: Useful stress case for curve-parameter parsing.

## `sources/security/gnupg/tests/openpgp/samplemsgs/pqc-sample-5.enc.asc`
- Purpose: PQC-hybrid sample using `ky1024_bp512`.
- Important symbols/configuration: brainpoolP512r1 diagnostics with full hybrid trace.
- Dependencies: Largest brainpool fixture in set plus Kyber1024.
- Integration role: High-end regression for hybrid implementation limits.
- Risks: Computational/performance overhead can expose timing/test-timeout issues.
- Study notes: Validate deterministic test expectations despite large-key operations.

## `sources/security/gnupg/tests/openpgp/samplemsgs/revoke-2D727CC768697734.asc`
- Purpose: Revocation certificate sample.
- Important symbols/configuration: `PGP PUBLIC KEY BLOCK` with comment “This is a revocation certificate.”
- Dependencies: Key import and revocation processing logic.
- Integration role: Tests revocation application and trust-state updates.
- Risks: Incorrect revocation scope handling can over/under-revoke keys.
- Study notes: Essential for key lifecycle test coverage.

## `sources/security/gnupg/tests/openpgp/samplemsgs/sig-1-key-1.asc`
- Purpose: Detached signature (armored) from one key.
- Important symbols/configuration: `BEGIN PGP SIGNATURE`, small packet (`iHsE...`).
- Dependencies: Detached signature verification against external data.
- Integration role: Baseline single-signer detached signature fixture.
- Risks: Verifying wrong canonical text target.
- Study notes: Pair with known plaintext (likely `signed-data-1.txt` or test harness input).

## `sources/security/gnupg/tests/openpgp/samplemsgs/sig-1-key-1.sig`
- Purpose: Binary detached signature counterpart.
- Important symbols/configuration: Raw signature packet bytes.
- Dependencies: Binary signature parser.
- Integration role: Confirms detached verification works without armor.
- Risks: Text/binary mode mismatches in verified content.
- Study notes: Must share exact signed bytes with `.asc` test case.

## `sources/security/gnupg/tests/openpgp/samplemsgs/sig-1-key-2.asc`
- Purpose: Single detached signature from second key.
- Important symbols/configuration: RSA-like packet format (`iQE0...`).
- Dependencies: Algorithm-specific verifier for signer key type.
- Integration role: Adds second signer/algorithm coverage.
- Risks: Key selection ambiguity in keyrings with multiple similar UIDs.
- Study notes: Useful for signer-identity assertions.

## `sources/security/gnupg/tests/openpgp/samplemsgs/sig-1-key-2.sig`
- Purpose: Binary counterpart of `sig-1-key-2.asc`.
- Important symbols/configuration: Raw detached signature bytes.
- Dependencies: Binary detached signature verification path.
- Integration role: Non-armored detached signature regression.
- Risks: Parser behavior divergence from armored equivalent.
- Study notes: Keep expected signer fingerprint explicit in tests.

## `sources/security/gnupg/tests/openpgp/samplemsgs/sig-2-keys-1.asc`
- Purpose: Two detached signatures bundled in one armored block.
- Important symbols/configuration: Contains two sequential signature packets (different signers/algorithms).
- Dependencies: Multi-detached-signature iteration and per-signature reporting.
- Integration role: Tests multi-signer detached verification.
- Risks: Verifier may only surface first result.
- Study notes: Check both validity statuses are emitted.

## `sources/security/gnupg/tests/openpgp/samplemsgs/sig-2-keys-1.sig`
- Purpose: Binary multi-signature detached sample.
- Important symbols/configuration: Raw concatenated signature packets.
- Dependencies: Binary multi-packet detached verification.
- Integration role: Equivalent of `sig-2-keys-1.asc` for binary mode.
- Risks: Packet boundary misread can hide second signature.
- Study notes: Good for parser incremental-read tests.

## `sources/security/gnupg/tests/openpgp/samplemsgs/sig-2-keys-2.asc`
- Purpose: Alternate ordering/content for two detached signatures.
- Important symbols/configuration: Starts with one signature type then adds second (`FggA...`) packet set.
- Dependencies: Order-independent multi-signature handling.
- Integration role: Catches assumptions introduced by `sig-2-keys-1`.
- Risks: Misordered trust reporting.
- Study notes: Validate stable output ordering policy in tooling.

## `sources/security/gnupg/tests/openpgp/samplemsgs/sig-2-keys-2.sig`
- Purpose: Binary counterpart of `sig-2-keys-2.asc`.
- Important symbols/configuration: Concatenated raw signature packets.
- Dependencies: Binary multi-sig verification.
- Integration role: Completes detached multi-signature matrix.
- Risks: Similar to above; binary packet offsets critical.
- Study notes: Helpful for regression of parser refactors.

## `sources/security/gnupg/tests/openpgp/samplemsgs/signed-1-key-1.asc`
- Purpose: Armored signed message (not detached), one signer.
- Important symbols/configuration: `BEGIN PGP MESSAGE` containing compressed/signed literal data.
- Dependencies: Message decrypt/decompress/read + embedded signature verify path.
- Integration role: Tests inline-signed message handling.
- Risks: Confusion between literal data decode and signature status propagation.
- Study notes: Distinct from cleartext signatures and detached signatures.

## `sources/security/gnupg/tests/openpgp/samplemsgs/signed-1-key-1.gpg`
- Purpose: Binary version of signed message with one signer.
- Important symbols/configuration: Raw packet chain likely includes compressed + one-pass signature + literal data.
- Dependencies: Binary parser and signed-message verification logic.
- Integration role: Non-armored inline signed coverage.
- Risks: Streaming verification edge cases on large packet chains.
- Study notes: Pair with `.asc` for output equivalence.

## `sources/security/gnupg/tests/openpgp/samplemsgs/signed-1-key-2.asc`
- Purpose: Alternate one-signer inline-signed armored message.
- Important symbols/configuration: Different compressed payload content from key-1 variant.
- Dependencies: Same signed-message pipeline with different signer key.
- Integration role: Signer/algorithm diversity for inline signatures.
- Risks: Key binding failures if signer key absent.
- Study notes: Compare signature metadata with key-1 fixture.

## `sources/security/gnupg/tests/openpgp/samplemsgs/signed-1-key-2.gpg`
- Purpose: Binary counterpart to `signed-1-key-2.asc`.
- Important symbols/configuration: Raw signed message packets.
- Dependencies: Binary signed-message parsing.
- Integration role: Completes one-signer inline signed pair set.
- Risks: Compression packet handling differences in binary mode.
- Study notes: Useful in packet-level decode debugging.

## `sources/security/gnupg/tests/openpgp/samplemsgs/signed-2-keys-1.asc`
- Purpose: Inline-signed message with two signatures.
- Important symbols/configuration: Armored message likely containing two one-pass/signature packets.
- Dependencies: Multi-signature inline verification.
- Integration role: Tests “signed by multiple keys” in non-detached form.
- Risks: Missing second signature result in status output.
- Study notes: Important complement to `sig-2-keys-*` detached fixtures.

## `sources/security/gnupg/tests/openpgp/samplemsgs/signed-2-keys-1.gpg`
- Purpose: Binary version of two-signer inline message.
- Important symbols/configuration: Raw multi-signature packet chain.
- Dependencies: Binary multi-inline-signature verifier.
- Integration role: Ensures transport-independent handling.
- Risks: Packet-order assumptions with one-pass signatures.
- Study notes: Use with deep packet dump when debugging signer order.

## `sources/security/gnupg/tests/openpgp/samplemsgs/signed-2-keys-2.asc`
- Purpose: Alternate two-signer inline-signed armored sample.
- Important symbols/configuration: Different textual payload/compression and signature ordering.
- Dependencies: Robust parser for variant inline signature layouts.
- Integration role: Additional regression depth for multi-signer signed messages.
- Risks: Canonical text extraction from literal data may differ across implementations.
- Study notes: Validate both signatures and extracted plaintext bytes.

## `sources/security/gnupg/tests/openpgp/samplemsgs/signed-2-keys-2.gpg`
- Purpose: Binary counterpart of `signed-2-keys-2.asc`.
- Important symbols/configuration: Raw packet stream for variant two-signer inline message.
- Dependencies: Binary parser + multi-signature verifier.
- Integration role: Final binary fixture in signed-2-keys family.
- Risks: Hard-to-debug failures without packet introspection.
- Study notes: Keep deterministic expected status for each signer.

## `sources/security/gnupg/tests/openpgp/samplemsgs/signed-data-1.txt`
- Purpose: Plaintext reference payload used for signing tests.
- Important symbols/configuration: Fixed quote text with line breaks/tabs.
- Dependencies: Detached signature verification requires byte-exact content.
- Integration role: Canonical signed input for fixtures in this directory.
- Risks: Any whitespace/line-ending rewrite invalidates signatures.
- Study notes: Preserve file bytes exactly in test pipelines.

## `sources/security/gnupg/tests/openpgp/samplemsgs/signedz0-1-key-1.gpg`
- Purpose: Binary signed message likely using `z0` compression setting and one signer.
- Important symbols/configuration: Contains visible literal text and one signature packet.
- Dependencies: Inline signature verification with minimal/no compression path.
- Integration role: Regression for `z0` signed-message handling.
- Risks: Compression-mode assumptions in decode stage.
- Study notes: Useful for verifying literal text extraction fidelity.

## `sources/security/gnupg/tests/openpgp/samplemsgs/signedz0-1-key-2.gpg`
- Purpose: `z0` one-signer variant for second key.
- Important symbols/configuration: Similar structure to previous with different signer packet.
- Dependencies: Same decode/verify path with alternate key.
- Integration role: Ensures `z0` behavior is signer-independent.
- Risks: Key-specific packet parsing bugs.
- Study notes: Pairwise comparison with key-1 variant helps isolate signer issues.

## `sources/security/gnupg/tests/openpgp/samplemsgs/signedz0-2-keys-1.gpg`
- Purpose: `z0` two-signer inline signed binary sample.
- Important symbols/configuration: Two signature packet regions plus literal text quote.
- Dependencies: Multi-signature inline verification under `z0` conditions.
- Integration role: Combined stress of multi-signer + compression-mode edge.
- Risks: Signature association to one-pass packets can break in complex streams.
- Study notes: Strong fixture for regression after parser refactors.

## `sources/security/gnupg/tests/openpgp/samplemsgs/signedz0-2-keys-2.gpg`
- Purpose: Alternate ordering variant of `z0` two-signer inline message.
- Important symbols/configuration: Signature packet order appears swapped vs previous sample.
- Dependencies: Order-agnostic multi-signature verification logic.
- Integration role: Catches brittle assumptions in packet traversal.
- Risks: Verifier may attribute status to wrong signer when order differs.
- Study notes: Verify signer-to-signature mapping, not just “two valid signatures.”

