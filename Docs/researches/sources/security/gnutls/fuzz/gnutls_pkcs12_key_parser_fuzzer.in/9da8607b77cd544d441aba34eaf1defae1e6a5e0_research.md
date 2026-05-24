# Research: sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/9da8607b77cd544d441aba34eaf1defae1e6a5e0

Source group: `group-026563-4fcbc534aa60`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `7d9cd8fc6759b3a2686adfa4c7070482aa8f605b`
- Purpose: very large PKCS#12 corpus seed stressing deep nested `AuthenticatedSafe`/`SafeContents` parsing.
- Important symbols/config: many PKCS OIDs (`1.2.840.113549.1.7.1`, `1.2.840.113549.1.12.10.1.x`), encrypted bags, bag attributes, long BER/DER lengths.
- Dependencies/integration: consumed by `gnutls_pkcs12_key_parser_fuzzer` via GnuTLS ASN.1 + crypto helpers.
- Risks/study notes: high risk of length/offset, recursion, cleanup-path, and double-free regressions in complex multi-bag parse paths.

### `7e1b19488e7a295915bcdb1a74f38ce4a7fb3d82`
- Purpose: minimal malformed ASN.1/PKCS#12 structure.
- Important symbols/config: tiny sequence with zero/near-zero fields.
- Dependencies/integration: fast-fail parser path coverage.
- Risks/study notes: useful for bounds checks and “empty container” handling.

### `7e719b890375d7f2783df96fed1a0aa56306af36`
- Purpose: full-size encrypted PKCS#12 bundle seed.
- Important symbols/config: multiple encrypted contents + bag attrs (`bundle`/key metadata), PBES/PBKDF parameters.
- Dependencies/integration: exercises normal “valid-ish” decode then deep semantic handling.
- Risks/study notes: baseline for many nearby mutated duplicates.

### `8025fdb70efc2f6d35e373c176dee846efd6be33`
- Purpose: near-duplicate of `7e719...` with byte-level mutations.
- Important symbols/config: same overall PKCS#12 envelope, altered payload bytes.
- Dependencies/integration: differential coverage for same code path with altered internals.
- Risks/study notes: good for catching parser assumptions tied to exact ciphertext/content lengths.

### `80eec58026bb6bb933f23650986533f4f11fefd5`
- Purpose: large `3des-pkcs12-key` seed with long encrypted blob.
- Important symbols/config: explicit friendly name string (`3des-pkcs12-key`), PKCS#12 bag and MAC metadata.
- Dependencies/integration: drives private-key extraction/parsing paths.
- Risks/study notes: relevant for key-bag attribute handling and text decoding edges.

### `817923804279f03fdc5a84a9360c690d16d60ecc`
- Purpose: heavily corrupted variant of `80eec...`.
- Important symbols/config: embedded ASCII fragments, length-field breakage, mixed binary/text contamination.
- Dependencies/integration: error-recovery and cleanup-path exercise.
- Risks/study notes: high value for use-after-free/double-free style regressions after partial parse.

### `831d6b1419e5760fc86bb8bd5ff1c7630bc063c8`
- Purpose: `3des` seed with altered PKCS#12 bag subtype/OID bytes.
- Important symbols/config: same macro-structure, local mutations in bag control fields.
- Dependencies/integration: tests subtype dispatch robustness.
- Risks/study notes: likely to expose wrong-branch decode and invalid-tag recovery bugs.

### `83a45e7d7e0e9c08c2bbb12292224b9ca196d51f`
- Purpose: corrupted `3des` seed variant with header/version mutations.
- Important symbols/config: changed top-level integers and inner identifiers.
- Dependencies/integration: version-gating and parse-state initialization coverage.
- Risks/study notes: useful for “accepted but inconsistent” state bugs.

### `8457bf005502c860027e8bcc2181a96e92bbe74f`
- Purpose: pathological repetition seed with many repeated ASN.1 fragments.
- Important symbols/config: long repeated sequences and near-looping encoded structures.
- Dependencies/integration: stresses iteration loops over bags/contents.
- Risks/study notes: good for timeout, O(n²), and repeated-cleanup hazards.

### `864d2498348e85fc597d604b2dbfd97d64deda8c`
- Purpose: near-duplicate of the `7e719...` family.
- Important symbols/config: same `bundle` attribute layout with minor corruption.
- Dependencies/integration: confirms stability of core parse path under small mutations.
- Risks/study notes: regression guard for parser hardening changes.

### `8a1320975e683bfe2c82ceb4c34a15d95cff03a0`
- Purpose: smaller PKCS#12 using legacy algorithm OIDs (older PBE/hash families).
- Important symbols/config: non-AES identifiers, shorter container chain, explicit key metadata.
- Dependencies/integration: legacy algorithm selection paths.
- Risks/study notes: useful for compatibility code and old-OID handling bugs.

### `8a326ff7e78e01262942fc408ebbb5db8f30ad26`
- Purpose: mutated `3des` corpus input with attribute corruption.
- Important symbols/config: friendlyName/localKeyID text partially damaged.
- Dependencies/integration: bag-attribute parsing and UTF/BMP string handling.
- Risks/study notes: catches unsafe string handling in metadata decode.

### `8c6b029fd04ca67eb56af5ecf0530ed47b772b31`
- Purpose: `bundle` family seed with minor internal flips.
- Important symbols/config: standard PKCS#12 OIDs and long encrypted sections.
- Dependencies/integration: full decode + verify + attribute extraction path.
- Risks/study notes: broad coverage baseline.

### `8caa32479903dcb56c8b80b836f77fb961c02562`
- Purpose: aggressively malformed input with many inserted `0x08`/ASCII markers.
- Important symbols/config: broken lengths, malformed names, injected text (`aes...CBC-params`-like fragment).
- Dependencies/integration: malformed metadata path.
- Risks/study notes: prime candidate for parser confusion and cleanup ordering faults.

### `8e204ce8e0a557e353f3abcec4d16080464a8257`
- Purpose: very large “Test key” family seed (multi-block).
- Important symbols/config: repeated PKCS#7 data envelopes and `Test key` friendly name.
- Dependencies/integration: deep nested parse and key/cert association logic.
- Risks/study notes: one of the most valuable high-complexity crash repro seeds.

### `900859e77c57f14f12fa91f97a2a840a267dccf3`
- Purpose: mutated `8e204...` with localized binary perturbations.
- Important symbols/config: same huge structure; internal field/value corruption.
- Dependencies/integration: same deep paths with different failure points.
- Risks/study notes: good for validating fixes are not overfit to single byte pattern.

### `913cebd5cc134c6401923a79a3237607ebbec3d4`
- Purpose: another `8e204...` derivative.
- Important symbols/config: repeated nested safe-bag blocks and altered internal lengths.
- Dependencies/integration: parser resilience under partial structural validity.
- Risks/study notes: useful for heap-lifetime and rollback logic testing.

### `91c488cb8c5a2b9ab640d1c5ae8a317a08f254ee`
- Purpose: duplicated-content seed with copied mid-block segments.
- Important symbols/config: repeated block bodies inside one envelope.
- Dependencies/integration: repeated object handling and dedup assumptions.
- Risks/study notes: can trigger double-processing or stale-pointer cleanup paths.

### `92664a867e6f13f20c1e27079ec789c95f8f43c0`
- Purpose: `8e204...` lineage with point mutations.
- Important symbols/config: large encrypted contents + standard PKCS OIDs.
- Dependencies/integration: full-stack PKCS#12 parsing.
- Risks/study notes: retains broad coverage with altered edge behavior.

### `937330e53484599642648609d12c4e9626f3c5ea`
- Purpose: same high-complexity family, slightly altered payload.
- Important symbols/config: near-identical envelope and bag ordering.
- Dependencies/integration: exercises same deep code with alternate offsets.
- Risks/study notes: helpful for non-deterministic crash stabilization.

### `945378003889f4e560c5ef42b206b613a2085737`
- Purpose: malformed variant with mixed truncation and altered tag bytes.
- Important symbols/config: header/tag corruption in otherwise familiar structure.
- Dependencies/integration: error path after partial object creation.
- Risks/study notes: good candidate for cleanup-order bugs.

### `94ada37347e7b22563e5a592ba7790e9ed445852`
- Purpose: `bundle` family corruption seed.
- Important symbols/config: many local field mutations while keeping macro-structure.
- Dependencies/integration: semantic validation and fallback decode logic.
- Risks/study notes: probes parser assumptions about consistent subfields.

### `96548d631d4b3c3c02067857fd495d35e10586ec`
- Purpose: near-duplicate fuzz variant of the same family.
- Important symbols/config: stable envelope + mutated internals.
- Dependencies/integration: wide path consistency check.
- Risks/study notes: regression guard for fixes in shared routines.

### `96f8fce2e728af938b1d025d7f4c24c255a11a4e`
- Purpose: tiny malformed seed with intentionally broken OID/tag stream.
- Important symbols/config: short sequences, zeroed blocks, abrupt termination.
- Dependencies/integration: front-end ASN.1 decoder boundary behavior.
- Risks/study notes: important for rejecting invalid inputs without overread.

### `9835fb8b46b04d3b232104edb4107d18ba3e5626`
- Purpose: large `Test key` family member.
- Important symbols/config: repeated nested PKCS#7 + bag attributes.
- Dependencies/integration: deep parse and attribute extraction.
- Risks/study notes: core complex-corpus representative.

### `98b69fc1be8e74ecf6008238327ee7ec22d1607b`
- Purpose: compact malformed seed with sentinel-like zeros and counters.
- Important symbols/config: inconsistent lengths/integers, partial headers.
- Dependencies/integration: quick malformed-object handling.
- Risks/study notes: useful for integer/length validation checks.

### `99f118c534b8d4aac5629d32d507ce42c7e2bb32`
- Purpose: `bundle` family variant with normal outer layout.
- Important symbols/config: encrypted sections, bag attrs, minor byte flips.
- Dependencies/integration: full parse path stability.
- Risks/study notes: validates robustness after cryptographic parameter parsing.

### `9ae154bd4512de654b3daf9d04cf687e10db89ce`
- Purpose: medium-large seed with explicit CRL/bundle naming path.
- Important symbols/config: includes `bundle-crl`-style attribute and complex multi-section structure.
- Dependencies/integration: certificate/CRL related subpaths in simple parse.
- Risks/study notes: relevant to historical `gnutls_pkcs12_simple_parse` cleanup bugs.

### `9aecc8f69dadffe4e8ac07adadf8ef1161e7e82e`
- Purpose: `Test key` family mutation.
- Important symbols/config: huge nested blocks with a few altered crypt parameters.
- Dependencies/integration: key extraction + metadata decode.
- Risks/study notes: checks fix robustness across close siblings.

### `9d647850ccccf6bd5a19aee8c5d54857d68b4392`
- Purpose: `3des-pkcs12-key` family with slight OID corruption (`*(H`-like).
- Important symbols/config: mostly intact structure, selectively invalid identifiers.
- Dependencies/integration: OID dispatch and algorithm fallback paths.
- Risks/study notes: catches “unknown OID but continue” inconsistencies.

### `9da8607b77cd544d441aba34eaf1defae1e6a5e0`
- Purpose: `bundle` family, near baseline with small binary edits.
- Important symbols/config: preserved bag order and attributes.
- Dependencies/integration: typical deep parse.
- Risks/study notes: helpful for diffing crash offsets across siblings.

### `9e55dca776eec915b7bd7bd2548247609c17da8c`
- Purpose: `3des` family mutation with version/field perturbation.
- Important symbols/config: altered scalar fields but unchanged overall tree.
- Dependencies/integration: object init + parameter interpretation paths.
- Risks/study notes: good for validation of strict field constraints.

### `a03a684015985409a37c9c1c514581bc94f987c0`
- Purpose: `bundle` family seed; close to many previous large entries.
- Important symbols/config: normal PKCS#12 envelope, minor field corruption.
- Dependencies/integration: broad parser path.
- Risks/study notes: redundancy improves fuzz stability and repro reliability.

### `a053ea131743114e0637cf09f2da2153d33eda6d`
- Purpose: large `Test key` sibling.
- Important symbols/config: repeated safeContents layers; long encrypted payloads.
- Dependencies/integration: deep recursion and cleanup.
- Risks/study notes: exercises memory pressure and long unwind paths.

### `a11d94062e3a9393a735cbf3589a17516072c358`
- Purpose: another `Test key` lineage mutation.
- Important symbols/config: same high-depth structure with small byte diffs.
- Dependencies/integration: equivalent code path, alternate failure locations.
- Risks/study notes: strengthens regression set for complex parser fixes.

### `a1553ac4b842122d8cb765064dce0834f56bd681`
- Purpose: highly repetitive fragment seed (loop-like repeated ASN.1 chunks).
- Important symbols/config: repeated short substructures and inconsistent length fields.
- Dependencies/integration: iteration/advance logic stress.
- Risks/study notes: targets infinite-loop and pointer-advance bugs.

### `a1f497a68c5d34b1f58f86cbd18971f17e0afb96`
- Purpose: large `bundle-crl` style seed.
- Important symbols/config: CRL-related attribute naming and multi-layer content.
- Dependencies/integration: PKCS#12 simple parse paths that touch cert/CRL containers.
- Risks/study notes: relevant for cleanup correctness when some subobjects fail init.

### `a2c2e3ea798120d3b3c413ac20a4be214ba0052d`
- Purpose: structurally similar to `3des` family but with embedded numeric/text corruption.
- Important symbols/config: injected dotted-number strings and malformed field bytes.
- Dependencies/integration: parser tolerance to mixed binary/text data.
- Risks/study notes: good for state-machine desync checks.

### `a56a3a618a6504f2669969a1716486f5f1e3c16d`
- Purpose: `bundle-crl` large seed variant.
- Important symbols/config: long encrypted payload + CRL/bag metadata.
- Dependencies/integration: cert/key/CRL bundle parsing path.
- Risks/study notes: regression coverage for historical simple-parse vulnerabilities.

### `a8aae3d777beab137ab6b48fb5c7140dca34fe43`
- Purpose: smaller legacy-algorithm PKCS#12 sample.
- Important symbols/config: old OIDs and short key metadata (`Key` friendlyName).
- Dependencies/integration: legacy PBE/hash decode routes.
- Risks/study notes: catches old-format handling regressions.

### `aab2c028ad116e436d74656fbe31704e142d3b09`
- Purpose: AES-oriented key bag seed (`aes-key` naming visible).
- Important symbols/config: AES-related algorithm identifiers, large encrypted key material.
- Dependencies/integration: AES PBE parameter parsing + attribute decode.
- Risks/study notes: ensures modern algorithm paths are fuzz-covered.

### `ad2b8ee76439e0de70772c8e52b5fbfb29070825`
- Purpose: `bundle` family mutation.
- Important symbols/config: stable outer structure, altered internals.
- Dependencies/integration: core parse and error handling.
- Risks/study notes: useful sibling for crash triage minimization.

### `adfd42d5e068f43dd3939c1808cbdbe8a9572757`
- Purpose: near-duplicate malformed variant of same family.
- Important symbols/config: small tag/value changes in deep blocks.
- Dependencies/integration: same logic, different corruption points.
- Risks/study notes: verifies robust fix generalization.

### `ae4121fa77516b0ce34db60f34aae6df95c78303`
- Purpose: very short malformed ASN.1 with bogus containers.
- Important symbols/config: truncated headers and null-heavy tail.
- Dependencies/integration: immediate reject path.
- Risks/study notes: important for safe short-input handling.

### `b52a6b44525e7c8eade435880cd78038e0ad1762`
- Purpose: `3des` family with modified subtype/iteration bytes.
- Important symbols/config: mostly valid envelope with altered control fields.
- Dependencies/integration: branch coverage in subtype handling.
- Risks/study notes: catches weak validation of subtype integer values.

### `b583101030e5cb44dea978a89026fdbf868ef64e`
- Purpose: another `3des-key` corpus seed with heavy payload entropy.
- Important symbols/config: long encrypted key blob + friendlyName.
- Dependencies/integration: private-key bag decode.
- Risks/study notes: good for memory-lifetime edge cases in key import path.

### `bc3dbb118bd07f3f595c37d17740a832815e34e9`
- Purpose: repetitive malformed seed (same family as `a1553...`).
- Important symbols/config: repeated short fragments and inconsistent counters.
- Dependencies/integration: loop/advance hardening.
- Risks/study notes: helps detect parser stuck/slow behavior.

### `bcbe2ddf47bf2b0a75285f9e69ecc8c2c0a69877`
- Purpose: `bundle` family sibling with minor corruption.
- Important symbols/config: standard long structure with local value changes.
- Dependencies/integration: end-to-end parse path.
- Risks/study notes: broad regression representative.

### `bf76cb8c8d4487c601f1021fce4c50aea9bf8e8d`
- Purpose: `3des` family mutation with invalid integer/version at inner level.
- Important symbols/config: changed small scalar fields and preserved bulk payload.
- Dependencies/integration: semantic checks after ASN.1 success.
- Risks/study notes: useful for logical-consistency checks.

### `c07a72355575a8432e942946e493ed67f8aa14e4`
- Purpose: very large `Test key` family sample.
- Important symbols/config: deep nested `PKCS#7 data` envelopes + key attributes.
- Dependencies/integration: maximal-depth parser and cleanup.
- Risks/study notes: key seed for high-complexity fuzz coverage.

### `c0e7f2f2802a0e37ff770e0e65c1ac5bed7fda76`
- Purpose: `bundle-crl`/large CRL-bearing family sibling.
- Important symbols/config: long cert/CRL-related content path indicators.
- Dependencies/integration: simple-parse branch touching CRL object lifecycle.
- Risks/study notes: targets resource ownership and deinit ordering.

### `c1accaaf5bb212cdeb33497ecdec2d4d3eaf2456`
- Purpose: heavily malformed, duplicated, and symbol-injected variant.
- Important symbols/config: many repeated `0x08` bytes, textual insertions, broken names.
- Dependencies/integration: malformed-attribute and parser-recovery paths.
- Risks/study notes: high-value for robustness against hostile mixed-content inputs.

### `c43018f968202630e03560b9a0d513affff12e18`
- Purpose: `bundle` family mutation with sparse header edits.
- Important symbols/config: mostly preserved container hierarchy.
- Dependencies/integration: standard parse with altered early fields.
- Risks/study notes: validates top-level header sanity checks.

### `c8c55dba44a9247af5cf3dd2d025c82ab07fe511`
- Purpose: large `Test key` sibling.
- Important symbols/config: same multi-block PKCS#12 structure, slight internal flips.
- Dependencies/integration: deep parsing and key metadata extraction.
- Risks/study notes: good for crash-repro stability across near-duplicates.

### `c8c80314d263d7b69e37c460b838ee39ff2434e5`
- Purpose: `bundle` family entry with subtle top-level changes.
- Important symbols/config: altered large-sequence lengths/tags with familiar body.
- Dependencies/integration: length reconciliation and subtree allocation paths.
- Risks/study notes: can trigger off-by-one/size-check defects.

### `c9b426e10cf27cdd6c346187483265a3f8b2e3cb`
- Purpose: `bundle-crl` large family sample.
- Important symbols/config: CRL-related naming + large encrypted data.
- Dependencies/integration: cert/key/CRL bundle parsing.
- Risks/study notes: useful for testing mixed object ownership cleanup.

### `ca4dca4a6e88fccd54cac533e720d816ceef1b27`
- Purpose: `Test key` family mutation.
- Important symbols/config: mostly identical deep structure, small value deviations.
- Dependencies/integration: full-stack parse.
- Risks/study notes: differential seed for pinpointing brittle assumptions.

### `ca79b55453c1ef8617ea5a6d82150c18ef703cf5`
- Purpose: `3des-key` variant with corruption around repeated payload and counters.
- Important symbols/config: repeated encrypted material, partial numeric anomalies.
- Dependencies/integration: key-bag parse and attribute decode.
- Risks/study notes: stresses parser state recovery after partial successes.

### `cb15cca33b84c72b53be5bc86714e62e2527246d`
- Purpose: malformed `3des` seed with nonstandard scalar values.
- Important symbols/config: preserved envelope, mutated small fields.
- Dependencies/integration: semantic validation branches.
- Risks/study notes: catches weak acceptance of invalid control values.

### `cbdcad75447b0c7c31dbf2e81017fd1d134eb784`
- Purpose: `3des` family variant with isolated block corruption.
- Important symbols/config: deep payload entropy retained, local tag/value edits.
- Dependencies/integration: decode + unwind path coverage.
- Risks/study notes: useful for ensuring no stale state leaks between bag parses.

### `cd3395f9549fff69dc682a5ba0541a9b5e4d24d0`
- Purpose: duplicated-chunk malformed seed.
- Important symbols/config: repeated full PKCS#12 subtrees and broken boundary fields.
- Dependencies/integration: parser restart/continuation behavior.
- Risks/study notes: targets re-entrant cleanup and duplicate object handling.

### `cd74a3e40e973e2f1a214fba2f0959f46d06478c`
- Purpose: short malformed seed with malformed “S”/string-like bytes in headers.
- Important symbols/config: truncated structure and null-heavy tail.
- Dependencies/integration: immediate parse reject path.
- Risks/study notes: useful for hardening minimal-input checks.

### `cda2b48fd547f6f6883771322deb700e6e56f923`
- Purpose: mixed corruption seed with duplicated subsections and textual/dotted-number injections.
- Important symbols/config: malformed tags, duplicated body, attribute text damage.
- Dependencies/integration: resilience of parser state machine.
- Risks/study notes: high probability of uncovering desync and length confusion bugs.

### `cdd45d5d6d985f47271f2781dc1ba555afeb084c`
- Purpose: `bundle` family member with multiple local perturbations.
- Important symbols/config: intact high-level structure; altered crypt/text internals.
- Dependencies/integration: common parse path.
- Risks/study notes: broad regression seed.

### `d197590f6766dad9fae050ddfc22c7448901bf6a`
- Purpose: `Test key` large-family variant.
- Important symbols/config: deep nested safeContents and long encrypted segments.
- Dependencies/integration: high-complexity parse and cleanup.
- Risks/study notes: valuable for long-path memory safety checks.

### `d1bfa05b3c459723638f8c447a5b75ce871bb279`
- Purpose: heavily malformed repetition/duplication seed.
- Important symbols/config: duplicated big blocks, broken zero fields, mixed truncation.
- Dependencies/integration: abnormal control-flow and bailout paths.
- Risks/study notes: targets parser robustness under severe structure corruption.

### `d2cc89c17b2c0c0cec4c20d05fbb05766a36b431`
- Purpose: malformed `3des` family with many inserted markers.
- Important symbols/config: repetitive `0x08` patterns, malformed names/lengths.
- Dependencies/integration: malformed metadata handling.
- Risks/study notes: catches unsafe assumptions in string/length parsing.

### `d49d5587d5a1c047833cf3f7aa7329d902ff5488`
- Purpose: `bundle-crl` large seed variant.
- Important symbols/config: long multi-object structure with CRL hinting.
- Dependencies/integration: cert+CRL parse branches.
- Risks/study notes: good for cleanup/lifetime issues when CRL parsing partly succeeds.

### `d74951b9eb987e68dffe78abba3b73a3c4886b16`
- Purpose: duplicated-half malformed seed (content copied twice).
- Important symbols/config: repeated mid/late blocks and altered small flags.
- Dependencies/integration: repeated object traversal paths.
- Risks/study notes: useful against double-processing and deinit duplication bugs.

### `d7bad9de01bf98a97dbaf6db7bf986bac01a8e14`
- Purpose: tiny malformed header seed.
- Important symbols/config: compact ASN.1 with invalid/empty internals.
- Dependencies/integration: shortest-path reject handling.
- Risks/study notes: confirms no out-of-bounds on very short inputs.

### `d91ce66cfe62f0ed73424b9b89e90280f35b138a`
- Purpose: ultra-short truncated ASN.1 fragment.
- Important symbols/config: incomplete sequence+tag only.
- Dependencies/integration: lexer/front parser boundary checks.
- Risks/study notes: must fail safely before any allocation-heavy path.

### `dacfdc1118b6ed2aab068b97c7d22c3fd6f8bf61`
- Purpose: malformed `3des` family with text/noise insertion and partial duplication.
- Important symbols/config: invalid counters, injected ASCII, broken attribute blocks.
- Dependencies/integration: malformed parse recovery.
- Risks/study notes: good for robustness and deterministic error-path cleanup.

### `dad0f45080b9f3d56a06d9f8d633dc5e52d3bdc8`
- Purpose: `bundle` family with corruption in mid-structure and payload.
- Important symbols/config: mostly intact tree; selectively altered values.
- Dependencies/integration: standard deep parse.
- Risks/study notes: differential mutation for regression checks.

### `db55c028bfbe2ebb6f286e04bde0898caee57e8a`
- Purpose: `bundle` family near-duplicate.
- Important symbols/config: same long chain with minor field shifts.
- Dependencies/integration: same code path, altered memory layout behavior.
- Risks/study notes: useful to validate parser invariants are not content-specific.

### `dd075f5684abace3c5bdc697a11f9d0075a1f578`
- Purpose: large `Test key` family mutation.
- Important symbols/config: deep nested content with a few altered bytes and lengths.
- Dependencies/integration: maximal parser depth.
- Risks/study notes: likely to expose subtle offset/cleanup corner cases.

### `dfba70371d744c1cd13811bae59d09fd6ae8585a`
- Purpose: `Test key` family with many preserved blocks and focused mutations.
- Important symbols/config: standard PKCS#12 OIDs and repeated bag structures.
- Dependencies/integration: core parse + attribute decode.
- Risks/study notes: critical for fix generalization across near-identical large seeds.

### `e3d694818c0594286d1ffa362523c525742bfa34`
- Purpose: `3des` family with duplicated major subtree and broken boundaries.
- Important symbols/config: repeated complete sections, altered transition points.
- Dependencies/integration: parser restart/resync behavior.
- Risks/study notes: good for finding accidental re-entry and stale object reuse.

### `e63e931f436bfa4d324fa799fce9dbe857903cdf`
- Purpose: similar to `e3d694...` with duplication and corruption.
- Important symbols/config: repeated body plus malformed bridge fields.
- Dependencies/integration: deep malformed error handling.
- Risks/study notes: stresses unwind correctness in repeated subtree failures.

### `eb2d340e401619746677c50fb9d6624383e080fa`
- Purpose: minimal malformed seed (`0/0`-style repeated null bytes).
- Important symbols/config: short sequence with repetitive zeroed fields.
- Dependencies/integration: parser precondition checks.
- Risks/study notes: ensures safe handling of “empty but structured” blobs.

### `ed1a2da5ccdbcd7fb1ab363817085481596e663f`
- Purpose: mixed-duplication corrupted seed in `3des` family.
- Important symbols/config: copied subtree fragments plus numeric string injections.
- Dependencies/integration: malformed structural traversal.
- Risks/study notes: useful for guarding against parser state desynchronization.

### `ee404dc1ff8cad2e323c71a625ac112898076c53`
- Purpose: tiny malformed seed with invalid literal text payload (`k...`).
- Important symbols/config: broken OID chain and non-binary filler.
- Dependencies/integration: immediate decode failure path.
- Risks/study notes: good for strict tag/OID validation.

### `efd3e3e9e571bca09c70c4d24d647cabec4fa6a8`
- Purpose: `bundle` family mutation with mostly valid skeleton.
- Important symbols/config: long encrypted sections, minor local corruption.
- Dependencies/integration: standard parse path.
- Risks/study notes: broad regression coverage.

### `f00922d25ce025185749de0366354054fbe046b6`
- Purpose: malformed `3des` variant with control-field anomalies.
- Important symbols/config: altered outer integer/tag and inner metadata.
- Dependencies/integration: parser semantic checks post ASN.1 decode.
- Risks/study notes: catches lax validation of top-level control values.

### `f1ca63293a5070f025f9dcab2a7ede7ce40f33e1`
- Purpose: large `Test key` family input.
- Important symbols/config: very deep nested safe contents and repeated encrypted sections.
- Dependencies/integration: heavy end-to-end path through PKCS#12 parser.
- Risks/study notes: one of the anchor seeds for high-complexity fuzzing.

### `f289d5348c2ca8fa11fab310dfa0749d81f23539`
- Purpose: malformed `3des` family with heavy marker insertion and corruption.
- Important symbols/config: repeated `0x08` patterns and damaged attribute strings.
- Dependencies/integration: malformed-attribute and cleanup routines.
- Risks/study notes: strong candidate for memory-safety regressions in error paths.

### `f7c7ddc436e3a97bcef57fcb7ae0f2d4702dc7a2`
- Purpose: `bundle-crl` large-family sibling.
- Important symbols/config: long encrypted payloads + CRL-oriented naming sections.
- Dependencies/integration: cert/key/CRL parse combinations.
- Risks/study notes: valuable for lifecycle/ownership bugs in mixed object handling.

---

Source context used for integration/risk framing:
- https://osv.dev/vulnerability/OSV-2018-122
- https://www.gnutls.org/manual/html_node/PKCS-12-API.html

