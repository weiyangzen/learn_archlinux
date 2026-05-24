# Research: sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/1fccacb7687c44b5a2a8436fea367e7d778926ff

Source group: `group-026562-a0495ce9b168`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/0069b6594ce245dbaf056b5c4bea173506f2467e`
- Purpose: large malformed PKCS#12/DER seed with long encrypted-bag-like body and heavy attribute corruption.
- Symbols/config: PKCS#12 OIDs are present but mutated; includes many `0x08` runs and a broken `*-CBC-params`-style string.
- Dependencies/integration/risks/study: exercises ASN.1 length parsing, bag extraction, key/attribute decoding in `gnutls_pkcs12_*`; high risk for bounds/length bugs and slow-path parser behavior.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/0100a49f58035dec9a5d6b3a57ff70555c62a946`
- Purpose: minimal/truncated PKCS#12-like structure.
- Symbols/config: shallow nested SEQUENCEs with mostly zero payload.
- Dependencies/integration/risks/study: targets early parser state transitions and empty-content handling; useful for null/short-read guards.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/01267c36b07108a375136abeef5937c8eb05b9af`
- Purpose: tiny malformed seed similar to prior minimal case, but with extra inner OIDs/strings.
- Symbols/config: repeated short ASN.1 objects and `S`-like BMP fragments.
- Dependencies/integration/risks/study: probes bag attribute parsing and tiny-length edge handling.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/04883d606887ca28227c0bb2e461d5dcd0fdff6d`
- Purpose: high-entropy large seed derived from a realistic PKCS#12 sample.
- Symbols/config: multiple safeContents-like layers; readable fragments (e.g., friendly-name-like text) plus heavy binary mutation.
- Dependencies/integration/risks/study: stresses deep nesting, decrypt-path plumbing, and long-loop parsing; high value for state-machine desync bugs.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/0506408f2301d6096167c79dee376c12ae3159a2`
- Purpose: extremely large multi-block PKCS#12 corpus entry.
- Symbols/config: repeated `contentInfo`-style sections, encrypted bag bodies, and visible names like `Test key`/`bundle-crl`.
- Dependencies/integration/risks/study: exercises end-to-end import + bag traversal + attribute extraction; risk surface includes OOM/timeouts, integer overflow, and deep recursion.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/065f5c4bbeee417dbfc86f6901c2e2d8d5c22fb2`
- Purpose: compact malformed seed.
- Symbols/config: damaged OID bytes and sparse zero-padded children.
- Dependencies/integration/risks/study: good for malformed tag/OID rejection paths and graceful failure checks.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/083f28db1f86aca12db00b68da89819f7efb0b47`
- Purpose: ultra-short ASN.1 fragment.
- Symbols/config: broken length/tag sequence with almost no payload.
- Dependencies/integration/risks/study: validates earliest parser guardrails and short-buffer exits.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/0b41786ebd93eb912ebff1da77ce7b790e110a48`
- Purpose: near-duplicate of the very large multi-block family.
- Symbols/config: same layered PKCS#12 layout with minor byte-level mutations.
- Dependencies/integration/risks/study: broad coverage retention while perturbing branch decisions in deep decode/decrypt paths.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/0bf322771d0e1b7598ae6aa144cd82bd2c7182fd`
- Purpose: malformed but structured PKCS#12-like sample with notable header/OID corruption.
- Symbols/config: includes readable `des-k...` attribute text and duplicated/garbled subtrees.
- Dependencies/integration/risks/study: valuable for bag-attribute parser robustness and mixed-validity subtree handling.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/1095f275b170caf6265411768056d60d0b642189`
- Purpose: large realistic seed variant from the main PKCS#12 corpus family.
- Symbols/config: nested safe contents + encrypted data; tail contains broken friendly-name/BMP strings.
- Dependencies/integration/risks/study: stresses full parse pipeline and metadata extraction; mutation focus appears on late-stage attributes.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/10f5f0caca8def469ac51c90edf15d9fd4ed4b05`
- Purpose: very large encrypted-bag-heavy seed.
- Symbols/config: multiple long encrypted sections and friendly-name-like labels (`budlne`-style corruption visible).
- Dependencies/integration/risks/study: strong coverage for decryption envelope parsing, length arithmetic, and repeated bag iteration.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/13adc681003d741371a986e23cbbcfec636c0bd6`
- Purpose: large, layered PKCS#12 variant with broad mutation spread.
- Symbols/config: includes additional cert/CRL-like material and `bundle-crl` label.
- Dependencies/integration/risks/study: integration seed for paths beyond single key bag (extra cert/CRL handling); risk in ownership/lifetime across arrays.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/14067d44ba12fb75c2dd2bade685695b2f956bbc`
- Purpose: near-duplicate large stress seed (same family as `050640...`/`0b417...`).
- Symbols/config: repeated encrypted content blocks with small mutations.
- Dependencies/integration/risks/study: mutation-driven branch churn in deep parser states; useful for differential crash reproduction.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/14cf1ed53465476fb77756269da29459450212a6`
- Purpose: mid/large malformed PKCS#12 sample.
- Symbols/config: multiple duplicated bag-like segments and `des-key`-style text.
- Dependencies/integration/risks/study: targets repeated-subtree handling and consistency checks across duplicated content.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/17282341dc8a9fec12bf0f6303cd8de352d08015`
- Purpose: amplified variant of previous family with explicit chunk duplication.
- Symbols/config: same structure appears repeated in the middle of the file.
- Dependencies/integration/risks/study: tests idempotency/loop termination when logically identical bags recur.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/18fcd28358c102a389ae6ec4cec8a3d69ef21158`
- Purpose: large mutated seed close to `0069...`.
- Symbols/config: heavily broken OIDs and parameter attributes; long `0x08` padding areas.
- Dependencies/integration/risks/study: good for parser resilience against plausible-but-wrong ASN.1 shape.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/1b7aa3df2ff93a851c77d0585bef787eadbfafd1`
- Purpose: structured, readable PKCS#12 sample using GOST-era cert material.
- Symbols/config: visible RU issuer/subject text and GOST OIDs; includes cert chain-like data.
- Dependencies/integration/risks/study: important non-RSA algorithm coverage; integration role is algorithm-diversity seed.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/1f2bd141b102ab7dc90e3e69e861cf6662840b98`
- Purpose: very large mutated seed from `10f5...` family.
- Symbols/config: long encrypted payloads plus corrupted bundle/friendly-name fields.
- Dependencies/integration/risks/study: exercises same deep loops with different offsets, helping find fragile pointer/length assumptions.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/1fccacb7687c44b5a2a8436fea367e7d778926ff`
- Purpose: tiny malformed corpus entry.
- Symbols/config: short nested objects with repeated `S` fragments and trailing zeros.
- Dependencies/integration/risks/study: focuses on short object count loops and empty bag element handling.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/217acc299298ca90b606abb637ad8748f5f22c97`
- Purpose: large deep seed, near-duplicate of `1f2bd...`.
- Symbols/config: repeated encrypted sections and recognizable PKCS#12 envelope tags.
- Dependencies/integration/risks/study: broad integration coverage for parser + bag decrypt + attribute decode, with mutation at inner blocks.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/217e296f45ada85e7e5e4e53a95d2bddd7bbcae2`
- Purpose: large seed family aligned with `13adc...`.
- Symbols/config: multi-content PKCS#12 objects including `bundle-crl`-like tail metadata.
- Dependencies/integration/risks/study: useful for multi-output parse paths (key, chain, extra certs, CRL).

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/2418c0ac4315308758e08758a22ba7f099bcd8f3`
- Purpose: concatenated/duplicated PKCS#12-like payload.
- Symbols/config: clear repeat of the same major structure inside one file.
- Dependencies/integration/risks/study: stresses parser recovery and continued scanning after one object boundary.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/24930c834798213e5e62e26b258a7e7964df87a3`
- Purpose: heavily mutated duplicate-style seed.
- Symbols/config: bitflips, text insertions, and OID corruption over a large base object.
- Dependencies/integration/risks/study: aimed at brittle branches in attribute and algorithm dispatch code.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/24e3cb41e5907080cdc8a26dcf6a2139ce2cd8e8`
- Purpose: near-duplicate large seed (`217acc...` lineage).
- Symbols/config: same envelope with small local mutations.
- Dependencies/integration/risks/study: keeps depth coverage while varying branch timing/offsets.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/275a737164982dc5401bec3133b4c66ac54b0962`
- Purpose: near-duplicate of `217e...`/`13adc...` multi-content family.
- Symbols/config: big nested blocks with similar tail labels.
- Dependencies/integration/risks/study: good for verifying parser determinism under tiny wire changes.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/27da2cbd391b523bcd8fdf2a73699eb17c626d40`
- Purpose: mutated variant of `275a...`.
- Symbols/config: likely algorithm-OID edits in encrypted bag descriptors.
- Dependencies/integration/risks/study: probes unsupported/invalid algorithm fallback logic.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/29f1bcaa8dde9c38aac193db8ce277a36f46565d`
- Purpose: very large corpus seed in the multi-block family.
- Symbols/config: repeated contentInfo/bag structures and long encrypted segments.
- Dependencies/integration/risks/study: high-impact for memory management, iteration bounds, and timeout resistance.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/2a97d339b283f490f61f81f00f6c98e2a2f9c8b7`
- Purpose: near-duplicate of `29f1...`.
- Symbols/config: same structural spine with minor mutated bytes.
- Dependencies/integration/risks/study: mutation adds branch diversity without losing deep coverage.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/2ad1a64e370f180ac6320a90ed1f228fbfde99a4`
- Purpose: another `29f1...` lineage variant.
- Symbols/config: minimal internal differences; full large envelope retained.
- Dependencies/integration/risks/study: useful for reproducing non-deterministic parser failures across close inputs.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/2af8ea4fc8fe1dec95d781e04c4dd00c0d7b1aad`
- Purpose: large seed variant in `217acc...` lineage.
- Symbols/config: deep nested encrypted-bag structure preserved, with selective corruption.
- Dependencies/integration/risks/study: targets length/accounting issues in inner encrypted payload handlers.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/2c550319bbef6c2c703045ce0be2e9c7a405baf9`
- Purpose: short/noisy malformed ASN.1 entry.
- Symbols/config: invalid lengths, zeros, and mixed fragments.
- Dependencies/integration/risks/study: emphasizes hard-fail behavior and parser reset after malformed headers.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/2cde2362517d27cdc257db83322cf1765d1f06d8`
- Purpose: `217acc...`-family large mutation.
- Symbols/config: same major structure with altered mid-body bytes.
- Dependencies/integration/risks/study: branch-perturbation seed for deep parser states.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/2e825aeb23ee50ca14fa64bd8802b16af1f8cebc`
- Purpose: tiny truncated seed.
- Symbols/config: incomplete top-level sequence and near-empty children.
- Dependencies/integration/risks/study: validates EOF/short-input defensive paths.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/313db32d5ad7cc2080777b66a9008dcbbd36cf44`
- Purpose: large variant in `29f1...` family.
- Symbols/config: mostly identical envelope with isolated algorithm/tag mutation.
- Dependencies/integration/risks/study: useful for mutation-guided exploration of rarely hit error branches.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/319e3aa5a5c0765bc33c9b8fb3056c62a3d73982`
- Purpose: large `217acc...` lineage variant.
- Symbols/config: same deep content layout; altered offsets around inner blob.
- Dependencies/integration/risks/study: keeps decryption/container code hot while changing parser control flow.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/31e37eccde137cf2b8e02c9d665419fb86aebb44`
- Purpose: tiny malformed sample with repetitive zero fields.
- Symbols/config: simple object skeleton, no meaningful payload.
- Dependencies/integration/risks/study: supports quick rejection path testing and corpus minimization baseline.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/33c08b336e81945310271a7e35a876978bf8db6c`
- Purpose: tiny malformed with slightly richer inner tag mix than `31e...`.
- Symbols/config: short OID/tag fragments and zero tail.
- Dependencies/integration/risks/study: targets parser logic around optional/unknown fields in minimal objects.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/369ba35edf050d92fa31572bb3e98651112ea67e`
- Purpose: medium-sized, relatively coherent PKCS#12 sample.
- Symbols/config: visible friendly name `Ed448 key and cert`; clearer attribute and MAC-like blocks.
- Dependencies/integration/risks/study: provides algorithm/curve diversity (non-RSA), important for valid-ish path coverage plus mutation follow-ups.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/37e75f673bcc1937303467063bf499482345311a`
- Purpose: tiny malformed seed, close to `065f...`.
- Symbols/config: minimal nested sequence and zero-heavy body.
- Dependencies/integration/risks/study: focuses on corrupted OID decode and early-exit correctness.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/386cd1db2f66e65b7e82a7312eaf249dae62e24e`
- Purpose: large AES-key themed seed.
- Symbols/config: includes readable `aes-key` name; long encrypted segments and PBES2/PBKDF-like structures.
- Dependencies/integration/risks/study: targets algorithm-specific parameter parsing and large ciphertext processing.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/3a4d5020fb9ceb6849bd4b67d2cf8e7bebae5373`
- Purpose: large `29f1...` family mutation with inserted null/length anomalies.
- Symbols/config: same deep envelope; occasional abrupt zero islands.
- Dependencies/integration/risks/study: exercises resilience to mid-structure truncation-like corruption.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/3b0d5cfb93eb989d9e68122ff289c1fe28cb2aac`
- Purpose: large `217acc...` lineage mutation.
- Symbols/config: deep repeated encrypted blocks and bundle label traces.
- Dependencies/integration/risks/study: broad parser coverage with slight timing/layout perturbations.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/3f6684a72bcd2cd85f459e8befbca31178c00f51`
- Purpose: large `29f1...`-style variant with top-level field mutation.
- Symbols/config: early OID/tag differs (`...1.5.3...`-style shift visible), rest mostly preserved.
- Dependencies/integration/risks/study: useful for dispatch-table and algorithm-ID fallback checks.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/4108d51e95f64886cd10c6f6d99c65139fb5a2f1`
- Purpose: partially truncated/garbled large seed.
- Symbols/config: starts valid then abruptly jumps into repeated fragment blocks.
- Dependencies/integration/risks/study: strong for state cleanup correctness after partial parse and re-entry into random bytes.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/425d19087204fe8594491f4d0b4d66833a78d207`
- Purpose: large `1095...` lineage mutation.
- Symbols/config: same multi-layer encrypted content and tail name attributes, with byte-level edits.
- Dependencies/integration/risks/study: probes attribute decoder robustness and string handling with damaged UTF/BMP data.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/4294b5fb7cad787478d427f5aa365ba9cd5fe24e`
- Purpose: large `13adc...`-style variant.
- Symbols/config: one major contentInfo tag/length appears corrupted near start; rest mirrors base family.
- Dependencies/integration/risks/study: targets container-layer validation before deep bag parsing.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/42b9ea0c0638639fb74a2bc1f2adb1c891b6cc90`
- Purpose: `0069...` family large malformed seed.
- Symbols/config: many `0x08` runs and noisy param strings; mixed valid/invalid OIDs.
- Dependencies/integration/risks/study: good at stressing parser branches that assume coherent parameter ASN.1.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/4617df37364c5ebbe34294f17c3f3eb138331717`
- Purpose: `217e...` lineage large mutation.
- Symbols/config: mostly same structure with some zeroed/overwritten inner region.
- Dependencies/integration/risks/study: checks ownership/lifetime and continuation logic after malformed sub-objects.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/4626d97c14fe3b63fbdd6532ac56038fe2d825d2`
- Purpose: `1095...` lineage large mutation.
- Symbols/config: PFX version/envelope bytes altered; deep payload remains.
- Dependencies/integration/risks/study: validates top-level version handling without losing downstream coverage.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/46a049830924cdd1fec8ef9d29897178905a91e5`
- Purpose: very large `29f1...` family variant.
- Symbols/config: full multi-block corpus object with subtle inner edits.
- Dependencies/integration/risks/study: keeps hot paths for bag iteration/decryption while shifting crash offsets.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/46d03dbb2b8982c3bbf928ca0a62cc6f59fe5268`
- Purpose: large `1095...` family mutation.
- Symbols/config: tail friendly-name encoding is visibly damaged (`pkcs12-key` style text with corruption).
- Dependencies/integration/risks/study: targets attribute string decoding and end-of-structure bounds.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/4789e1439fe4dbb651dd17d538e140325a1b9603`
- Purpose: large `1095...` variant with inserted control-byte corruption.
- Symbols/config: same structure; one mid-body string/field shows null insertion.
- Dependencies/integration/risks/study: checks robustness against embedded NUL in name/attribute blobs.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/4d77fe2e5139f7cde9e4ade4a94c82e6bd52a170`
- Purpose: very large `29f1...` lineage sample.
- Symbols/config: multi-content repeated blocks and encrypted segments retained.
- Dependencies/integration/risks/study: high-depth regression seed for previously discovered parser bugs.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/4dadaae04dffb6d272484cfd3d035fb8d8363440`
- Purpose: `217acc...` lineage mutation with truncated/shifted start.
- Symbols/config: starts mid-pattern then resumes expected large layout.
- Dependencies/integration/risks/study: stresses parser synchronization after broken preamble.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/4e60230d541fd734ccc0cb087676f5daefeb6185`
- Purpose: `29f1...` family large mutation.
- Symbols/config: mostly intact with local byte flips.
- Dependencies/integration/risks/study: useful for coverage-preserving differential fuzzing.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/4e80e8aa147e19cd3205f781fc02e18eb97c132a`
- Purpose: synthetic repetition stress input.
- Symbols/config: massive repetition of similar ASN.1/OID-like fragments (`*a...`) with tiny variation.
- Dependencies/integration/risks/study: targets loop bounds, dedup logic, and pathological runtime behavior in recursive decoders.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/5022a925bdaee07addcd2cfbf81de1a5ffaaabc5`
- Purpose: hybrid seed containing a partial large payload followed by repeated full object.
- Symbols/config: duplicated long encrypted-bag segments in one file.
- Dependencies/integration/risks/study: tests parser restart/continuation semantics and multi-object-bytes handling.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/50a91165b2c67e9894421d895d9e1897f25bdb70`
- Purpose: large `1095...` mutation with textual numeric artifacts injected.
- Symbols/config: mixed binary + inserted dotted numeric substrings near tail.
- Dependencies/integration/risks/study: exercises resilient parsing when attribute text partially mimics configuration/version strings.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/50d6f17bb0300164999356e2b5e8bb30cf3e4e4e`
- Purpose: very large `29f1...` variant with subtle corruption.
- Symbols/config: full layered structure preserved, small byte edits.
- Dependencies/integration/risks/study: good regression seed for non-crashing logic flaws (incorrect bag counts/selection).

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/5222a27cdc9b7897d037fcf5a4fb23f944e14d69`
- Purpose: compact malformed ASN.1 with mixed junk bytes.
- Symbols/config: inconsistent lengths, zero runs, and partial OID/tag fragments.
- Dependencies/integration/risks/study: focused on length validation and malformed-container bailout paths.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/534695e28e3161e69153ab2c04a9917f6a1f27c1`
- Purpose: large `1095...` family variant.
- Symbols/config: same encrypted bag scaffold; value/version bytes mutated.
- Dependencies/integration/risks/study: checks parser correctness when top-level version and inner algorithm fields disagree.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/539ee18bf7a16aa9f84e2703ca3f53a52547d258`
- Purpose: another `1095...` lineage mutation.
- Symbols/config: nearly identical outer structure, localized payload edits.
- Dependencies/integration/risks/study: helps isolate crash sensitivity to single-byte changes.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/54cba20a033aeb3ecf53d7557da2b0b7d23bc003`
- Purpose: `1095...`-style seed with more aggressive header/version corruption.
- Symbols/config: odd version byte and altered OIDs while deep payload remains.
- Dependencies/integration/risks/study: targets algorithm-id dispatch and version compatibility guards.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/55ec2319b1e9d5018ecdd9d98af2bfc55f862908`
- Purpose: large variant with mutated cryptographic OID field.
- Symbols/config: PBES/PKCS#12 algorithm identifier bytes differ from baseline.
- Dependencies/integration/risks/study: validates unsupported algorithm rejection and error propagation.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/569493294998a3a5f470f112fc44d3ba4c1e62cb`
- Purpose: single-fragment tiny seed.
- Symbols/config: essentially only start-of-sequence bytes.
- Dependencies/integration/risks/study: ensures parser handles degenerate 1-token input safely.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/5a2aa8dc3cd32eeb2ff6c031e3501edf71166ad3`
- Purpose: large `0069...` family variant.
- Symbols/config: mutated version/flags and damaged second content block.
- Dependencies/integration/risks/study: stresses parser recovery after first valid-ish block followed by malformed duplicate.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/5aa4722a11957f5e31be0248d7b9cffd92729f86`
- Purpose: large heavily edited `1095...` derivative.
- Symbols/config: contains visible inserted numeric strings and region overwrites.
- Dependencies/integration/risks/study: good for robust string/attribute decoding amid non-text intrusions.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/5c1e054b963ad537be30e13fdff7551f02589aec`
- Purpose: `29f1...` family large mutation.
- Symbols/config: preserved deep structure with minor field edits.
- Dependencies/integration/risks/study: keeps high coverage for bag traversal and cryptographic parameter decode.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/5f1447622a77a34ee02e6f6153e671b095ec662a`
- Purpose: `10f5...`/`217acc...` lineage large mutation.
- Symbols/config: long encrypted segments and bundle-style labels survive with tail corruption.
- Dependencies/integration/risks/study: stresses memory safety in repeated decryption-related parsing loops.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/5fc474c284fd8595b23e3c54aae703362be69264`
- Purpose: tiny malformed fragment.
- Symbols/config: short broken length/tag composition.
- Dependencies/integration/risks/study: early parse rejection and diagnostics path coverage.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/6221ea0d86baf26c07573cb0ad42a97574927f1f`
- Purpose: large `1095...` family mutation.
- Symbols/config: slight changes near tail attributes and text encoding.
- Dependencies/integration/risks/study: checks friendly-name/BMP parser robustness on near-valid inputs.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/624b2c19c806790184ab2aa72c8a9f11feb1a149`
- Purpose: very large `29f1...` lineage variant.
- Symbols/config: full repeated bag/cert content with tiny edits.
- Dependencies/integration/risks/study: regression seed for deep parser and memory ownership paths.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/651e60d038eb38a0c7c0c6868a479285fcad145e`
- Purpose: large `29f1...` derivative with localized mutation.
- Symbols/config: one or few bytes differ in encrypted/bag areas.
- Dependencies/integration/risks/study: branch-perturbation corpus member for reproducing fragile bugs.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/653b6166ec295b1cbd31c95fa5be7163051cb388`
- Purpose: large `1095...` family mutation.
- Symbols/config: altered OID/algorithm bytes and tail attribute string damage.
- Dependencies/integration/risks/study: targets algorithm parser + attribute parser interaction.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/65a105a328e9ba180c2443d427068812e414f627`
- Purpose: large `217acc...` lineage variant.
- Symbols/config: deep encrypted payloads with small inner shifts.
- Dependencies/integration/risks/study: useful for stressing offset-sensitive decode and data copying.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/68d536e1beb32c24bbc5d08f2b51f7693a4333c0`
- Purpose: tiny/truncated malformed seed.
- Symbols/config: minimal top-level structure and almost empty payload.
- Dependencies/integration/risks/study: ensures short-input handling remains safe and deterministic.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/69e6ebb4fcbf6adb721efcfff6aaeb806256406a`
- Purpose: aggressively corrupted large seed based on `1095...`.
- Symbols/config: many OID/tag flips, abnormal version/field values, and duplicated tail fragments.
- Dependencies/integration/risks/study: high-value adversarial case for parser hardening against semi-random structural corruption.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/6d11a94502e8e0cc8fa378ef3a0c1bbe00dc858e`
- Purpose: large mutation variant with injected numeric/text artifacts (same family as `5aa4...`).
- Symbols/config: repeated baseline structure plus inserted textual patterns in binary regions.
- Dependencies/integration/risks/study: probes parser assumptions about attribute encoding cleanliness.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/6e2af40d5498dc0aa391e45d664a997d31975e76`
- Purpose: large `1f2bd...`/`217acc...` lineage mutation.
- Symbols/config: deep encrypted payload retained; visible bundle label corruption near tail.
- Dependencies/integration/risks/study: good for deep-path memory safety and error unwinding coverage.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/70d52fd48afebc1596c2500b026b8f2ec4bfcfbf`
- Purpose: large mutation in `217acc...` family.
- Symbols/config: same envelope, selective byte perturbations.
- Dependencies/integration/risks/study: expands branch coverage with minimal structural drift.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/70fb3040108928469996d7fd89d422bfc3f5aae3`
- Purpose: tiny malformed seed with repeated short string-like fields.
- Symbols/config: compact nested sequences and trailing zeros.
- Dependencies/integration/risks/study: targets small object loops and malformed attribute decoding.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/7167a8caa13ec5fbc6a5cd2b32220798433654ad`
- Purpose: large `217acc...` derivative with OID mutation around bag algorithm.
- Symbols/config: same deep structure, slight algorithm-identifier perturbation.
- Dependencies/integration/risks/study: tests algorithm dispatch fallback and parser error classification.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/72c574f0cd4405053850ca7290015ca7e72d3b22`
- Purpose: large `217e...`/`13adc...` style mutation.
- Symbols/config: broad multi-content structure preserved.
- Dependencies/integration/risks/study: exercises extra-certs/CRL extraction paths under corruption.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/72c72a2aa365da5bf17cef7f7a0d53874eaceefc`
- Purpose: large mutation in `5aa4...`/`1095...` family.
- Symbols/config: duplicate-block behavior plus numeric/text artifact insertion.
- Dependencies/integration/risks/study: useful for parser desync and repeated-subtree handling robustness.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/73518d405cdcd59c6cac19f85d602af322d1347f`
- Purpose: very small malformed fragment with invalid tag/value mix.
- Symbols/config: top tag/value mismatch and zero-heavy tail.
- Dependencies/integration/risks/study: validates strict ASN.1 conformance checks near input start.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/73baa9693cb5e14a8497b7807eb0a1995ce68197`
- Purpose: large `217acc...` family mutation.
- Symbols/config: same major sections; scattered mid-body differences.
- Dependencies/integration/risks/study: maintains deep coverage while perturbing allocation/layout patterns.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/7540e05e8697300f60d7c09b0e0b40a233bc9950`
- Purpose: heavily corrupted `1095...`-like seed with multiple internal repeats.
- Symbols/config: many inserted numeric bytes and duplicated chunks.
- Dependencies/integration/risks/study: high stress for parser synchronization, long-run stability, and fuzz minimizer effectiveness.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/7676822ba848b14a48baefe260228afe50ebf490`
- Purpose: large `29f1...` lineage mutation.
- Symbols/config: near-identical structure with minor field edits.
- Dependencies/integration/risks/study: regression and crash triage seed for deep parser bugs.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/76dd4f545a510ee63ec104d0e2e75023c64afbef`
- Purpose: large `1095...` variant with mutated top-level content type OID/tag.
- Symbols/config: first envelope identifier is altered while inner layout remains.
- Dependencies/integration/risks/study: tests strictness of content-type validation and recovery.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/77347b7b34085730efa2c7be47d813771a0aff89`
- Purpose: large `217acc...` lineage variant.
- Symbols/config: same encrypted sections with slight branch-affecting byte flips.
- Dependencies/integration/risks/study: good for reproducibility of subtle parser-state bugs.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/7775aaab90436e66237d26994e6ceed05619ea91`
- Purpose: `0069...` family seed with major internal duplication and corruption.
- Symbols/config: repeated full large substructure and noisy control bytes.
- Dependencies/integration/risks/study: stresses loop/offset robustness and prevention of quadratic behavior.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/77fe345e34ade23ed9856596738f082497400072`
- Purpose: large `217acc...`-family mutation.
- Symbols/config: intact deep envelope with selective edits and drifted bytes.
- Dependencies/integration/risks/study: covers deep parse/decrypt/bag-walk paths under near-random perturbation.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/7be33d3cc1dca1a96da26d652359c622e8063298`
- Purpose: large mutated variant in same deep family.
- Symbols/config: minor early/body mutations while preserving overall format.
- Dependencies/integration/risks/study: branch-coverage broadening for the same core code paths.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/7c3e2da876535c67f96d4caad31c7c1ebc3351a3`
- Purpose: large mutation close to `7be3...`.
- Symbols/config: similarly structured deep encrypted payload with subtle header/body edits.
- Dependencies/integration/risks/study: useful pair for differential debugging of nondeterministic failures.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/7cf0b240b2c8d0c3cd753241e815971a3b2c85c0`
- Purpose: large `1095...` lineage mutation with version/field tweaks.
- Symbols/config: familiar multi-layer PKCS#12 envelope and damaged friendly-name tail.
- Dependencies/integration/risks/study: final high-depth seed in this group; strong for memory-safety and error-unwind regression checks across heavily nested inputs.

