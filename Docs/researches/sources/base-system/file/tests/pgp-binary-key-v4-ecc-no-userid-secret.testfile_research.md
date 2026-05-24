# Research: sources/base-system/file/tests/pgp-binary-key-v4-ecc-no-userid-secret.testfile

Source group: `group-002071-286c7159c0ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/file/tests/issue359xlsx.testfile`
- Purpose: Binary fixture for XLSX/OOXML detection regression (issue 359).
- Key symbols/config: ZIP container with `_rels/.rels`, `docProps/*`, `xl/workbook.xml`, `xl/worksheets/sheet1.xml`, `[Content_Types].xml`.
- Dependencies/integration: Exercises libmagic ZIP+OOXML heuristics; consumed by `tests/test.c` when paired with an expected `.result` (not shown here).
- Risks/study notes: Large binary fixture; brittle if OOXML detection wording changes.

### `sources/base-system/file/tests/jpeg-text.result`
- Purpose: Golden expected output string.
- Key symbols/config: `ASCII text, with no line terminators`.
- Dependencies/integration: Compared via exact `strcmp` in `tests/test.c`.
- Risks/study notes: Any wording/punctuation change in detector will fail this test.

### `sources/base-system/file/tests/jpeg-text.testfile`
- Purpose: Negative fixture ensuring JPEG-like prefix does not misclassify as JPEG.
- Key symbols/config: Starts with `/*! jP` (text, not valid JPEG SOI/JFIF structure).
- Dependencies/integration: Tests priority/order between text and JPEG signatures.
- Risks/study notes: Good anti-false-positive guard for short magic-like prefixes.

### `sources/base-system/file/tests/json1.result`
- Purpose: Golden output for valid JSON object.
- Key symbols/config: `JSON text data`.
- Dependencies/integration: Exact-match baseline for JSON detector.
- Risks/study notes: Sensitive to output wording changes.

### `sources/base-system/file/tests/json1.testfile`
- Purpose: Positive JSON fixture with nested object/array and booleans.
- Key symbols/config: Typical JSON object (`Image`, numeric fields, `Animated:false`, `IDs` array).
- Dependencies/integration: Validates general JSON parser acceptance.
- Risks/study notes: Useful “realistic JSON” sample; ensures whitespace tolerance.

### `sources/base-system/file/tests/json2.result`
- Purpose: Golden output for JSON array payload.
- Key symbols/config: `JSON text data`.
- Dependencies/integration: Paired with `json2.testfile`.
- Risks/study notes: Confirms arrays (not only objects) are recognized.

### `sources/base-system/file/tests/json2.testfile`
- Purpose: Positive JSON fixture containing array of geolocation objects.
- Key symbols/config: Top-level `[...]`, floating-point numbers, strings.
- Dependencies/integration: Ensures detector accepts top-level array JSON.
- Risks/study notes: Covers decimal and negative numeric parsing paths.

### `sources/base-system/file/tests/json3.result`
- Purpose: Golden output for valid structured JSON.
- Key symbols/config: `JSON text data`.
- Dependencies/integration: Exact string checked by harness.
- Risks/study notes: Baseline for nested content.

### `sources/base-system/file/tests/json3.testfile`
- Purpose: Positive JSON fixture with nested array/object.
- Key symbols/config: Keys `abc/json/ololo/subcrab`.
- Dependencies/integration: Exercises nested structures and indentation handling.
- Risks/study notes: Good readability fixture for debugging detector regressions.

### `sources/base-system/file/tests/json4.result`
- Purpose: Golden output for minimal valid JSON.
- Key symbols/config: `JSON text data`.
- Dependencies/integration: Paired with `[1]` fixture.
- Risks/study notes: Confirms smallest valid array case.

### `sources/base-system/file/tests/json4.testfile`
- Purpose: Minimal valid JSON fixture.
- Key symbols/config: `[1]`.
- Dependencies/integration: Edge-case acceptance test.
- Risks/study notes: Guards against overly strict parser assumptions.

### `sources/base-system/file/tests/json5.result`
- Purpose: Golden output for invalid JSON fallback.
- Key symbols/config: `ASCII text`.
- Dependencies/integration: Ensures malformed JSON is not classified as JSON.
- Risks/study notes: Validates parser strictness.

### `sources/base-system/file/tests/json5.testfile`
- Purpose: Invalid JSON fixture.
- Key symbols/config: `[1] 2` (trailing extra token).
- Dependencies/integration: Negative case for full-document JSON validation.
- Risks/study notes: Catches parsers that accept prefix-only JSON.

### `sources/base-system/file/tests/json6.result`
- Purpose: Golden output for valid JSON with whitespace.
- Key symbols/config: `JSON text data`.
- Dependencies/integration: Paired with `{"a":[ ]}`.
- Risks/study notes: Ensures whitespace inside arrays is accepted.

### `sources/base-system/file/tests/json6.testfile`
- Purpose: Valid JSON fixture with empty array and internal spaces.
- Key symbols/config: `{"a":[ ]}`.
- Dependencies/integration: Whitespace/lexing coverage.
- Risks/study notes: Useful for tokenizer boundary regressions.

### `sources/base-system/file/tests/json7.result`
- Purpose: Golden output for invalid literal handling.
- Key symbols/config: `ASCII text`.
- Dependencies/integration: Negative case for boolean token parsing.
- Risks/study notes: Ensures invalid keyword spellings fail.

### `sources/base-system/file/tests/json7.testfile`
- Purpose: Invalid JSON literal fixture.
- Key symbols/config: `{"tag": tLue}` (`tLue` invalid).
- Dependencies/integration: Parser strictness check.
- Risks/study notes: Catches case-insensitive literal bugs.

### `sources/base-system/file/tests/json8.result`
- Purpose: Golden output for valid boolean literal JSON.
- Key symbols/config: `JSON text data`.
- Dependencies/integration: Paired with valid `true` literal.
- Risks/study notes: Complements `json7` negative test.

### `sources/base-system/file/tests/json8.testfile`
- Purpose: Valid JSON boolean fixture.
- Key symbols/config: `{"tag": true}`.
- Dependencies/integration: Confirms correct keyword recognition.
- Risks/study notes: Minimal positive control.

### `sources/base-system/file/tests/jsonlines1.result`
- Purpose: Golden output for NDJSON detection.
- Key symbols/config: `New Line Delimited JSON text data`.
- Dependencies/integration: Tests separate classification from plain JSON.
- Risks/study notes: Detector wording is specific and brittle.

### `sources/base-system/file/tests/jsonlines1.testfile`
- Purpose: NDJSON fixture.
- Key symbols/config: Two JSON objects on separate lines.
- Dependencies/integration: Exercises line-delimited JSON path.
- Risks/study notes: Confirms multi-document newline framing detection.

### `sources/base-system/file/tests/keyman-0.result`
- Purpose: Golden output for Keyman KMX+ v0x1100.
- Key symbols/config: `Keyman Compiled Keyboard File version 0x1100 KMX+ Data`.
- Dependencies/integration: Paired with compiled keyboard binary.
- Risks/study notes: Version formatting is part of assertion.

### `sources/base-system/file/tests/keyman-0.testfile`
- Purpose: Binary Keyman KMX+ fixture.
- Key symbols/config: Starts `KXTS`, includes UTF-16 strings, metadata fields.
- Dependencies/integration: Exercises Keyman parser/version extraction.
- Risks/study notes: Large binary; likely synthetic but still format-dense.

### `sources/base-system/file/tests/keyman-1.result`
- Purpose: Golden output for older Keyman version.
- Key symbols/config: `Keyman Compiled Keyboard File version 0x600`.
- Dependencies/integration: Regression for version discrimination.
- Risks/study notes: Guards backward-compat detection.

### `sources/base-system/file/tests/keyman-1.testfile`
- Purpose: Binary fixture for Keyman v0x600.
- Key symbols/config: `KXTS` header; embedded strings like `Keyman`, `&NAME`.
- Dependencies/integration: Ensures parser handles legacy structure.
- Risks/study notes: Useful for format evolution coverage.

### `sources/base-system/file/tests/keyman-2.result`
- Purpose: Golden output for Keyman package container.
- Key symbols/config: `Keyman Compiled Package File`.
- Dependencies/integration: Paired with ZIP-like package fixture.
- Risks/study notes: Distinguishes package vs compiled keyboard.

### `sources/base-system/file/tests/keyman-2.testfile`
- Purpose: Keyman package fixture (`.kmp`-style ZIP bundle).
- Key symbols/config: ZIP members `k_000___null_keyboard.kmx`, `kmp.json`, `kmp.inf`.
- Dependencies/integration: Tests container-based Keyman detection.
- Risks/study notes: Multiple embedded files exercise deeper heuristics.

### `sources/base-system/file/tests/matilde.arm.result`
- Purpose: Golden output for AMR audio detection.
- Key symbols/config: `Adaptive Multi-Rate Codec (GSM telephony)`.
- Dependencies/integration: Paired with `#!AMR` fixture.
- Risks/study notes: Relies on strict header recognition.

### `sources/base-system/file/tests/matilde.arm.testfile`
- Purpose: AMR audio binary fixture.
- Key symbols/config: Starts with `#!AMR` magic, followed by frame-like binary data.
- Dependencies/integration: Validates AMR signature path.
- Risks/study notes: Large payload; mostly needed for robustness beyond header.

### `sources/base-system/file/tests/multiple-A.magic`
- Purpose: Custom magic ruleset A for multi-match behavior.
- Key symbols/config: `search` tests at offsets `0` and `16` for `{\rt1` and `ViVa2`.
- Dependencies/integration: Loaded with other magic fragments for `-k`/continue tests.
- Risks/study notes: Demonstrates multiple positive matches in one file.

### `sources/base-system/file/tests/multiple-B.magic`
- Purpose: Custom magic ruleset B for additional matches.
- Key symbols/config: `search` at offsets `6` (`ABCD`) and `10` (`TesT`).
- Dependencies/integration: Combined with A to test aggregate reporting.
- Risks/study notes: Offset overlap/order matters for output sequence.

### `sources/base-system/file/tests/multiple.flags`
- Purpose: Test runner flags for this case.
- Key symbols/config: `k` (maps to `MAGIC_CONTINUE` in `test.c`).
- Dependencies/integration: Enables multi-hit output.
- Risks/study notes: Without `k`, only first match would be reported.

### `sources/base-system/file/tests/multiple.result`
- Purpose: Golden combined output for multiple magic hits.
- Key symbols/config: Ordered list with escaped newlines and fallback text classification.
- Dependencies/integration: Verifies continuation and formatting composition.
- Risks/study notes: Highly order-sensitive.

### `sources/base-system/file/tests/multiple.testfile`
- Purpose: Text fixture containing all trigger substrings.
- Key symbols/config: `{\rt1`, `ABCD`, `TesT`, `ViVa2` in one line.
- Dependencies/integration: Drives rules from both `multiple-A.magic` and `multiple-B.magic`.
- Risks/study notes: Exact placement supports offset-based checks.

### `sources/base-system/file/tests/osm.result`
- Purpose: Golden output for OpenStreetMap XML detection.
- Key symbols/config: `OpenStreetMap XML data, ASCII text`.
- Dependencies/integration: Confirms domain-specific XML subtype detection.
- Risks/study notes: Depends on `<osm ...>` recognition.

### `sources/base-system/file/tests/osm.testfile`
- Purpose: Minimal OSM XML fixture.
- Key symbols/config: XML declaration plus `<osm version="0.6"...>`.
- Dependencies/integration: Exercises XML subtype detector over generic XML.
- Risks/study notes: Good minimal positive sample.

### `sources/base-system/file/tests/pcjr.result`
- Purpose: Golden output for PCjr cartridge image.
- Key symbols/config: `PCjr Cartridge image`.
- Dependencies/integration: Paired with synthetic header-only file.
- Risks/study notes: Potential false positives if heuristics are too loose.

### `sources/base-system/file/tests/pcjr.testfile`
- Purpose: Synthetic PCjr cartridge-like fixture.
- Key symbols/config: Human-readable header text plus mostly zero padding.
- Dependencies/integration: Tests identification from header metadata.
- Risks/study notes: May not represent full real cartridge layout.

### `sources/base-system/file/tests/pgp-binary-key-v2-phil.result`
- Purpose: Golden output for OpenPGP v2 public key.
- Key symbols/config: Version, creation timestamp, RSA 1024, packet summary.
- Dependencies/integration: Validates old PGP packet parsing.
- Risks/study notes: Includes legacy key semantics and exact date formatting.

### `sources/base-system/file/tests/pgp-binary-key-v2-phil.testfile`
- Purpose: Binary OpenPGP v2 public key fixture.
- Key symbols/config: Contains user ID `Philip R. Zimmermann <prz@acm.org>`.
- Dependencies/integration: Exercises packet decoding and algorithm/bit-size extraction.
- Risks/study notes: Historical sample; parser must handle old packet formats.

### `sources/base-system/file/tests/pgp-binary-key-v3-lutz.result`
- Purpose: Golden output for OpenPGP v3 public key.
- Key symbols/config: Version 3, RSA 1127 bits, packet summary.
- Dependencies/integration: Version-specific regression.
- Risks/study notes: Non-round key size (1127) tests exact extraction.

### `sources/base-system/file/tests/pgp-binary-key-v3-lutz.testfile`
- Purpose: Binary OpenPGP v3 key fixture.
- Key symbols/config: User ID includes `Lutz Donnerhacke`.
- Dependencies/integration: Ensures v3 parsing and signature packet handling.
- Risks/study notes: Dense packet stream; good robustness case.

### `sources/base-system/file/tests/pgp-binary-key-v4-dsa.result`
- Purpose: Golden output for OpenPGP v4 DSA public key.
- Key symbols/config: Version 4, DSA 1024, date, user ID/signature/certificate chain.
- Dependencies/integration: Confirms algorithm labeling for DSA path.
- Risks/study notes: Date and algo text must remain stable.

### `sources/base-system/file/tests/pgp-binary-key-v4-dsa.testfile`
- Purpose: Binary PGP v4 DSA key fixture.
- Key symbols/config: Includes user ID packet and signature packets.
- Dependencies/integration: Validates v4 packet interpretation.
- Risks/study notes: Large binary; truncation would invalidate parse.

### `sources/base-system/file/tests/pgp-binary-key-v4-ecc-no-userid-secret.result`
- Purpose: Golden output for v4 ECC secret key without user ID.
- Key symbols/config: `EdDSA; Signature; Secret Subkey; OpenPGP Certificate`.
- Dependencies/integration: Tests secret-key classification and “no user ID” path.
- Risks/study notes: Important for distinguishing secret subkey-only bundles.

### `sources/base-system/file/tests/pgp-binary-key-v4-ecc-no-userid-secret.testfile`
- Purpose: Binary v4 ECC secret-key fixture.
- Key symbols/config: EdDSA-related packets, signatures, subkeys, no visible UID packet.
- Dependencies/integration: Exercises packet-chain summarization logic.
- Risks/study notes: Sensitive to packet-order parsing bugs.

### `sources/base-system/file/tests/pgp-binary-key-v4-ecc-rev.result`
- Purpose: Empty expected output placeholder.
- Key symbols/config: File content is blank.
- Dependencies/integration: Likely used for expected “no classification”/known-issue case.
- Risks/study notes: Ambiguous intent; needs cross-check with matching `.testfile` in repo.

### `sources/base-system/file/tests/pgp-binary-key-v4-ecc-secret-key.result`
- Purpose: Golden output for v4 EdDSA secret key with user ID.
- Key symbols/config: Includes `User ID; Signature; OpenPGP Certificate`.
- Dependencies/integration: Positive case complementing no-userid variant.
- Risks/study notes: Ensures UID presence changes summary text.

### `sources/base-system/file/tests/pgp-binary-key-v4-ecc-secret-key.testfile`
- Purpose: Binary v4 EdDSA secret-key fixture with user ID.
- Key symbols/config: Contains UID `Edward Chris Carol <ed@carol.org>`.
- Dependencies/integration: Tests UID extraction and secret key labeling.
- Risks/study notes: Good modern ECC path coverage.

### `sources/base-system/file/tests/pgp-binary-key-v4-rsa-key.result`
- Purpose: Golden output for v4 RSA secret key.
- Key symbols/config: RSA 3072, includes User ID/signatures/certificate.
- Dependencies/integration: Algorithm-specific output regression.
- Risks/study notes: Exact key-size string is asserted.

### `sources/base-system/file/tests/pgp-binary-key-v4-rsa-key.testfile`
- Purpose: Binary v4 RSA secret-key fixture.
- Key symbols/config: UID includes `Ralf Steve Albertus`.
- Dependencies/integration: Validates RSA secret-key packet parsing.
- Risks/study notes: Very large sample; useful stress input.

### `sources/base-system/file/tests/pgp-binary-key-v4-rsa-no-userid-rev.result`
- Purpose: Empty expected output placeholder.
- Key symbols/config: Blank file.
- Dependencies/integration: Likely negative/revocation edge-case sentinel.
- Risks/study notes: Should be documented with corresponding fixture intent.

### `sources/base-system/file/tests/pgp-binary-key-v4-rsa-no-userid-secret.result`
- Purpose: Golden output for v4 RSA secret subkey without user ID.
- Key symbols/config: `Signature; Secret Subkey; OpenPGP Certificate`.
- Dependencies/integration: Distinguishes subkey-only secret material.
- Risks/study notes: Subtle summary differences prone to regressions.

### `sources/base-system/file/tests/pgp-binary-key-v4-rsa-no-userid-secret.testfile`
- Purpose: Binary RSA no-UID secret-key fixture.
- Key symbols/config: Secret packets plus signatures, no user ID packet.
- Dependencies/integration: Tests parser behavior without UID context.
- Risks/study notes: Useful for keyring fragment handling.

### `sources/base-system/file/tests/pgp-binary-key-v4-rsa-secret-key.result`
- Purpose: Golden output for v4 RSA secret key with UID.
- Key symbols/config: Same expected summary family as `...rsa-key.result`.
- Dependencies/integration: Paired with a similar RSA secret fixture.
- Risks/study notes: Potential duplicate coverage; still useful as regression anchor.

### `sources/base-system/file/tests/pgp-binary-key-v4-rsa-secret-key.testfile`
- Purpose: Binary v4 RSA secret key fixture (appears similar to `...rsa-key.testfile`).
- Key symbols/config: Includes UID and extensive signature data.
- Dependencies/integration: Confirms stable parsing across possibly duplicated sample variants.
- Risks/study notes: Duplicate-like fixtures can drift; keep synchronized intentionally.

### `sources/base-system/file/tests/pnm1.result`
- Purpose: Golden output for ASCII PGM.
- Key symbols/config: `Netpbm ... 2 x 2, greymap, ASCII text`.
- Dependencies/integration: Tests Netpbm mode parsing and dimension extraction.
- Risks/study notes: Dimension text formatting is exact-match sensitive.

### `sources/base-system/file/tests/pnm1.testfile`
- Purpose: Minimal ASCII PGM fixture.
- Key symbols/config: Header `P2`, width/height `2 2`, maxval `255`.
- Dependencies/integration: Positive case for text-mode greymap.
- Risks/study notes: Great minimal parser sanity test.

### `sources/base-system/file/tests/pnm2.result`
- Purpose: Golden output for raw PGM.
- Key symbols/config: `rawbits, greymap`.
- Dependencies/integration: Contrasts with ASCII variant.
- Risks/study notes: Ensures `P5` path produces rawbits wording.

### `sources/base-system/file/tests/pnm2.testfile`
- Purpose: Binary PGM fixture.
- Key symbols/config: Header `P5`, `2x2`, maxval `255`, four raw bytes.
- Dependencies/integration: Tests binary raster handling.
- Risks/study notes: Small but covers text+binary boundary parsing.

### `sources/base-system/file/tests/pnm3.result`
- Purpose: Golden output for ASCII PPM pixmap.
- Key symbols/config: `size = 10 x 20, pixmap, ASCII text`.
- Dependencies/integration: Tests pixmap subtype and dimension extraction.
- Risks/study notes: Header/data truncation tolerance may be under test.

### `sources/base-system/file/tests/pnm3.testfile`
- Purpose: P3 PPM fixture with comment line.
- Key symbols/config: `P3`, `# CREATOR: ...`, `10 20`, `255`.
- Dependencies/integration: Validates comment handling in header parse.
- Risks/study notes: Incomplete pixel payload suggests header-only classification behavior.

### `sources/base-system/file/tests/regex-eol.magic`
- Purpose: Custom magic demonstrating regex-at-end-of-line extraction.
- Key symbols/config: Base string `$ANSIBLE_VAULT`; continuations `regex/1l` for version and encryption algorithm; MIME and strength directives.
- Dependencies/integration: Tests regex continuation matching semantics and output interpolation `%s`.
- Risks/study notes: Relies on line-mode regex flags; subtle engine behavior changes can break it.

### `sources/base-system/file/tests/regex-eol.result`
- Purpose: Golden combined output for Ansible Vault custom rule.
- Key symbols/config: `Ansible Vault text, version 1.1, using AES256 encryption`.
- Dependencies/integration: Verifies regex captures appended in order.
- Risks/study notes: Regex capture formatting is strict.

### `sources/base-system/file/tests/regex-eol.testfile`
- Purpose: Fixture for Ansible Vault format.
- Key symbols/config: First line `$ANSIBLE_VAULT;1.1;AES256` plus long hex lines.
- Dependencies/integration: Drives base string + regex continuations from `regex-eol.magic`.
- Risks/study notes: Good real-world-like sample for line-anchored parsing.

### `sources/base-system/file/tests/registry-pol.result`
- Purpose: Golden output for Windows Group Policy registry policy.
- Key symbols/config: `Group Policy Registry Policy, Version=1`.
- Dependencies/integration: Tests `.pol` format parsing and version extraction.
- Risks/study notes: Exact version text is asserted.

### `sources/base-system/file/tests/registry-pol.testfile`
- Purpose: Binary fixture for Windows `PReg` policy format.
- Key symbols/config: Starts `PReg`, UTF-16LE registry paths/values, many policy entries.
- Dependencies/integration: Exercises parser against realistic enterprise policy content.
- Risks/study notes: Very large and verbose fixture; high value for regression stability.

### `sources/base-system/file/tests/rpm-v3.0-bin-aarch64.result`
- Purpose: Golden output for binary RPM architecture detection.
- Key symbols/config: `RPM v3.0 bin AArch64`.
- Dependencies/integration: Paired with rpm binary header fixture.
- Risks/study notes: Architecture string mapping is key assertion.

### `sources/base-system/file/tests/rpm-v3.0-bin-aarch64.testfile`
- Purpose: Binary RPM fixture targeting AArch64.
- Key symbols/config: RPM lead/header + tags showing `aarch64` metadata.
- Dependencies/integration: Tests arch extraction from RPM headers.
- Risks/study notes: Large fixture; also includes payload/compression tags.

### `sources/base-system/file/tests/rpm-v3.0-bin-powerpc64.result`
- Purpose: Golden output for PowerPC64 RPM detection.
- Key symbols/config: `RPM v3.0 bin PowerPC64`.
- Dependencies/integration: Regression for arch-specific classifier text.
- Risks/study notes: Distinguishes PowerPC naming from internal `ppc64le`.

### `sources/base-system/file/tests/rpm-v3.0-bin-powerpc64.testfile`
- Purpose: Binary RPM fixture for ppc64 family.
- Key symbols/config: Header metadata includes `ppc64le` build target.
- Dependencies/integration: Confirms mapping from tag values to output label.
- Risks/study notes: Mapping inconsistency risk if labels change.

### `sources/base-system/file/tests/rpm-v3.0-bin-s390x.result`
- Purpose: Golden output for s390x RPM detection.
- Key symbols/config: `RPM v3.0 bin S/390x`.
- Dependencies/integration: Paired with s390x RPM fixture.
- Risks/study notes: Checks architecture canonicalization.

### `sources/base-system/file/tests/rpm-v3.0-bin-s390x.testfile`
- Purpose: Binary RPM fixture for s390x.
- Key symbols/config: Header metadata includes `s390x` target and toolchain fields.
- Dependencies/integration: Validates s390x arch extraction path.
- Risks/study notes: Locale/format changes in output text could break test.

### `sources/base-system/file/tests/rpm-v3.0-bin-x86_64.result`
- Purpose: Golden output for x86_64 RPM detection.
- Key symbols/config: `RPM v3.0 bin i386/x86_64`.
- Dependencies/integration: Covers x86-family dual-label behavior.
- Risks/study notes: Output includes historical dual-arch wording; easy regression point.

### `sources/base-system/file/tests/rpm-v3.0-bin-x86_64.testfile`
- Purpose: Binary RPM fixture for x86_64.
- Key symbols/config: RPM headers with `x86_64` target, build metadata.
- Dependencies/integration: Exercises x86-specific classifier branch.
- Risks/study notes: Ensures compatibility with modern RPM tag sets.

### `sources/base-system/file/tests/rpm-v3.0-src.result`
- Purpose: Golden output for source RPM detection.
- Key symbols/config: `RPM v3.0 src`.
- Dependencies/integration: Distinguishes src RPM from binary RPM.
- Risks/study notes: Important for packaging workflows.

### `sources/base-system/file/tests/rpm-v3.0-src.testfile`
- Purpose: Source RPM fixture.
- Key symbols/config: Contains spec content and source-package style headers.
- Dependencies/integration: Validates source/binary discriminator logic.
- Risks/study notes: Includes embedded spec text; useful for parsing resilience.

### `sources/base-system/file/tests/rtfd.result`
- Purpose: Golden output for RTFD bundle detection.
- Key symbols/config: `Rich Text Format Directory`.
- Dependencies/integration: Paired with binary RTFD metadata fixture.
- Risks/study notes: macOS-specific format detection guard.

### `sources/base-system/file/tests/rtfd.testfile`
- Purpose: Minimal binary RTFD fixture.
- Key symbols/config: Contains markers like `__@PreferredName@__`, UTF8 preferred name fields.
- Dependencies/integration: Exercises RTFD-specific parser.
- Risks/study notes: Compact synthetic sample; may miss variant encodings.

### `sources/base-system/file/tests/searchbug.magic`
- Purpose: Reproducer for search continuation/offset behavior bug.
- Key symbols/config: Top rule `TEST`, two continuations (`(0)` and `(64)`), shared `use part2`, `search/12 ABC`, then print byte and absolute offset.
- Dependencies/integration: Tests `use`+`search` context handling at different base offsets.
- Risks/study notes: High-value regression for relative/absolute offset correctness.

### `sources/base-system/file/tests/searchbug.result`
- Purpose: Golden output showing both successful searches and offsets.
- Key symbols/config: Reports first at offset 11 and second at 75.
- Dependencies/integration: Verifies continuation state is reset/scoped correctly.
- Risks/study notes: Sensitive to off-by-one and base-offset bugs.

### `sources/base-system/file/tests/searchbug.testfile`
- Purpose: Fixture embedding two `ABC` tokens in spaced regions.
- Key symbols/config: Starts with `TEST`, includes `ABC1` near start and `ABC2` after +64 region.
- Dependencies/integration: Drives `searchbug.magic` dual-path output.
- Risks/study notes: Carefully crafted spacing; edits can invalidate offset assertions.

### `sources/base-system/file/tests/test.c`
- Purpose: C test harness that runs `libmagic` on a test file and compares output to expected text file.
- Key symbols/config: `xrealloc`, `slurp`, `main`; flags `-e` (`MAGIC_ERROR`) and `-k` (`MAGIC_CONTINUE`); `magic_open/load/file`; `setenv("TZ","UTC")`.
- Dependencies/integration: Core executor for all `.testfile` + `.result` comparisons with strict `strcmp`.
- Risks/study notes: Exact-string matching is brittle; error message path likely has minor bug (`argv[1]` used when printing load-file error for `argv[0]`).

### `sources/base-system/file/tests/uf2.result`
- Purpose: Golden output for UF2 firmware image detection.
- Key symbols/config: Family `ESP32-S2`, base address, total block count.
- Dependencies/integration: Tests UF2 header parse and metadata extraction.
- Risks/study notes: Counts/addresses are exact string components.

### `sources/base-system/file/tests/uf2.testfile`
- Purpose: UF2 firmware binary fixture.
- Key symbols/config: Starts with `UF2` signature and metadata strings (`circuitpython`, version/build info).
- Dependencies/integration: Validates UF2 parser and family ID mapping.
- Risks/study notes: Truncated sample still expected to parse header-level info.

### `sources/base-system/file/tests/utf16xmlsvg.result`
- Purpose: Golden output for UTF-16 SVG detection.
- Key symbols/config: `SVG ... Unicode text, UTF-16, little-endian text`.
- Dependencies/integration: Tests layered classification: XML subtype + encoding.
- Risks/study notes: Multi-attribute output is strict and easy to regress.

### `sources/base-system/file/tests/utf16xmlsvg.testfile`
- Purpose: UTF-16LE SVG document fixture.
- Key symbols/config: BOM + UTF-16 XML declaration + `<svg>` content from Illustrator.
- Dependencies/integration: Exercises UTF-16 decoding plus SVG tag recognition.
- Risks/study notes: Large text fixture; robust for encoding/subtype interplay.

### `sources/base-system/file/tests/xclbin.result`
- Purpose: Golden output for AMD/Xilinx xclbin container.
- Key symbols/config: AXLF marker, file size, creation time, shell name, UUID, section count.
- Dependencies/integration: Tests rich metadata extraction from xclbin header.
- Risks/study notes: Timestamp/UUID formatting must remain stable.

### `sources/base-system/file/tests/xclbin.testfile`
- Purpose: Binary xclbin fixture.
- Key symbols/config: Begins `xclbin2`, contains shell name and UUID bytes.
- Dependencies/integration: Validates AXLF signature path and metadata decoding.
- Risks/study notes: Appears truncated beyond header; focused on front-matter parsing.

### `sources/base-system/file/tests/xilinx.result`
- Purpose: Golden output for Xilinx BIT bitstream detection.
- Key symbols/config: Includes design name, user ID, tool version, part number, build date/time, data length.
- Dependencies/integration: Tests extraction of multiple text tags from BIT header.
- Risks/study notes: Very detailed expected string; sensitive to parser formatting changes.

### `sources/base-system/file/tests/xilinx.testfile`
- Purpose: Binary Xilinx BIT fixture.
- Key symbols/config: Field tags `a/b/c/d/e` with design, part (`7z010clg400`), date/time, payload length.
- Dependencies/integration: Exercises BIT metadata parser.
- Risks/study notes: Good targeted fixture for FPGA bitstream identification.

### `sources/base-system/file/tests/zstd-3-skippable-frames.result`
- Purpose: Golden output for Zstd with skippable frames scenario.
- Key symbols/config: `v0.8+`, `Dictionary ID: 1`.
- Dependencies/integration: Validates parser behavior across skippable frame layout.
- Risks/study notes: No paired `.testfile` shown here; relies on external fixture in suite.

### `sources/base-system/file/tests/zstd-dictionary-0.result`
- Purpose: Golden output for Zstd dictionary ID 0.
- Key symbols/config: `Zstandard dictionary (ID 0)`.
- Dependencies/integration: Dictionary file-type discriminator regression.
- Risks/study notes: Distinct from compressed frame classification.

### `sources/base-system/file/tests/zstd-dictionary-1.result`
- Purpose: Golden output for Zstd dictionary ID 1.
- Key symbols/config: `Zstandard dictionary (ID 1)`.
- Dependencies/integration: Confirms non-zero ID extraction.
- Risks/study notes: Numeric parse correctness check.

### `sources/base-system/file/tests/zstd-dictionary-2.result`
- Purpose: Golden output for large Zstd dictionary ID.
- Key symbols/config: `ID 285212672`.
- Dependencies/integration: Validates multi-byte ID decoding.
- Risks/study notes: Good endian/width regression guard.

### `sources/base-system/file/tests/zstd-skippable-frame-0.result`
- Purpose: Golden output for older Zstd frame version path.
- Key symbols/config: `Zstandard compressed data (v0.2)`.
- Dependencies/integration: Version-mapping regression.
- Risks/study notes: Distinguishes pre-0.8 signatures.

### `sources/base-system/file/tests/zstd-skippable-frame-4.result`
- Purpose: Golden output for Zstd v0.3 path.
- Key symbols/config: `v0.3`.
- Dependencies/integration: Version discriminator check.
- Risks/study notes: Depends on frame magic variant handling.

### `sources/base-system/file/tests/zstd-skippable-frame-8.result`
- Purpose: Golden output for Zstd v0.4 path.
- Key symbols/config: `v0.4`.
- Dependencies/integration: Version-detection coverage.
- Risks/study notes: Part of incremental version matrix.

### `sources/base-system/file/tests/zstd-skippable-frame-C.result`
- Purpose: Golden output for modern Zstd + dictionary ID.
- Key symbols/config: `v0.8+`, `Dictionary ID: 1`.
- Dependencies/integration: Ensures modern header parsing under skippable-frame conditions.
- Risks/study notes: Exact dictionary display is asserted.

### `sources/base-system/file/tests/zstd-v0.2-FF.result`
- Purpose: Golden output for crafted v0.2 header bytes.
- Key symbols/config: `Zstandard compressed data (v0.2)`.
- Dependencies/integration: Paired with minimal synthetic header fixture.
- Risks/study notes: Header-only test; not full stream validation.

### `sources/base-system/file/tests/zstd-v0.2-FF.testfile`
- Purpose: Minimal binary fixture for v0.2 signature.
- Key symbols/config: Starts with legacy magic bytes then filler.
- Dependencies/integration: Directly tests signature/version mapping.
- Risks/study notes: Tiny fixture isolates parser front-end logic.

### `sources/base-system/file/tests/zstd-v0.3-FF.result`
- Purpose: Golden output for v0.3 signature.
- Key symbols/config: `v0.3`.
- Dependencies/integration: Paired with synthetic v0.3 bytes.
- Risks/study notes: Version matrix completeness.

### `sources/base-system/file/tests/zstd-v0.3-FF.testfile`
- Purpose: Minimal v0.3 binary header fixture.
- Key symbols/config: Leading byte pattern updated from v0.2 case.
- Dependencies/integration: Exercises specific magic constant branch.
- Risks/study notes: Good for regression pinning.

### `sources/base-system/file/tests/zstd-v0.4-FF.result`
- Purpose: Golden output for v0.4 signature.
- Key symbols/config: `v0.4`.
- Dependencies/integration: Part of per-version detection tests.
- Risks/study notes: Header-byte mapping sensitivity.

### `sources/base-system/file/tests/zstd-v0.4-FF.testfile`
- Purpose: Minimal v0.4 signature fixture.
- Key symbols/config: Updated magic prefix with filler bytes.
- Dependencies/integration: Confirms v0.4 branch.
- Risks/study notes: Synthetic/compact, focused on magic parsing.

### `sources/base-system/file/tests/zstd-v0.5-FF.result`
- Purpose: Golden output for v0.5 signature.
- Key symbols/config: `v0.5`.
- Dependencies/integration: Version progression coverage.
- Risks/study notes: Exact label must match expected.

### `sources/base-system/file/tests/zstd-v0.5-FF.testfile`
- Purpose: Minimal v0.5 header fixture.
- Key symbols/config: Legacy magic sequence with v0.5 indicator.
- Dependencies/integration: Signature test only.
- Risks/study notes: No payload validation.

### `sources/base-system/file/tests/zstd-v0.6-FF.result`
- Purpose: Golden output for v0.6 signature.
- Key symbols/config: `v0.6`.
- Dependencies/integration: Regression for legacy version IDs.
- Risks/study notes: Keeps old-version support from regressing.

### `sources/base-system/file/tests/zstd-v0.6-FF.testfile`
- Purpose: Minimal v0.6 fixture.
- Key symbols/config: Header bytes targeting v0.6 detector.
- Dependencies/integration: Magic/version branch coverage.
- Risks/study notes: Tiny test, high signal.

### `sources/base-system/file/tests/zstd-v0.7-00.result`
- Purpose: Golden output for v0.7 without dictionary.
- Key symbols/config: `Dictionary ID: None`.
- Dependencies/integration: Checks dictionary-flag parsing.
- Risks/study notes: Important for optional-ID handling.

### `sources/base-system/file/tests/zstd-v0.7-21.result`
- Purpose: Golden output for v0.7 with dictionary ID 1.
- Key symbols/config: `Dictionary ID: 1`.
- Dependencies/integration: Paired with `...v0.7-21.testfile`.
- Risks/study notes: Confirms small ID decoding.

### `sources/base-system/file/tests/zstd-v0.7-21.testfile`
- Purpose: Minimal v0.7 fixture with dict ID flag/value.
- Key symbols/config: Header includes bytes yielding ID 1.
- Dependencies/integration: Tests v0.7 dictionary extraction path.
- Risks/study notes: Good bitfield regression case.

### `sources/base-system/file/tests/zstd-v0.7-22.result`
- Purpose: Golden output for v0.7 with dictionary ID 513.
- Key symbols/config: `Dictionary ID: 513`.
- Dependencies/integration: Ensures multi-byte ID parse at v0.7.
- Risks/study notes: Endianness-sensitive.

### `sources/base-system/file/tests/zstd-v0.7-22.testfile`
- Purpose: Minimal v0.7 fixture for two-byte dict ID.
- Key symbols/config: Header bytes chosen to decode `513`.
- Dependencies/integration: Covers wider ID decoding path.
- Risks/study notes: Guards against truncation to 8-bit.

### `sources/base-system/file/tests/zstd-v0.8-00.result`
- Purpose: Golden output for v0.8+ without dictionary.
- Key symbols/config: `Dictionary ID: None`.
- Dependencies/integration: Baseline for modern frame header.
- Risks/study notes: Important default-case behavior.

### `sources/base-system/file/tests/zstd-v0.8-01.result`
- Purpose: Golden output for v0.8+ with small dictionary ID.
- Key symbols/config: `Dictionary ID: 2`.
- Dependencies/integration: Paired with `...v0.8-01.testfile`.
- Risks/study notes: Verifies 1-byte ID decoding in modern mode.

### `sources/base-system/file/tests/zstd-v0.8-01.testfile`
- Purpose: Minimal v0.8+ fixture with dict ID 2.
- Key symbols/config: Header control byte + ID bytes.
- Dependencies/integration: Exercises modern dictionary field parser.
- Risks/study notes: Bitfield interpretation sensitive.

### `sources/base-system/file/tests/zstd-v0.8-02.result`
- Purpose: Golden output for v0.8+ with dict ID 770.
- Key symbols/config: `Dictionary ID: 770`.
- Dependencies/integration: 2-byte dict ID case.
- Risks/study notes: Endian correctness check.

### `sources/base-system/file/tests/zstd-v0.8-02.testfile`
- Purpose: Minimal v0.8+ two-byte dict ID fixture.
- Key symbols/config: Bytes decode to 770.
- Dependencies/integration: Covers alternate dict-length encoding.
- Risks/study notes: Catches size-field decode regressions.

### `sources/base-system/file/tests/zstd-v0.8-03.result`
- Purpose: Golden output for v0.8+ with 4-byte dict ID.
- Key symbols/config: `Dictionary ID: 84148994`.
- Dependencies/integration: Large-ID modern path.
- Risks/study notes: Ensures 32-bit decode path is used.

### `sources/base-system/file/tests/zstd-v0.8-03.testfile`
- Purpose: Minimal v0.8+ fixture for 4-byte dict ID case.
- Key symbols/config: Header selects 4-byte ID encoding.
- Dependencies/integration: Parser branch coverage for ID size selector.
- Risks/study notes: Good boundary test for ID-width logic.

### `sources/base-system/file/tests/zstd-v0.8-16.result`
- Purpose: Golden output for v0.8+ alternate flag pattern with ID 770.
- Key symbols/config: `Dictionary ID: 770`.
- Dependencies/integration: Tests additional frame-header control combinations.
- Risks/study notes: Prevents regressions in flag-bit masking.

### `sources/base-system/file/tests/zstd-v0.8-16.testfile`
- Purpose: Minimal modern Zstd fixture using control byte `0x16`.
- Key symbols/config: Encodes dict ID via non-default flags.
- Dependencies/integration: Bitfield interpretation coverage.
- Risks/study notes: Valuable for nuanced header parsing.

### `sources/base-system/file/tests/zstd-v0.8-20.result`
- Purpose: Golden output for v0.8+ with no dictionary under flag variant.
- Key symbols/config: `Dictionary ID: None`.
- Dependencies/integration: Confirms no-ID path despite nonzero control bits.
- Risks/study notes: Prevents false ID extraction.

### `sources/base-system/file/tests/zstd-v0.8-20.testfile`
- Purpose: Minimal fixture for control-byte `0x20` case.
- Key symbols/config: Header selects no dictionary ID.
- Dependencies/integration: Modern header option coverage.
- Risks/study notes: Bitwise parsing stability check.

### `sources/base-system/file/tests/zstd-v0.8-21.result`
- Purpose: Golden output for v0.8+ dict ID 1.
- Key symbols/config: `Dictionary ID: 1`.
- Dependencies/integration: Paired with `...v0.8-21.testfile`.
- Risks/study notes: Canonical small-ID case.

### `sources/base-system/file/tests/zstd-v0.8-21.testfile`
- Purpose: Minimal fixture for dict ID 1.
- Key symbols/config: Control byte indicates ID present, payload bytes encode 1.
- Dependencies/integration: Positive modern-ID path.
- Risks/study notes: Basic sanity anchor in matrix.

### `sources/base-system/file/tests/zstd-v0.8-22.result`
- Purpose: Golden output for v0.8+ dict ID 513.
- Key symbols/config: `Dictionary ID: 513`.
- Dependencies/integration: 2-byte modern ID decoding case.
- Risks/study notes: Endianness/length regression guard.

### `sources/base-system/file/tests/zstd-v0.8-22.testfile`
- Purpose: Minimal fixture producing dict ID 513.
- Key symbols/config: Chosen header bytes for 2-byte ID decode.
- Dependencies/integration: Validates correct ID assembly.
- Risks/study notes: Helps catch signed/unsigned decode errors.

### `sources/base-system/file/tests/zstd-v0.8-23.result`
- Purpose: Golden output for v0.8+ dict ID 67305985.
- Key symbols/config: `Dictionary ID: 67305985`.
- Dependencies/integration: 4-byte ID path in modern mode.
- Risks/study notes: Validates full-width little-endian parse.

### `sources/base-system/file/tests/zstd-v0.8-23.testfile`
- Purpose: Minimal modern fixture for 4-byte ID value.
- Key symbols/config: Bytes map to `0x04030201` style value.
- Dependencies/integration: Ensures wide-ID branch selection by header bits.
- Risks/study notes: High-value for subtle bit parsing.

### `sources/base-system/file/tests/zstd-v0.8-F4.result`
- Purpose: Golden output for v0.8+ control byte variant with no dictionary.
- Key symbols/config: `Dictionary ID: None`.
- Dependencies/integration: Coverage for high-bit control-byte values.
- Risks/study notes: Prevents accidental misdecode when reserved bits set.

### `sources/base-system/file/tests/zstd-v0.8-F4.testfile`
- Purpose: Minimal fixture using control byte `0xF4`.
- Key symbols/config: Header bytes imply no dictionary ID.
- Dependencies/integration: Edge control-byte branch test.
- Risks/study notes: Useful for robustness against unusual headers.

### `sources/base-system/file/tests/zstd-v0.8-FF.result`
- Purpose: Golden output for v0.8+ high control-byte with 4-byte dict ID.
- Key symbols/config: `Dictionary ID: 67305985`.
- Dependencies/integration: Most extreme control-byte variant in matrix.
- Risks/study notes: Guards parser against bitmask/order bugs.

### `sources/base-system/file/tests/zstd-v0.8-FF.testfile`
- Purpose: Minimal fixture for `0xFF` control-byte case.
- Key symbols/config: Encodes 4-byte dictionary ID in modern frame.
- Dependencies/integration: Final edge-case in version/ID matrix coverage.
- Risks/study notes: Important for hardening header parser against malformed-but-parseable inputs.

