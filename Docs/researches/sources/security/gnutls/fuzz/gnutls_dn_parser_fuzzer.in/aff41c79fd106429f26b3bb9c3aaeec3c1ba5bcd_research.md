# Research: sources/security/gnutls/fuzz/gnutls_dn_parser_fuzzer.in/aff41c79fd106429f26b3bb9c3aaeec3c1ba5bcd

Source group: `group-026552-f87ec10d8a0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `010b850777e9975f59114f0364de6ec10d979b63`
Purpose/Role: DN parser fuzz seed for `gnutls_dn_parser_fuzzer`; Symbols: valid-ish `SEQUENCE/SET` with OID `2.5.4.11` (OU) and punctuation payload `,<++,<`; Dependencies: ASN.1 DN decoding path; Risks: delimiter-heavy printable handling; Study: verify OU string escaping/normalization.

### `018c690a425e1f4b7ba4fb73aeb68d6f4a9d4f82`
Purpose/Role: corpus seed; Symbols: OID `2.5.4.10` (O) plus long quote/backtick run; Dependencies: attribute-value string parsing; Risks: quote-run parsing and boundary logic; Study: check truncation and quote-preserving transforms.

### `03095df07316bbdee006c453b9ac1cc6cfc251f7`
Purpose/Role: stress seed; Symbols: huge nested `30/31` structure, repeated short OIDs, malformed lengths; Dependencies: recursive ASN.1 walkers; Risks: stack/CPU blowup, length underflow/overflow; Study: recursion depth and malformed-length guards.

### `03408d8aa4bc76c81b39b2f8fd1d8c0a67ec01f9`
Purpose/Role: minimal structural seed; Symbols: repeated tiny empty `SET/SEQ` pairs; Dependencies: container decoding; Risks: empty-RDN handling bugs; Study: ensure empty relative DN sets are rejected safely.

### `034d8de31e623570afe06463ff68ef9c1399be94`
Purpose/Role: corpus seed; Symbols: OID `2.5.4.41` (`name`) with `MMM+++`; Dependencies: known attribute mapping; Risks: uncommon attribute OID path; Study: verify mapping of rare DN attributes.

### `04d4f3e6c18ac05cbbd721bcfd249bf520cdb55d`
Purpose/Role: size/depth stress seed; Symbols: long repetitive empty containers; Dependencies: iterator loops over RDNs; Risks: quadratic behavior, parser timeout; Study: complexity limits and early-abort thresholds.

### `051f2b72d284aec82650ebd32ba5d660200b390c`
Purpose/Role: mixed-encoding seed; Symbols: CN/`name`/`givenName` OIDs with UTF-16-ish, Greek text, and invalid tags; Dependencies: charset conversion path; Risks: encoding confusion and invalid surrogate handling; Study: UTF-8/UTF-16 validation.

### `0b08d86cb9c1646f30d166c59859e0b6090362ce`
Purpose/Role: punctuation seed; Symbols: OU (`2.5.4.11`) with comma/plus pattern; Dependencies: AVA printer/parser; Risks: escaping ambiguity; Study: round-trip stringization.

### `0bfd3413334108a11ef5ed39dbb9efea286f2522`
Purpose/Role: mega-stress seed; Symbols: extreme repetition, embedded literals (`printable string` fragments), malformed subtrees; Dependencies: full DN parser + string type decoders; Risks: OOB read/write, pathological runtime; Study: sanitizer coverage for long mixed garbage.

### `0c32eaea779d5098da4d4ee6d5844d3aa867b205`
Purpose/Role: structural noise seed; Symbols: flat sequence of `1\0` blocks; Dependencies: tag parser; Risks: wrong tag/length recovery loops; Study: ensure deterministic failure path.

### `0d6457f4277daa73d4aede300b1b1f6848ca0d98`
Purpose/Role: tiny malformed seed; Symbols: short `30 08` with empty sets; Dependencies: minimal input fast-path; Risks: short-input edge case; Study: verify no uninitialized reads.

### `11ce74e470dd7cf23442e913a36682fbaa74557e`
Purpose/Role: malformed attribute seed; Symbols: OID `2.5.4.7` (L) with invalid string tag/length; Dependencies: locale attribute decode; Risks: type mismatch handling; Study: graceful reject of bad string type.

### `1335989548ec91ab7720c6008665c05c0f2efb28`
Purpose/Role: short malformed seed; Symbols: OU OID + impossible value length bytes; Dependencies: length decoder; Risks: length overread; Study: boundary check at AVA value parse.

### `160ecbbdcabf5fcc99d8b41a0ed52c5635905d07`
Purpose/Role: repetitive empty-RDN seed; Symbols: many `SET{SEQ{0}}`; Dependencies: RDN loop; Risks: high-iteration empty entries; Study: cap on RDN count.

### `186bd91ea76fa41179028c5cf264b5ca216a76dd`
Purpose/Role: short attribute seed; Symbols: OID `2.5.4.41` with `""`; Dependencies: uncommon OID value path; Risks: zero/quote literal parsing; Study: accept/reject policy for empty-ish values.

### `19dc10568109d9c8807639ec536a3bc18930cee9`
Purpose/Role: invalid-OID seed; Symbols: corrupted OID bytes in AVA; Dependencies: OID decoder; Risks: OID parser overflow/invalid base-128 decode; Study: strict OID validation.

### `1af08fff65ef67a1327adba76cb0baebb9d287cb`
Purpose/Role: corrupted OID seed; Symbols: OID prefix altered (`U�`), punctuation payload; Dependencies: OID parse and fallback logic; Risks: misclassification of unknown attributes; Study: unknown OID handling path.

### `1bf800ea5e82c0806e4e6e30e6b7577b7b0d057f`
Purpose/Role: long printable payload seed; Symbols: repeated `2.5.4.41` with long `<...>` runs and binary inserts; Dependencies: long string handling; Risks: off-by-one in value copy; Study: max-length and NUL-byte handling.

### `1cdadd4d54532b459737605bb4296d7212d33717`
Purpose/Role: string-escaping seed; Symbols: O=`Yyy""""...;...`; Dependencies: printable string parser; Risks: escaped quote/semicolon ambiguity; Study: text canonicalization.

### `1d05c0605487eb15d134e66e4a404643038879a8`
Purpose/Role: medium nested malformed DN; Symbols: mix of `name` and `locality` OIDs with repeated `####]` text and truncation; Dependencies: multi-AVA iteration; Risks: mid-stream truncation; Study: partial-RDN cleanup after parse failure.

### `1d2b7db82eb0a246db195b9b65639cfa464983bd`
Purpose/Role: mixed-bad-OID seed; Symbols: corrupted country/street-like OIDs and UTF16 markers; Dependencies: OID + BMPString path; Risks: bad tag propagation; Study: invalid OID should not poison subsequent AVAs.

### `1f5ed631c1565f80f262294c775b7e5756bea13f`
Purpose/Role: repeated attribute-type confusion seed; Symbols: many `2.5.4.41`/`2.5.4.7` with `0 ` and `####]`; Dependencies: repeated AVA parse loop; Risks: memory churn and stale-state bugs; Study: per-AVA state reset.

### `202779f854d45e4c7730061dce038624c77c50f9`
Purpose/Role: unknown-attribute seed; Symbols: OID `2.5.4.46` repeated values `1`/`6`; Dependencies: unknown OID handling; Risks: mapper table bounds; Study: stable behavior for unsupported OIDs.

### `254ffa066d805c699843822d4eaa4ad51be91196`
Purpose/Role: tiny malformed control seed; Symbols: invalid terminal bytes after minimal structure; Dependencies: top-level ASN.1 envelope parsing; Risks: short-read and error-code consistency; Study: deterministic rejection.

### `278f8eb49a5067921bcfc4cb5477ba335ded1f63`
Purpose/Role: OID corruption corpus seed; Symbols: several near-`2.5.4.x` OIDs with byte flips and bad string tags; Dependencies: OID decode + string-type dispatch; Risks: dispatch to wrong decoder; Study: robust OID-to-type mapping.

### `2813bbaf8874e07e761ac66b82f5637fc5940bae`
Purpose/Role: very large stress seed; Symbols: repeated template blobs + corruption spikes + `\xFF` runs; Dependencies: parser hot loops; Risks: DoS via worst-case parsing; Study: time/iteration caps.

### `2816aa17a3c747763c8f8e78b4e7806b59a8672d`
Purpose/Role: short locality seed; Symbols: L (`2.5.4.7`) with escape-heavy `\>\>\\`; Dependencies: printable escaping; Risks: backslash handling; Study: escaped-char normalization.

### `288f1b9a2b04a3e218be7a1288517bff1cdd4cb6`
Purpose/Role: compact multi-AVA seed; Symbols: `name` + `title` OIDs with tiny numeric values; Dependencies: multiple AVAs in one DN; Risks: ordering/merge logic; Study: verify AVA boundaries in compact forms.

### `28b817244b3303888b7cad5e0dde34f25cdd7acf`
Purpose/Role: generic ASN.1 noise seed; Symbols: repeated short OID `06 02 01 00` patterns; Dependencies: generic AVA parser path; Risks: unsupported OID loops; Study: ensure linear-time reject.

### `295d29545f9aeb1fee94578f8721b5b4b7f5f12b`
Purpose/Role: malformed OU seed; Symbols: OU with impossible UTF length marker; Dependencies: string length decoding; Risks: integer underflow on len-remaining; Study: sanitizer around len arithmetic.

### `2b024772e3b1bbf8654bb201f48722ac30c1fb81`
Purpose/Role: tiny `name` seed; Symbols: short punctuation payload `;[`; Dependencies: uncommon DN attribute; Risks: delimiter semantics; Study: escaping policy.

### `2b15a7c9b34925835de52a58eb442c89083df099`
Purpose/Role: organization-value fuzz seed; Symbols: O value of repeated `c/7/;` chars; Dependencies: PrintableString constraints; Risks: class acceptance mismatch; Study: accepted charset enforcement.

### `2d96a50eebdd07641e65de9c2636188f4aa2dced`
Purpose/Role: mixed-language malformed seed; Symbols: corrupted OIDs + Greek text fragments + invalid country value; Dependencies: multibyte parsing; Risks: transcoding errors and invalid Unicode; Study: conversion error paths.

### `2e1830c8c91c1824984419f33f9467a7d856a7f8`
Purpose/Role: O attribute printable stress seed; Symbols: mixed `B/8/\` patterns; Dependencies: printable decoder; Risks: repetitive pattern parsing edge cases; Study: compare canonical output stability.

### `2e7e3cec541ef266124085222d87e5b65eeb0caf`
Purpose/Role: long repeated locality/name seed; Symbols: alternates `2.5.4.41` and `2.5.4.7`, includes broken UTF tags; Dependencies: repeated AVA loop; Risks: state bleed between AVAs; Study: parser reset correctness.

### `313fa38665a8c7179f8b5bd72e6a7c3137d7f265`
Purpose/Role: binary-heavy long-value seed; Symbols: huge invalid bytes in `name` values; Dependencies: long buffer handling; Risks: signedness and non-UTF bytes; Study: reject path without data-dependent crashes.

### `3208f63c10c889c794f055f4bf1b96536695cba3`
Purpose/Role: country-code edge seed; Symbols: `2.5.4.6` with malformed 2/4-byte values; Dependencies: country attribute validator; Risks: fixed-length assumptions; Study: strict 2-char country constraints.

### `323cd8cfbed17a9a8a23aaf752fa7e36ba3877bf`
Purpose/Role: patterned org-name seed; Symbols: O value with repeating `w,,vO...`; Dependencies: printable parser; Risks: repeated punctuation normalization; Study: ensure no parser backtracking blowup.

### `34955286ad5d2357d1510e8ea582aa945e5004f7`
Purpose/Role: org-name + binary tail seed; Symbols: long quote/run then NUL bytes tail; Dependencies: length-bound string reads; Risks: embedded NUL and trailing garbage; Study: truncation handling.

### `3642b192c52600266744dba799bb92aef9ff762e`
Purpose/Role: country attribute repetition seed; Symbols: repeated `2.5.4.6` with valid/invalid strings; Dependencies: repeated fixed-field checks; Risks: validator inconsistency across entries; Study: uniform rule application.

### `388016901ee84c54c9dc871530d42940d34d73e9`
Purpose/Role: short repeated `name` seed; Symbols: 4 AVAs with tiny/invalid values; Dependencies: compact loop logic; Risks: one-off at end-of-sequence; Study: terminal AVA parse.

### `38ad4ba60f601d8cb1ec986154f419aaf0cee8fa`
Purpose/Role: repeated malformed UTF string seed; Symbols: multiple `name` AVAs with `1E` long-length confusion; Dependencies: BMPString parser; Risks: length decode abuse; Study: big-endian 2-byte char checks.

### `38ad547f545378244727154e4a51daf6ea4b3665`
Purpose/Role: repeated invalid OU values; Symbols: OU with malformed `16` length/value repeated; Dependencies: IA5/UTF handling; Risks: repeated invalid-len stress; Study: error-rate path performance.

### `39e1301ac40f32c028c4562146b370ee7fd99271`
Purpose/Role: complex malformed multi-attribute seed; Symbols: varied OIDs (`2.5.4.20`, `17`, `6`, `7`, `41`) with tag confusion and repetition; Dependencies: broad DN attribute decoder coverage; Risks: cross-attribute parser desync; Study: ensure failure isolation and no carry-over.

### `3d15de3d6764ee59fba690c50022465c5b11ec52`
Purpose/Role: repeated unknown OID seed; Symbols: `2.5.4.46` values `64/0/64/1`; Dependencies: unsupported OID path; Risks: lookup and canonicalization edge cases; Study: consistent handling of unknown attr with small values.

### `3da08a77c320db8f0c86d83fa634257800023373`
Purpose/Role: long tag-variation seed; Symbols: same AVAs with differing string tags (`14/1C/16/72`) and bad bytes; Dependencies: string-type multiplexer; Risks: wrong decoder selected by malformed tags; Study: strict tag validation matrix.

### `3da8775c88e6f93563448bfe4234e6fb7beeddb5`
Purpose/Role: minimal giant-length seed; Symbols: declared huge sequence then mostly `1\0`; Dependencies: outer length handling; Risks: declared-vs-actual length mismatch; Study: bounds check before iteration.

### `3e6e843940a4bc94a4e3e4337772cfbce1d6eb80`
Purpose/Role: organization printable pattern seed; Symbols: mixed `RR<<><...`; Dependencies: text normalization; Risks: parser behavior on oscillating punctuation; Study: canonical order/escaping output.

### `3eb30a65cf2d9711c13c61b0bcddab2c230789ce`
Purpose/Role: multi-attr type-mix seed; Symbols: OID `2.5.4.15`, OU, mixed tags `13/14`; Dependencies: attribute-type-specific expectations; Risks: tag-policy mismatch; Study: strict per-attribute type acceptance.

### `41450d5860295cb6e19a2fc1256fcd6a061bd164`
Purpose/Role: nested unknown-OID stress seed; Symbols: `2.5.4.12` plus many tiny raw OIDs; Dependencies: generic AVA decoding; Risks: malformed embedded OID loops; Study: malformed OID short-circuiting.

### `42b256393769e38cfa3eddd8f4afc28982eb2f05`
Purpose/Role: OU punctuation seed; Symbols: `,>>+>>`; Dependencies: escape rules; Risks: plus/comma split ambiguity; Study: RDN separator handling.

### `42d49d02f2c1bf758b9c6767ba5fa263a4df7857`
Purpose/Role: very long mixed-OID seed; Symbols: many near-valid OIDs with tag/value corruption and truncated tail; Dependencies: full DN parser; Risks: desynchronization and late crash; Study: fuzz minimization target for reproducing boundary bug.

### `4422fb529180c446e5c7716a32293884764c2b9b`
Purpose/Role: extreme repetition mega-seed; Symbols: repeated template blocks with intermittent corruption and counter-like blobs; Dependencies: parser throughput paths; Risks: CPU/memory DoS, parser drift; Study: performance profiling under worst corpus.

### `4451713732a771995cff3d3f948fb870e93a586f`
Purpose/Role: small country/OID corruption seed; Symbols: country OID variants, one corrupted OID byte; Dependencies: OID map and value checks; Risks: mapper fallback bugs; Study: unknown-vs-known country attr behavior.

### `45dc2c73fe07b6f71f56d8097a7fdd504509350f`
Purpose/Role: long repeated locality/name seed; Symbols: repetitive `####]` values with one mutated OID; Dependencies: repeated AVA parse; Risks: delayed-state corruption; Study: compare to `2e7e...`/`49c29...` family for common crash signatures.

### `472e20e0cbc1a273d43e74addd05f768eb19daa9`
Purpose/Role: tiny malformed OID seed; Symbols: short OIDs `06 01` with bad continuation; Dependencies: OID primitive parser; Risks: malformed base-128 single-byte path; Study: reject invalid one-byte OID safely.

### `475f261bc235e7eb8f14da5d702b7affb0b963aa`
Purpose/Role: multilingual/binary mix seed; Symbols: CN/O/state/country fields with Greek and emoji + corrupted bytes; Dependencies: Unicode conversion and normalization; Risks: invalid UTF sequences crossing AVA boundaries; Study: conversion failure isolation.

### `48616511d73b47d7dee463eba6f56c4a11dd5709`
Purpose/Role: hybrid mega-seed; Symbols: combines large repetitive template plus repeated `2.5.4.7/41` AVAs and OID corruption; Dependencies: broad parser paths; Risks: both complexity and correctness failures; Study: split for differential fuzz triage.

### `49c29c8862885677f86b458087b64623f8e73f1c`
Purpose/Role: repeated locality/name variant seed; Symbols: many `####]` with one malformed segment (`####0 `); Dependencies: AVA repeat loop; Risks: parser desync on malformed mid-value; Study: sequence recovery behavior.

### `4bb400005e4d5d3778bf9c0e93023dfd9b663aef`
Purpose/Role: UTF-heavy short DN seed; Symbols: emoji and Greek with bad tags on CN/state/country; Dependencies: UTF decoding; Risks: incorrect tag-to-string decoder selection; Study: ensure invalid tag does not bypass validation.

### `4e5880b4e535b414925956a8af706d902c6bdaa0`
Purpose/Role: mixed binary+UTF seed; Symbols: starts with malformed organization value then random OID bytes tail; Dependencies: parser recovery after first AVA failure; Risks: cascading parse faults; Study: fail-fast vs recover semantics.

### `516bb50281fe19963196d261c1c7c3f108d6a6de`
Purpose/Role: tiny malformed `name` seed; Symbols: short value with non-ASCII byte; Dependencies: short-value validator; Risks: signed char handling; Study: consistent error code.

### `528a6d64140947cc2240d01db4dc16bd0041b5ab`
Purpose/Role: printable pattern seed; Symbols: O value with `N>>>...`; Dependencies: printable parser; Risks: repetitive delimiter normalization; Study: canonical output deterministic.

### `52aa9eb135d4ba88d6bd3abf3d9f33b51057aad1`
Purpose/Role: invalid OID header seed; Symbols: `06 05` then nonsensical bytes; Dependencies: OID decoder; Risks: malformed OID read beyond buffer; Study: robust OID length bounds.

### `53d4924fe9e3cce0993bb64d2e3fd89cb13c303d`
Purpose/Role: malformed OID length seed; Symbols: `06 04 55 00 00 00...`; Dependencies: OID decoding; Risks: accepting invalid OID arcs; Study: strict DER OID rules.

### `53e217f08054bbc7928288756b06af243bd5859e`
Purpose/Role: long repetitive mixed-tag seed; Symbols: many `2.5.4.41/7/4/5` AVAs, tag flips (`14/1E/1A`) and truncation; Dependencies: full DN AVA parsing; Risks: type confusion and state bleed; Study: isolate failing subtype transitions.

### `541a0f4bbed2e2163bebb514a52ae48c06bdc40e`
Purpose/Role: tiny `name` punctuation seed; Symbols: value `E<`; Dependencies: basic printable decode; Risks: edge punctuation acceptance; Study: escaping rules.

### `54700e145337ce227933fb7458a9d3c6a62ea0bd`
Purpose/Role: repeated unusual OID seed (`2.5.4.44`); Symbols: multiple tags (`13/14`) and value-size variants; Dependencies: uncommon attribute path; Risks: inconsistent type handling for same OID; Study: per-OID allowed string types.

### `55198bc999d1bdeeda53f2279dfc700f5be33668`
Purpose/Role: repeated malformed locality seed; Symbols: `2.5.4.7` with alternating bad BMP/Teletex lengths; Dependencies: string decoder switching; Risks: decoding state corruption; Study: validator strictness across repeated malformed AVAs.

### `574a19917559bdb553ed141ff80db13c027b1c8e`
Purpose/Role: country+attr mix seed; Symbols: country OID with malformed trailing attr OID byte; Dependencies: mapper and per-attr checks; Risks: corrupted OID carryover; Study: parser re-sync after OID error.

### `59ac3f21a96a581fc05f630ef2104bc30ccfb49a`
Purpose/Role: repeated tiny `name` seed; Symbols: three AVAs `Z/Z'/ZZ`; Dependencies: sequence of short AVAs; Risks: low-length edge cases; Study: 2-byte value handling.

### `59c3682bd05d385f6fd85e0ed2617d66268b9336`
Purpose/Role: OU string seed; Symbols: mixed punctuation with embedded control-like byte; Dependencies: printable processing; Risks: non-printable in printable class; Study: charset enforcement.

### `5a398c984cb8c1ff0c0f60f854b253975bd6e9e6`
Purpose/Role: uncommon OID repetition seed (`2.5.4.44` + L at end); Symbols: odd integer-like values in string fields; Dependencies: uncommon attr decoding; Risks: numeric-text confusion; Study: attribute-specific validation.

### `5ac100fcb2c74d807ba59fde648e40e450b7bf52`
Purpose/Role: long empty-structure stress seed; Symbols: repeated tiny `SET/SEQ 0`; Dependencies: loop controls; Risks: parser spend on mostly-null structures; Study: maximum RDN count limits.

### `5b1a7f26e0337ae32a36aae53a73e283eb9c47ef`
Purpose/Role: repeated malformed length seed; Symbols: three `name` AVAs with `14 80 00` style; Dependencies: indefinite/invalid length rejection; Risks: BER-vs-DER confusion; Study: forbid indefinite lengths in DER.

### `5cfbddb19f18e48d3dee70a74da24e75203bdfdd`
Purpose/Role: length and blob-mix seed; Symbols: random binary spans + nested minimal DN; Dependencies: outer parser resilience; Risks: accidental parser drift into binary payload; Study: hard fail on malformed outer lengths.

### `5d5998bdb42f1b567b081ce1df4e165c6b8179d9`
Purpose/Role: tiny `name` punctuation seed; Symbols: value `E\`; Dependencies: escape path; Risks: trailing escape char; Study: output escaping correctness.

### `5e5b1d4b1088398ed6df08ebb4f49f63d2488652`
Purpose/Role: repeated OID `2.5.4.46` + serialNumber mix; Symbols: mostly `01` values with one `)`; Dependencies: unknown attr handling + serialNumber path; Risks: attr-map collisions; Study: canonical ordering with unknowns.

### `5e63ecea347c3d97f0cd6873959cc5dca82fbdd9`
Purpose/Role: short malformed `name` seed; Symbols: value `K"`; Dependencies: short string path; Risks: quote handling in 2-byte values; Study: escaping round-trip.

### `60ecf0fef1bab6a81381cb6e5944ccc2f5be65a7`
Purpose/Role: mixed OID corruption seed; Symbols: leading OID byte changed (`U\0-`), CN with `#QX...`; Dependencies: OID parser + CN path; Risks: partially valid OID acceptance; Study: strict first-arc validation.

### `634e73b784113cabac2167da8e8f67fe97bd015a`
Purpose/Role: locality-heavy malformed seed; Symbols: OID bitflips (`U;`, `w`, corrupted locality); Dependencies: broad error paths; Risks: wrong attribute dispatch from near-miss OIDs; Study: table lookup hardening.

### `647ba6fc94fafb51177696f18b80f2deb3528e71`
Purpose/Role: OU punctuation seed; Symbols: `-&<!<<`; Dependencies: printable parser; Risks: delimiter semantics; Study: canonical escaping.

### `65b3c51b9750563fd9d5d2c9110ff24cf474fada`
Purpose/Role: large repetitive mega-seed (family with `4422...`/`9a5d...`); Symbols: repeated template blocks + corruption chunks; Dependencies: hot parsing loops; Risks: performance and latent OOB; Study: deduplicate family, keep smallest crash-reproducer.

### `6764a5fb1b8fbd1b36295b563a05e32c9ebdb55c`
Purpose/Role: tiny country tag-variant seed; Symbols: OID `2.5.4.6` with unexpected string tag; Dependencies: country validator; Risks: accepting wrong ASN.1 type; Study: enforce PrintableString length=2.

### `6854877955fe801596bfce1c8d6b4aadd199791e`
Purpose/Role: long-value mutation of `1bf800...`; Symbols: repeated `<` runs with embedded NULs; Dependencies: long value decode; Risks: NUL truncation bugs; Study: ensure length-based not NUL-terminated handling.

### `6b4cf7dfb2db96877d2b88219df24fd7e2cec353`
Purpose/Role: degenerate length seed; Symbols: starts valid then huge NUL run; Dependencies: outer length parse; Risks: declared-length mismatch; Study: early bounds reject.

### `6e3a97b445893efde5cbaa9fe4a620aaf2995d94`
Purpose/Role: country attr variation seed; Symbols: country with tag/value permutations ending `)`; Dependencies: per-attr checks; Risks: near-valid country handling; Study: behavior difference vs `b14b...`.

### `6eae924cf5e94ce0d685557eb123490aae4d3fde`
Purpose/Role: simple empty-block seed; Symbols: `30 10` then eight `1\0`; Dependencies: generic sequence parser; Risks: infinite loop on zero-length entries; Study: loop progress assertions.

### `6f36a7f8420a96ec657cc24f5c6901093fa9ee65`
Purpose/Role: tiny broken OID seed; Symbols: short `06 01` + trailing zeros; Dependencies: primitive OID decoding; Risks: malformed scalar parse; Study: reject with stable error path.

### `6f7a7b01e2c6c33479f04e7d03c60954ebb15067`
Purpose/Role: long mixed-tag/locality seed; Symbols: many attr OIDs with tag mutations and repetitive `##` patterns; Dependencies: per-AVA tag validation; Risks: decoder confusion and truncation; Study: cross-check tag acceptance matrix.

### `6fae4675921c188eca48b60a54a975ec86a0d83f`
Purpose/Role: binary template seed; Symbols: non-DN-like literal pattern around `110/06+`; Dependencies: resilience to non-ASN1-ish payload; Risks: false positives in partial parser; Study: ensure strict DER framing required.

### `71c3ee266933e1cb9b5a672d2fb0957fc0902519`
Purpose/Role: multi-attribute concise seed; Symbols: CN/street/givenName with `_<_` and `_))`; Dependencies: common attr decoders; Risks: ordering and duplicate attribute behavior; Study: repeated attribute semantics.

### `7248f78577137f21a22fface5f28e1687fa19ef5`
Purpose/Role: tag-variant locality/name seed; Symbols: frequent `16` tag usage and malformed lengths (`T`,`r`); Dependencies: string-type dispatch; Risks: acceptance of illegal tag-length combos; Study: strict DER length checks.

### `73a678b2bde5b450e42612a2312b7b8c139522c9`
Purpose/Role: short UTF16-like `name` sequence; Symbols: three `name` AVAs with malformed UCS2 bytes; Dependencies: BMPString decoder; Risks: odd-byte-count UTF16; Study: even-length enforcement.

### `75bc8e1368e01255ec4c34509c7bf648e75210e3`
Purpose/Role: baseline tiny country seed; Symbols: country=`ES`; Dependencies: nominal valid attr path; Risks: low (control seed); Study: useful as near-valid baseline.

### `760c0144e352d7ef766c158d2dccf1d2e59ace58`
Purpose/Role: repeated unknown OID `2.5.4.65` seed; Symbols: multiple same AVA then one mutated terminal; Dependencies: unknown OID handler; Risks: repetitive unknown attr memory growth; Study: dedup behavior.

### `7680dd79827dab54cc304debaf90b6477e69d248`
Purpose/Role: locality punctuation seed; Symbols: L value `>">""]`; Dependencies: quote escaping; Risks: quote/backslash formatting bugs; Study: canonical print stability.

### `76a445d241d5815857243b46cb7f4048c34942ed`
Purpose/Role: CN/country/CN mixed-type seed; Symbols: CN with odd tag `1C`, country-like values in CN; Dependencies: attr-tag policy; Risks: misapplied country validation to CN; Study: attribute-scoped validators.

### `76b51e5ff9079ff7d641a50c1d66a5a74c017235`
Purpose/Role: malformed nested multilingual seed; Symbols: corrupted first OID then duplicated CN/O blocks with binary tails; Dependencies: nested structure + UTF text; Risks: parser resync after invalid parent AVA; Study: fail boundary at malformed OID.

### `76d060fb6c764d572555aef1ab4f29ec3ab54a14`
Purpose/Role: CN repetition seed; Symbols: CN short value + two longer variants; Dependencies: CN value decoder; Risks: short/long form transitions; Study: boundary around length 2 vs 4.

### `782cad6cd95b6deb65d4aa75a64c3f063dc1d584`
Purpose/Role: organization punctuation seed; Symbols: `w,...vOv...`; Dependencies: printable parser; Risks: repetitive separators; Study: parser should stay linear.

### `789ebdaddb24d2ccb240de76b96c9a5d6666ea20`
Purpose/Role: repeated tiny `name` seed; Symbols: four identical AVAs (`9 `); Dependencies: duplicate AVA handling; Risks: repeated attr dedup/canonicalization; Study: output ordering stability.

### `7c985a37a1d28fcec37680999f47ab8e88bf5952`
Purpose/Role: repeated malformed OID/value length seed (`2.5.4.44`); Symbols: same malformed wide-string marker repeated; Dependencies: repeated decode error path; Risks: repeated allocation/free churn; Study: memory profile under repeated fail.

### `7cedc9cf671e93bdd9b9b5a23975a5ec592d63dc`
Purpose/Role: long repeated locality/name malformed seed; Symbols: alternating malformed `1E/16/14` patterns and corrupted tail; Dependencies: repeated AVA parser; Risks: cumulative parser drift; Study: identify first divergence point via trace logging.

### `7e15e976de861b3396c9107fc16f9185f7bda3ff`
Purpose/Role: corrupted OID family seed; Symbols: `U;`, `U{` and location-like long strings with digits; Dependencies: OID decoder + string classes; Risks: wrong parsing of near-valid OIDs; Study: OID strictness tests.

### `7f2d0610d543e5ea65b4fa18e051c40f5ad4e00a`
Purpose/Role: org string seed (variant); Symbols: long `<` sequence with RR markers; Dependencies: printable parsing; Risks: repetitive-char stress; Study: compare with `3e6e...`.

### `8105628e88718b9ba15b66ca1dd89bc0be14aa83`
Purpose/Role: mega-seed duplicate family (with embedded `printab...` fragment); Symbols: huge repetitive malformed blocks; Dependencies: parser hot path; Risks: high CPU + corruption edge; Study: cluster with `0bfd...`/`9a5d...` for triage.

### `81b9ea9310f9d958d8415728b685556f8c1965b3`
Purpose/Role: multilingual near-valid/malformed seed; Symbols: CN/O/state/country with Greek + bad tag bytes; Dependencies: Unicode decode path; Risks: partial valid data after invalid headers; Study: parser rollback behavior.

### `839803ddbeb39507983081941b02722aed216aed`
Purpose/Role: repeated OU malformed wide-string seed; Symbols: same `1C` odd-length values across 4 AVAs; Dependencies: BMPString validator; Risks: repeated odd-length handling; Study: constant-time reject.

### `84d0640334ee7398ee6f8df7d90f9bbaea1b9ea4`
Purpose/Role: tiny malformed OID container; Symbols: minimal `06 01` with trailing zeros; Dependencies: primitive parser; Risks: empty-content behavior; Study: reject without recursion.

### `84e96fa4ed56541dc4ec6f5df3498488ab80d8d1`
Purpose/Role: mixed-corrupt UTF seed; Symbols: two large mirrored blocks with corrupted OIDs and long printable payloads; Dependencies: parser recovery across duplicated subtrees; Risks: second-half parse after first failure; Study: mirrored block differential debugging.

### `854a05dc9c0e81bf9f8cac4b42cd4a987230dc54`
Purpose/Role: long malformed locality/name seed; Symbols: repeated `1E` strings with corrupted multibyte chars and malformed final length; Dependencies: UTF16/BMP and printable decoders; Risks: multibyte boundary errors; Study: first malformed UTF boundary.

### `85e4befa36cb7f3213f98048030d152f78085cbb`
Purpose/Role: small raw-OID sequence seed; Symbols: repetitive `06 02` integer-ish OIDs in nested sets; Dependencies: generic OID decode; Risks: unsupported OID path correctness; Study: verify no special-case assumptions for `2.6.*`.

### `86d08e16fceeecfcda52068c7647a4f9ceb72379`
Purpose/Role: multilingual corrupted-value seed; Symbols: Greek-like text plus binary noise in CN/O/state/country; Dependencies: charset conversion; Risks: invalid UTF leading to overread; Study: conversion error propagation.

### `896801b5c9bff5418e32c254bca517910b92b44f`
Purpose/Role: locality escape seed; Symbols: value `\<>\>]`; Dependencies: escape parser; Risks: backslash + bracket handling; Study: printed DN escaping.

### `8a956977d328e3f1d796c456ba7fbf98edc119fa`
Purpose/Role: mostly-valid multilingual seed with OID mismatch; Symbols: CN/O/state + final OID `2.5.4.38` for country-like value; Dependencies: OID semantics; Risks: semantically wrong attr accepted; Study: attribute meaning validation.

### `8ae8556585d6cd57dca275567096a252675270bf`
Purpose/Role: very long malformed locality/name seed; Symbols: large repeated blocks with OID/tag flips and corrupted tails; Dependencies: repeated AVA processing + unknown OID path; Risks: parser drift and late crash; Study: reduce to minimal failing chunk.

### `8e0547e2921304e8ccb717b10015673173a098a3`
Purpose/Role: multilingual truncation seed; Symbols: CN/O/state with inserted NULs and truncated fields; Dependencies: NUL-safe string handling; Risks: premature termination if C-string assumptions leak in; Study: length-based processing audit.

### `8e42977f9d494e46a9f3e29f3e51867e9d1e9b92`
Purpose/Role: pure punctuation organization seed; Symbols: O value all `+`; Dependencies: printable handling; Risks: degenerate but valid-looking value handling; Study: canonicalization stability.

### `9080df49cc671d4acca69ff68b49fa27543ffbaf`
Purpose/Role: long repeated locality/name seed with multiple OID/tag bitflips; Symbols: mixed valid/corrupt AVAs and truncated tail; Dependencies: broad DN decoder; Risks: inconsistent error from similar malformed tuples; Study: normalize error behavior across variants.

### `914a12eedae81ecce91cf6d46450116d52a35681`
Purpose/Role: structured numeric/OID stress seed; Symbols: repeated short OIDs and tiny numeric values with heavy repetition; Dependencies: integer and OID decode loops; Risks: loop-count blowup; Study: complexity with many small AVAs.

### `91805a7a6b961e5a9aaa3ad3cda11c799cfc2d88`
Purpose/Role: OU punctuation seed; Symbols: `,,x,,x`; Dependencies: printable parser; Risks: comma separator confusion; Study: escaped comma round-trip.

### `92f69736258f315964154624c8a93505c601f999`
Purpose/Role: multilingual corrupted tag seed; Symbols: CN/O/state with malformed tags and partial Greek text; Dependencies: type dispatch + UTF decode; Risks: wrong string decoder selected; Study: tag sanity before decoding.

### `93e71bc237cdec3f813cae906a9e840bd6d8cc21`
Purpose/Role: long repeated mixed-tag seed; Symbols: many `name/locality/country` AVAs with tag changes and control bytes; Dependencies: per-AVA validation; Risks: parser acceptance drift across similar malformed AVAs; Study: compare acceptance matrix by tag.

### `940d4af4ee4ed959863f71439660d5553c7d2590`
Purpose/Role: multilingual truncation variant (close to `8e0547...`); Symbols: similar Greek fields with fewer binary gaps; Dependencies: Unicode decoding; Risks: inconsistent behavior between close variants; Study: differential compare with sibling seed.

### `9430dbaf658ca5e9c2753d53244afd3e522da8a1`
Purpose/Role: repeated uncommon OID seed; Symbols: many `2.5.4.44` values `0x0001`, final AVA OID swap to `2.5.4.41`; Dependencies: OID mapping; Risks: end-of-sequence attribute-switch handling; Study: last-AVA transition.

### `971057504f341b9079a11187bb6039c268104418`
Purpose/Role: mixed-validity multilingual/punctuation seed; Symbols: title/O/state and corrupted location OID (`E` instead of `U`); Dependencies: OID parser + string checks; Risks: near-valid OID typo tolerance; Study: strict OID byte matching.

### `977050aafba850f50d2f27ec61c682c81e49d25d`
Purpose/Role: repeated OU wide-string/tag mix seed; Symbols: alternating `1C`/`14` encodings and control bytes; Dependencies: string-type decoder matrix; Risks: inconsistent type acceptance; Study: per-OID allowed tag policy.

### `999a6471c1e652ebe69d2bff4ad094b8f19bf52e`
Purpose/Role: punctuation-heavy multilingual seed; Symbols: title/O/state/location with plus/B pattern and odd first value bytes; Dependencies: mixed field parsing; Risks: malformed first AVA impacts rest; Study: parser state reset.

### `9a5da3e1f45b46810d2e69a6216f3969fb8b5a0e`
Purpose/Role: mega repetitive stress seed family; Symbols: huge template blocks + binary inserts (`'�...`) and corrupted segments; Dependencies: parser throughput and robustness; Risks: extreme runtime and hidden overflow; Study: seed minimization + timeout metrics.

### `9a6e529720d9b42987104712b5f55d8b2afac16f`
Purpose/Role: OU punctuation seed; Symbols: `-&<<<<`; Dependencies: printable parser; Risks: delimiter-heavy tiny input; Study: canonical escaped output.

### `9bf95dfffa2a936e6f0668726e538f5181843cec`
Purpose/Role: country/OU/OID corruption seed; Symbols: country `,`, malformed OU tag, corrupted third OID; Dependencies: attr tag validation; Risks: corrupted OID dispatch; Study: early OID failure boundaries.

### `9d0ec6fb67254ec791ed6fbf9c191a2402e7c939`
Purpose/Role: O value punctuation seed; Symbols: `7cccc77;;;;...`; Dependencies: PrintableString handling; Risks: repeated delimiter sequences; Study: performance on repetitive printable chars.

### `9d5772e2495e88a3deb3dd0a53e38538606a347b`
Purpose/Role: long mixed malformed AVA seed; Symbols: includes bad OIDs (`K`, `.`), many repeated locality/name fields, and truncated tail; Dependencies: broad parser + error recovery; Risks: desync and incorrect continuation after bad AVA; Study: trace first malformed OID impact.

### `9db8a9c1806f3ffae74c8395a72c2254fd4a4b8b`
Purpose/Role: large numeric/OID stress seed; Symbols: repeated tiny OIDs and many `2~`/`1~`-like values with corruption; Dependencies: compact AVA loops; Risks: arithmetic and loop robustness; Study: guard counters and bounds.

### `9e299f58ecd71cfb38f25d8b770e7f9c86d91f6c`
Purpose/Role: short tag-variant locality seed; Symbols: two L AVAs with `1C 00` and `1C FF`; Dependencies: wide-string length checks; Risks: zero-length/odd byte handling; Study: reject invalid wide strings consistently.

### `9eaddecd144098df104d4508fbd572077c7acce4`
Purpose/Role: repeated `name` with one corrupted value seed; Symbols: mostly `QQQQ`, one bad tail byte; Dependencies: repeated AVA parsing; Risks: late-item corruption handling; Study: check per-item failure isolation.

### `a0b7c12d3d552754166573fec1a14bfebe8931fe`
Purpose/Role: minimal valid-looking `name=ES`-style seed with tag mismatch possibility; Symbols: `13 02 ES`; Dependencies: short PrintableString path; Risks: baseline acceptance differences; Study: good control for mutation comparisons.

### `a202f898139cb54b3319b7dade1c4ac0a0cc4f1f`
Purpose/Role: tiny `name` long-value marker seed; Symbols: value `;;{;`; Dependencies: small string parse path; Risks: value-length edge; Study: short malformed payload behavior.

### `a308d0abdd67286bee76217224b6d85784042f0c`
Purpose/Role: tiny mixed-space value seed; Symbols: `name` value `" S"`; Dependencies: whitespace handling; Risks: trimming/canonicalization inconsistencies; Study: leading-space policy.

### `a3a5c7939ea4841f952cd665fed9799c9fb1b6fa`
Purpose/Role: malformed mini-OID sequence; Symbols: two short OIDs with bad second values; Dependencies: OID decoder; Risks: base-128 continuation mishandling; Study: primitive OID rejection path.

### `aa07da6178b7f82ef8e2aaa1c55c62c43934bb70`
Purpose/Role: extremely large mixed binary/text seed; Symbols: many repeated organization AVAs with embedded binary/counter blobs and `prin...` fragments; Dependencies: long-string + malformed-length handling; Risks: severe complexity and potential memory safety; Study: prioritize minimization and sanitizer triage.

### `aa714d2f0abe8f590f28b25716e56120f952b8c7`
Purpose/Role: repeated locality/name medium seed; Symbols: recurring valid-looking skeleton with `####]`; Dependencies: repeated AVA loops; Risks: parser drift on repetitive structure; Study: compare against sibling seeds for deterministic failures.

### `af63d81647ec7ebcf94181c77b7f0786a39765c6`
Purpose/Role: large repeated malformed locality/name seed; Symbols: recurring blocks + occasional OID/tag mutations; Dependencies: parser state management; Risks: cumulative state corruption; Study: split block boundaries to isolate trigger.

### `afb518318c9bfed5b07870dfc0dec5b0fe6d5e29`
Purpose/Role: triple malformed wide-string `name` seed; Symbols: repeated `1E` with invalid length marker; Dependencies: BMPString decode; Risks: repeated odd-length failures; Study: ensure fail-fast per AVA.

### `aff41c79fd106429f26b3bb9c3aaeec3c1ba5bcd`
Purpose/Role: flat minimal stress seed; Symbols: many `1\0` entries only; Dependencies: container iterators; Risks: zero-content loop behavior; Study: progress invariant in decode loop.

### `b14b100cd71ddf972df942e873d5146354065c19`
Purpose/Role: country attr type/length variant seed; Symbols: country with values `�`, `"  X "`, `#XX)`; Dependencies: country validator; Risks: non-2-char acceptance; Study: strict country constraints.

### `b180e1d3b16c24cd42890cae676e570822829344`
Purpose/Role: multilingual corrupted DN seed; Symbols: broken UTF chunks in CN/O/state with mixed tags; Dependencies: Unicode decode and tag checks; Risks: decoding on malformed boundaries; Study: isolate first invalid encoding failure.

### `b65f2a445e6103c20e838848ad4fc0c56dd053f7`
Purpose/Role: mixed CN/name/state seed; Symbols: includes NUL, Greek text, and corrupted OID bytes; Dependencies: UTF decoder + OID validation; Risks: NUL embedding and OID corruption interplay; Study: parse-stop position analysis.

### `b7d7589b3dfc7df077674df776ed9ddbec3c5093`
Purpose/Role: organization printable + binary-byte seed; Symbols: `++����++...`; Dependencies: printable/UTF fallback behavior; Risks: invalid byte in PrintableString; Study: strict charset reject.

### `b88e1608c177956fec350f1d22c7ef0c6fc38666`
Purpose/Role: repeated tiny OID chain seed; Symbols: many identical short OIDs with one mutated byte; Dependencies: primitive OID parser in loops; Risks: repetition-induced parser slowdown; Study: OID decode micro-benchmark.

### `b93418259ad2b44330179025a74aa5bcbac63927`
Purpose/Role: truncated envelope seed; Symbols: only `30` with huge/incomplete length bytes; Dependencies: top-level DER length parse; Risks: immediate short-read edge; Study: top-level length validation.

### `bb096f7ea004313746967ad22fe0881a6c50b6d9`
Purpose/Role: huge repeated numeric/OID seed; Symbols: repeated small OID/value tuples across very long stream; Dependencies: loop robustness; Risks: integer overflow in counters/offsets; Study: 64-bit index safety and timeout caps.

### `be7e9a78e67188df4b5d0b1c27148d5abbfe9c66`
Purpose/Role: mixed OID corruption + slash-heavy printable seed; Symbols: invalid first OID arc and long backslash runs; Dependencies: OID parse + escaped string handling; Risks: backslash escaping plus malformed OID; Study: ensure isolated failures.

### `c1b7ec184d2c1046a6243be62820f2b531338814`
Purpose/Role: compact `name`+OU seed; Symbols: mixed `13` string tags with simple values; Dependencies: short AVA sequence path; Risks: small-value canonicalization; Study: compare with `c5e3...` for tag differences.

### `c29005f7ce105fae869c524757c034ea18ea0592`
Purpose/Role: large repetition/corruption seed (same mega-family); Symbols: long template with corruption and truncation midway; Dependencies: parser resilience at stream corruption points; Risks: desync leading to OOB access; Study: identify first bad block offset.

### `c327181f7bc2e29fd3c61f2af9ecfc23bcb99243`
Purpose/Role: repeated malformed `name` with indefinite-like lengths; Symbols: four AVAs `14 80 00`; Dependencies: DER strictness; Risks: BER indefinite length mis-acceptance; Study: enforce DER-only.

### `c37e181ad64a48cb0e4b38aa5e7da5fd627b0925`
Purpose/Role: tiny `name=;;` seed; Symbols: short printable punctuation; Dependencies: small-string path; Risks: separator confusion; Study: escaping round-trip.

### `c429ad6e595435afd68b7510c26ad5b497df01ec`
Purpose/Role: all-country OID misuse seed; Symbols: all fields use `2.5.4.6` with long Greek/emoji values; Dependencies: attribute semantic validation; Risks: wrong-length country values accepted in non-country contexts; Study: ensure semantics checked by OID, not value content.

### `c4f9d884444f75d75934607ebd0b2cf7282b3405`
Purpose/Role: repeated malformed uncommon OID seed; Symbols: many `2.5.4.44` wide-string values with non-UTF bytes; Dependencies: repeated decoder failure path; Risks: repeated malformed handling leaks; Study: memory leak check.

### `c521e7f0357f8def89c1fe061afafb77f25b7aff`
Purpose/Role: repeated short OID sequence with terminal corruption; Symbols: many `06 01 12 3B`, one `12 �`, trailing malformed tail; Dependencies: primitive OID parser; Risks: end-of-buffer handling; Study: last-element parse safety.

### `c5e35962edc6e080e83bc9b568d507d80a0856ac`
Purpose/Role: country short-value variant seed; Symbols: values include NUL and punctuation; Dependencies: country validator; Risks: embedded NUL and wrong length; Study: strict 2-byte printable only.

### `c6c2b1027fc6a51b782eec4fae607126b4c7e330`
Purpose/Role: tiny `name` value seed; Symbols: value `>S`; Dependencies: short printable decode; Risks: punctuation boundary; Study: baseline tiny malformed compare.

### `ca6b3f8363abd02d99d6fc1302cec31f08c20a05`
Purpose/Role: mixed attr/tag seed with repeated blocks; Symbols: country/serial/locality with alternating `1B/1E/07/00` tag patterns; Dependencies: multiple type decoders; Risks: tag-policy confusion; Study: per-OID allowed ASN.1 type table.

### `ccea0195a0d53f7fb6d457e3d688666c7a872c98`
Purpose/Role: tiny `name` UTF-like seed; Symbols: `1E 02 ES`; Dependencies: BMPString path; Risks: wrong type accepted for `name`; Study: tag restrictions.

### `ce0c6f731f8bb37634ce9b66339c382bd09990ab`
Purpose/Role: OU wide-string punctuation seed; Symbols: OU via `1E` with mixed symbols; Dependencies: BMPString parser; Risks: odd-length or invalid char units; Study: UTF16 even-length enforcement.

### `ce444f46ee7a1eae47fa8767cc05d51975714599`
Purpose/Role: large numeric/OID repetition seed; Symbols: repeated short OID/value motifs with corruption; Dependencies: compact repeated decode loops; Risks: arithmetic overflow and drift; Study: instrument offsets/counters.

### `d13d06494aa958ec67e3f5dedbbbbdc1f7024b9d`
Purpose/Role: OU punctuation seed; Symbols: `,A>+,A`; Dependencies: printable parser; Risks: comma/plus parsing; Study: escaped output.

### `d141b228c06a564e3c464ef3b81e56117966f16d`
Purpose/Role: repeated malformed UTF16 `name` seed; Symbols: four AVAs with `1E 02` and non-ASCII bytes; Dependencies: BMPString decoder; Risks: invalid code unit acceptance; Study: strict UTF16 validation.

### `d18c435f3a4b412812067d42c2136e6a804b04f1`
Purpose/Role: locality punctuation seed; Symbols: `\<>\>\`; Dependencies: escape handling; Risks: trailing backslash cases; Study: canonical escaping.

### `d409ebd1849738ca706e88180be1a2fb55c5f52a`
Purpose/Role: 2-AVA locality wide-string seed; Symbols: first has NULs, second mixed bytes; Dependencies: BMPString decoder; Risks: embedded NUL/unit boundaries; Study: value-length vs embedded NUL behavior.

### `d41dc1e381fdd20b1675d12a7bf2c1645e9f09cc`
Purpose/Role: OU punctuation seed; Symbols: `-=-==-`; Dependencies: printable parser; Risks: repeated punctuation degenerate case; Study: canonicalization.

### `d44032301ef094e0337421962837924d9cbff0df`
Purpose/Role: long binary-rich organization seed; Symbols: repeated large O values containing `prin` and structured binary chunks; Dependencies: long-value length handling; Risks: binary data in text type and truncation; Study: strict text-class validation.

### `d474d237887c610a62945febbe18c675e01d3995`
Purpose/Role: country/OU/CN mixed tag seed; Symbols: tags `16/13/0C` cross-used; Dependencies: per-OID string-type checks; Risks: accepting invalid tag types; Study: schema enforcement by OID.

### `d563eab3423f1c83d067c497682bf83de2bb544d`
Purpose/Role: organization punctuation variant; Symbols: `sO(N>>>>>>>>...`; Dependencies: printable parsing; Risks: repetitive sequences; Study: complexity remains linear.

### `d609125300a3bf8c4638c1ee21293106c4155bd7`
Purpose/Role: huge repetitive locality/name hybrid seed; Symbols: many repeated `####]` AVAs with OID/tag corruption and embedded mega-template fragment; Dependencies: parser resilience and performance; Risks: high complexity + desync; Study: split into macro blocks for triage.

### `d64bed0b1112f5e11035959ae2313e98ae5e126c`
Purpose/Role: extremely large mixed-attribute malformed seed; Symbols: repeated `2.5.4.20/6/8/4/...` with many OID bitflips (`W` vs `U`); Dependencies: broad attribute handlers; Risks: huge state-space and inconsistent per-OID validation; Study: classify by OID mutation type.

### `d6b2f8e76e6efaaa78e00bf8073b02e51c2e6960`
Purpose/Role: repeated organization short-value seed; Symbols: many O AVAs with two-byte values and one mutated token; Dependencies: repetitive simple AVA handling; Risks: duplicate attr accumulation behavior; Study: dedup/canonicalization of repeated O values.

### `d7f3f566c43178da8cf87a201d5393e6a5ff021e`
Purpose/Role: locality punctuation seed; Symbols: `\<>]]]`; Dependencies: escape parser; Risks: bracket-heavy edge; Study: output quoting.

### `d9882d369980d1377e84bb7d1299df61c382bd93`
Purpose/Role: long `name/locality` tag-variant seed; Symbols: many `16` tag AVAs with malformed inserted OID fragments; Dependencies: string decoder and resync logic; Risks: parser desync mid-AVA; Study: first malformed insertion offset.

### `da3323028517d04a54c9ce1f36c7d48241e36173`
Purpose/Role: repeated short organization seed; Symbols: OID `2.5.4.10` with values `bh`, ` >`, `" >`, then corrupted tail; Dependencies: short string parsing; Risks: quote/space handling; Study: compare normalization across variants.

### `db07e292d6a6141ce70a4448647dc3dbf23d608d`
Purpose/Role: truncated OU seed; Symbols: OU with broken `13` length and trailing zeros; Dependencies: length decoder; Risks: short read in terminal AVA; Study: end-of-buffer checks.

### `dd3f00c294d54d48a385956e7906a050437e3b9d`
Purpose/Role: tiny empty-structure seed; Symbols: three `1 02 30 00` units; Dependencies: nested empty seq handling; Risks: empty AVA acceptance; Study: structural validity rejection.

### `ddda2995bd6b3ea261028da59df1d4054a030da3`
Purpose/Role: triple malformed UTF16 `name` seed; Symbols: values with non-ASCII two-byte units (`�`, `�'`, `�*`); Dependencies: BMPString decoder; Risks: invalid code unit processing; Study: strict UTF validation.

### `e024479d407dea23e1c509a35caad5d3d004ac3a`
Purpose/Role: heavily corrupted multilingual O seed; Symbols: two malformed O AVAs with embedded binary and Greek tail; Dependencies: long value decoder; Risks: deep parser confusion from invalid lengths; Study: isolate first impossible length.

### `e1d0431e9bdae13eb55b94b5469cd533319233d9`
Purpose/Role: large repetitive stress seed family; Symbols: template repetition with corruptions/truncation; Dependencies: parser throughput + fault tolerance; Risks: DoS and hidden offset bugs; Study: cluster with other family members to avoid redundant effort.

### `e3c82b2b65230f280544cc1756a787f357aa4632`
Purpose/Role: medium repeated country/name seed; Symbols: starts with corrupted OID then repeated country-like AVAs with `##t` patterns; Dependencies: OID + country validator; Risks: malformed first AVA affecting subsequent parse; Study: first-error isolation.

### `e7753d1897cc8fc32805385c445beeb5fd354a54`
Purpose/Role: long numeric/OID repetitive seed; Symbols: repeated small OIDs with occasional corruption and long loops; Dependencies: compact decode loops; Risks: performance + index arithmetic issues; Study: guard total AVA count.

### `e8473e1ca2a102e8287bbb483878845142380fd5`
Purpose/Role: repeated `2.5.4.20` + country mix seed; Symbols: recurring malformed mix of OIDs/tags and one truncation at tail; Dependencies: attribute dispatch; Risks: attribute confusion from similar OID prefixes; Study: OID dispatch strictness.

### `e9292a9736ab79e7dc43961406c708a8384d9a14`
Purpose/Role: locality quote seed; Symbols: `>">"""`; Dependencies: printable escaping; Risks: repeated quote handling; Study: deterministic canonicalization.

### `ea0695107bc61adc0cc9eefd57ea25c316abf729`
Purpose/Role: country-value type mutation seed; Symbols: country OID with multiple tags (`13/0A/16`) and short values including NUL; Dependencies: country type/length checks; Risks: type confusion and embedded NUL; Study: strict country schema.

### `eab95a09c358822a477393b6155c3acdbd0fe297`
Purpose/Role: extremely long repeated locality/name seed; Symbols: huge repeated blocks with occasional corrupted OIDs and altered values (`##<#`, `��0h`); Dependencies: repeated AVA path; Risks: parser desync and high runtime; Study: block-level dedup + minimal crash extraction.

### `ede4ea0b038b252c58fb104993c8436847a87b70`
Purpose/Role: short repeated malformed UTF16 `name` seed; Symbols: two AVAs with `1E` odd markers; Dependencies: BMPString parser; Risks: odd/incomplete wide-string units; Study: reject consistently.

### `f21ff6d2865cf6330d6989298e7358c9326ac834`
Purpose/Role: repetitive empty-structure seed; Symbols: many `1 02 30 00` blocks with truncated end; Dependencies: structural parser; Risks: tail truncation after many valid mini-blocks; Study: end-condition reliability.

### `f3733a3651c8ed287c0ce106c8399bcba75dd432`
Purpose/Role: OU punctuation seed; Symbols: `,,++++`; Dependencies: printable parser; Risks: separator-heavy tiny input; Study: escape rules.

### `f40297c91981e508825e27da4b3ef7beb2dcf39f`
Purpose/Role: organization punctuation seed variant; Symbols: mix of `B\8\...`; Dependencies: printable handling; Risks: backslash normalization; Study: compare with `2e183...`.

### `f7bbfaa13640e4f292365912ce4c344ffe309cad`
Purpose/Role: giant malformed locality/name seed with many OID flips; Symbols: long repetitive AVA blocks, random insertions, and huge tail noise; Dependencies: full parser robustness/perf; Risks: high complexity + latent memory safety issues; Study: prioritize for sanitizer + timeout tuning.

### `f7dfd1ff1b41ed360178950fd81a30241b2bf830`
Purpose/Role: flat long minimal seed; Symbols: many `1\0` entries then abrupt malformed terminator; Dependencies: simple container parser; Risks: huge count with little content; Study: iteration cap effectiveness.

### `f99d53742da024999a18b70a3ea43ccd0c199ba8`
Purpose/Role: tiny `name` value seed; Symbols: `;;;;`; Dependencies: short printable path; Risks: degenerate repeated delimiter input; Study: canonicalization.

### `fa6a53a99b3714ab4cf0a6efabe6a6542c821332`
Purpose/Role: repeated organization short-value seed; Symbols: many O AVAs `0!` plus one variant `0V`/`0'`; Dependencies: repeated simple AVA decode; Risks: repeated attr handling and ordering; Study: duplicate O handling.

### `fb1c3f7abe563a400e7e933096c303137c667722`
Purpose/Role: very long mixed malformed seed; Symbols: combines serial/name/locality/country-like AVAs with many tag/OID mutations and repeated sub-blocks; Dependencies: broad parser code paths; Risks: parser drift, complexity blowup, inconsistent errors; Study: partition into repeated motifs and minimize each.

### `fb2a917a0173e507e73e3844a3e401eac1db9bae`
Purpose/Role: minimal country malformed seed; Symbols: country value `0F 00`; Dependencies: country validator; Risks: control char in fixed-length country; Study: reject non-printable country chars.

### `fc8ce301cf4b04035d886dce2228c2b156c666a6`
Purpose/Role: OU punctuation seed; Symbols: `,>+S>>`; Dependencies: printable parser; Risks: mixed delimiter/token edge case; Study: ensure safe parsing and stable escaped output.

