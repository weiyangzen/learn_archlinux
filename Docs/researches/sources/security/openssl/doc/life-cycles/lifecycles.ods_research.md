# Research: sources/security/openssl/doc/life-cycles/lifecycles.ods

Source group: `group-026982-2c3efe33840b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/doc/life-cycles/Makefile`
- Purpose: Build rendered lifecycle artifacts from `.dot` sources into `.png` (visual) and `.txt` (ASCII) outputs.
- Important symbols/configuration: `GRAPHS` enumerates canonical dot inputs; `all` depends on `png` and `txt`; pattern rules `%.png: %.dot` and `%.txt: %.dot`; `clean` removes generated images/text.
- Dependencies: `dot` from Graphviz, `graph-easy` from Perl `Graph::Easy`.
- Integration role: Tooling bridge between lifecycle source graphs and docs-ready assets used by OpenSSL documentation workflow.
- Risks: `IMAGES` is unused; build assumes local tools are installed; `.txt` output is explicitly not merge-ready and requires manual correction.
- Study notes: The warning echo indicates maintainers treat generated ASCII as draft, so downstream man-page updates should be reviewed line-by-line.

## `sources/security/openssl/doc/life-cycles/README.md`
- Purpose: Explains what this directory is, what is canonical, and how to generate diagram outputs.
- Important symbols/configuration: Declares spreadsheet as canonical lifecycle source; `.dot` files are guidance and intentionally omit edges.
- Dependencies: `graphviz`, `cpanminus`, `Graph::Easy`.
- Integration role: Defines operator expectations for generating assets and points to target docs path `internal/man7/life_cycle-*.pod`.
- Risks: Potential divergence between spreadsheet canonical data and `.dot` guidance files; manual post-edit requirement can introduce inconsistency.
- Study notes: Treat `.dot` renders as documentation aids, not authoritative spec.

## `sources/security/openssl/doc/life-cycles/cipher.dot`
- Purpose: State machine for EVP cipher context lifecycle across generic, encrypt, and decrypt flows.
- Important symbols/configuration: States include `newed`, `initialised/updated/finaled`, decrypt/encrypt-specific states, `freed`; dashed transitions mark optional/reinit/reset paths; special `most` node models reset from multiple states.
- Dependencies: Graphviz DOT syntax; OpenSSL EVP cipher APIs (`EVP_CipherInit/Update/Final`, `EVP_Encrypt*`, `EVP_Decrypt*`, `EVP_CIPHER_CTX_reset/free/get_params`).
- Integration role: Documents legal call sequencing for cipher-context handling and reset/reuse behavior.
- Risks: Includes an alternate commented “single flavour” graph, so readers may confuse simplified and active models; AEAD post-final parameter call is niche and easy to miss.
- Study notes: Compare this graph with actual `EVP_CIPHER_CTX_reset` semantics and AEAD docs to confirm all permitted transitions.

## `sources/security/openssl/doc/life-cycles/digest.dot`
- Purpose: Lifecycle model for message-digest contexts including standard and XOF paths.
- Important symbols/configuration: States `newed`, `initialised`, `updated`, `finaled`, `squeezed`; supports reinit/reset from multiple non-terminal states via dashed edges.
- Dependencies: OpenSSL digest APIs (`EVP_MD_CTX_new/free/reset`, `EVP_DigestInit/Update/Final/FinalXOF/Squeeze`).
- Integration role: Encodes repeatable hashing and XOF squeeze workflows for documentation and reviewer guidance.
- Risks: Mixed flows (`Final`, `FinalXOF`, `Squeeze`) can be misread as interchangeable; transition weights are layout hints, not semantic priority.
- Study notes: Validate whether `updated -> squeezed` without explicit XOF init constraints matches implementation expectations for all providers.

## `sources/security/openssl/doc/life-cycles/kdf.dot`
- Purpose: Minimal lifecycle for KDF context usage.
- Important symbols/configuration: `newed -> deriving`, optional repeated derive loop, dashed reset back to `newed`.
- Dependencies: OpenSSL KDF APIs (`EVP_KDF_CTX_new/derive/reset/free`).
- Integration role: Captures the intentionally simple KDF call model in EVP docs.
- Risks: No explicit parameter-setting nodes shown, so graph can underrepresent real pre-derive setup steps.
- Study notes: Cross-reference with KDF parameter APIs to avoid over-simplifying real integration sequences.

## `sources/security/openssl/doc/life-cycles/lifecycles.ods`
- Purpose: Canonical lifecycle source data (per README), stored as OpenDocument spreadsheet.
- Important symbols/configuration: Binary ZIP-based ODS container with entries like `content.xml`, `styles.xml`, `meta.xml`, `Thumbnails/thumbnail.png`, `META-INF/manifest.xml`.
- Dependencies: LibreOffice/OpenDocument-compatible tooling for editing/viewing.
- Integration role: Source-of-truth backing diagram/document lifecycle definitions.
- Risks: Not human-diff-friendly in raw form; easy for `.dot` or man-page artifacts to drift from canonical spreadsheet.
- Study notes: For serious verification, unpack and inspect `content.xml` or review in spreadsheet UI; do not rely on binary dump text.

## `sources/security/openssl/doc/life-cycles/mac.dot`
- Purpose: State machine for EVP MAC context lifecycle, including XOF-style final path.
- Important symbols/configuration: `newed -> initialised -> updated -> finaled -> freed`; dashed reinit edges from `updated`/`finaled`; commented-out `EVP_MAC_final_XOF` edge notes a known pending behavior.
- Dependencies: OpenSSL MAC APIs (`EVP_MAC_CTX_new/free`, `EVP_MAC_init/update/final/finalXOF`).
- Integration role: Documents reusable MAC context behavior and terminal/finalization expectations.
- Risks: Commented “Once this works” indicates doc/spec mismatch with desired API behavior; naming inconsistency (`finalXOF` vs `final_XOF`) can confuse readers.
- Study notes: Track upstream resolution of the commented edge and align docs once implementation/API naming stabilizes.

## `sources/security/openssl/doc/life-cycles/pkey.dot`
- Purpose: Multi-operation lifecycle map for `EVP_PKEY_CTX` across sign/verify/encrypt/decrypt/derive/KEM/gen flows.
- Important symbols/configuration: `layout=circo`; operation-specific colored states (`digestsign`, `verify`, `verifyrecover`, `encrypt`, `decrypt`, `derive`, `encapsulate`, `decapsulate`, `paramgen`, `keygen`) with self-loops for repeated operations.
- Dependencies: OpenSSL PKEY APIs (`EVP_PKEY_CTX_new`, `*_init`, `EVP_PKEY_sign/verify/...`, `EVP_PKEY_gen`).
- Integration role: High-level operation atlas showing mutually exclusive mode entry from `newed`.
- Risks: No explicit free/reset transitions shown, so lifecycle is incomplete versus other graphs; label `digestsign` paired with `EVP_PKEY_sign_init` may blur distinction from `EVP_DigestSign*` workflows.
- Study notes: Pair with man pages for full resource lifecycle and to separate raw PKEY sign APIs from digest-sign convenience APIs.

## `sources/security/openssl/doc/life-cycles/rand.dot`
- Purpose: Lifecycle for EVP RAND context instantiate/generate/uninstantiate flow.
- Important symbols/configuration: `newed -> instantiated -> uninstantiated -> freed`; self-loop on `generate`; dashed re-instantiate edge from `uninstantiated`.
- Dependencies: OpenSSL RAND APIs (`EVP_RAND_CTX_new/free`, `EVP_RAND_instantiate/generate/uninstantiate`).
- Integration role: Clarifies DRBG-like operational phases and allowed reuse after uninstantiate.
- Risks: Omits error/reseed/failure branches; may under-document operational constraints for entropy/personalization inputs.
- Study notes: Verify against RAND man pages for reseed requirements and provider-specific instantiate parameters.

