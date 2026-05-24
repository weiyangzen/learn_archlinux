### `ibm85n01.xml`
- Purpose/symbols: Negative XML 1.0 `P85` (`PITarget`) fixture; PI target begins with illegal `#x0d7` inside internal subset (`animal` DTD + `<animal/>`).
- Dependencies/integration/risks/study: Consumed by Qt `qxmlstream` XML-Test-Suite ingestion; must fail as not-well-formed. Watch Unicode name-class/UTF-decoding regressions; diagnostics should match sibling `ibm85n*` behavior.

### `ibm85n02.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0f7`.
- Dependencies/integration/risks/study: Same harness role; enforce fatal not-wf rejection and consistent error reporting across the set.

### `ibm85n03.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x132`.
- Dependencies/integration/risks/study: Same as above; validates name-start classification boundary handling.

### `ibm85n04.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x133`.
- Dependencies/integration/risks/study: Same as above; catches permissive parser acceptance regressions.

### `ibm85n05.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x13f`.
- Dependencies/integration/risks/study: Same harness and expected fatal parse failure.

### `ibm85n06.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x140`.
- Dependencies/integration/risks/study: Same role; verify Unicode table exactness.

### `ibm85n07.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x149`.
- Dependencies/integration/risks/study: Same role; confirms no script-specific carve-outs.

### `ibm85n08.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x17f`.
- Dependencies/integration/risks/study: Same role; must error before normal element parsing.

### `ibm85n09.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1c4`.
- Dependencies/integration/risks/study: Same role; checks tokenizer/name validator coupling.

### `ibm85n10.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1cc`.
- Dependencies/integration/risks/study: Same role; expected deterministic fatal error.

### `ibm85n100.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0bb6`.
- Dependencies/integration/risks/study: Same role; validates Indic-range exclusion handling.

### `ibm85n101.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0bba`.
- Dependencies/integration/risks/study: Same role; protects against overbroad NameStart sets.

### `ibm85n102.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0c0d`.
- Dependencies/integration/risks/study: Same role; ensures table-driven checks remain strict.

### `ibm85n103.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0c11`.
- Dependencies/integration/risks/study: Same role; verifies stable not-wf classification.

### `ibm85n104.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0c29`.
- Dependencies/integration/risks/study: Same role; catches normalization/decoder edge bugs.

### `ibm85n105.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0c34`.
- Dependencies/integration/risks/study: Same role; expected consistent error location near PI target.

### `ibm85n106.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0c5f`.
- Dependencies/integration/risks/study: Same role; validates non-letter rejection path.

### `ibm85n107.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0c62`.
- Dependencies/integration/risks/study: Same role; guards against permissive fallback logic.

### `ibm85n108.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0c8d`.
- Dependencies/integration/risks/study: Same role; parser must reject during PI tokenization.

### `ibm85n109.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0c91`.
- Dependencies/integration/risks/study: Same role; consistent with sibling not-wf outcomes.

### `ibm85n11.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1f1`.
- Dependencies/integration/risks/study: Same role; prevents accidental acceptance of excluded Latin-extended points.

### `ibm85n110.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0ca9`.
- Dependencies/integration/risks/study: Same role; checks Kannada-range exclusions.

### `ibm85n111.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0cb4`.
- Dependencies/integration/risks/study: Same role; strict lexical validation expected.

### `ibm85n112.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0cba`.
- Dependencies/integration/risks/study: Same role; ensures no compatibility shortcut accepts it.

### `ibm85n113.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0cdf`.
- Dependencies/integration/risks/study: Same role; verifies exclusion stays enforced.

### `ibm85n114.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0ce2`.
- Dependencies/integration/risks/study: Same role; guards table updates.

### `ibm85n115.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0d0d`.
- Dependencies/integration/risks/study: Same role; tests Malayalam-related disallowed start.

### `ibm85n116.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0d11`.
- Dependencies/integration/risks/study: Same role; must fail before reading `<animal/>`.

### `ibm85n117.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0d29`.
- Dependencies/integration/risks/study: Same role; validates exact NameStart boundary checks.

### `ibm85n118.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0d3a`.
- Dependencies/integration/risks/study: Same role; expected fatal parse error.

### `ibm85n119.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0d62`.
- Dependencies/integration/risks/study: Same role; catches decoder/classifier mismatch.

### `ibm85n12.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1f3`.
- Dependencies/integration/risks/study: Same role; verifies exclusion remains intentional.

### `ibm85n120.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0e2f`.
- Dependencies/integration/risks/study: Same role; ensures Thai block disallowed point handling.

### `ibm85n121.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0e31`.
- Dependencies/integration/risks/study: Same role; not-wf must be deterministic.

### `ibm85n122.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0e34`.
- Dependencies/integration/risks/study: Same role; checks combining-mark exclusion.

### `ibm85n123.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0e46`.
- Dependencies/integration/risks/study: Same role; confirms name-start and name-char distinction.

### `ibm85n124.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0e83`.
- Dependencies/integration/risks/study: Same role; verifies Lao-range exclusions.

### `ibm85n125.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0e85`.
- Dependencies/integration/risks/study: Same role; catches overinclusive ranges.

### `ibm85n126.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0e89`.
- Dependencies/integration/risks/study: Same role; parser should fail at PI token start.

### `ibm85n127.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0e8b`.
- Dependencies/integration/risks/study: Same role; ensures no locale/script exceptions.

### `ibm85n128.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0e8e`.
- Dependencies/integration/risks/study: Same role; consistent with sibling failures.

### `ibm85n129.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0e98`.
- Dependencies/integration/risks/study: Same role; checks PI-target lexing path.

### `ibm85n13.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1f6`.
- Dependencies/integration/risks/study: Same role; invalid start must remain rejected.

### `ibm85n130.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0ea0`.
- Dependencies/integration/risks/study: Same role; validates disallowed Lao point handling.

### `ibm85n131.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0ea4`.
- Dependencies/integration/risks/study: Same role; guards against regex/range mistakes.

### `ibm85n132.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0ea6`.
- Dependencies/integration/risks/study: Same role; strict not-wf expected.

### `ibm85n133.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0ea8`.
- Dependencies/integration/risks/study: Same role; tests exclusion persistence.

### `ibm85n134.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0eac`.
- Dependencies/integration/risks/study: Same role; should never parse PI target as valid.

### `ibm85n135.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0eaf`.
- Dependencies/integration/risks/study: Same role; catches permissive Unicode category mapping.

### `ibm85n136.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0eb1`.
- Dependencies/integration/risks/study: Same role; verify clear error site near PI token.

### `ibm85n137.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0eb4`.
- Dependencies/integration/risks/study: Same role; expected fatal not-wf.

### `ibm85n138.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0ebe`.
- Dependencies/integration/risks/study: Same role; validates combining sign exclusion.

### `ibm85n139.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0ec5`.
- Dependencies/integration/risks/study: Same role; no acceptance via normalization.

### `ibm85n14.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1f9`.
- Dependencies/integration/risks/study: Same role; expected same error class as peers.

### `ibm85n140.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0f48`.
- Dependencies/integration/risks/study: Same role; verifies Tibetan exclusion points.

### `ibm85n141.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0f6a`.
- Dependencies/integration/risks/study: Same role; checks parser rejects symbol-like codepoint.

### `ibm85n142.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x10c6`.
- Dependencies/integration/risks/study: Same role; validates Georgian-range boundary.

### `ibm85n143.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x10f7`.
- Dependencies/integration/risks/study: Same role; catches outdated character tables.

### `ibm85n144.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1101`.
- Dependencies/integration/risks/study: Same role; checks Hangul Jamo exclusion.

### `ibm85n145.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1104`.
- Dependencies/integration/risks/study: Same role; lexical validation must fail immediately.

### `ibm85n146.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1108`.
- Dependencies/integration/risks/study: Same role; protects against overexpanded start ranges.

### `ibm85n147.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x110a`.
- Dependencies/integration/risks/study: Same role; ensure deterministic parser error.

### `ibm85n148.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x110d`.
- Dependencies/integration/risks/study: Same role; consistent not-wf behavior required.

### `ibm85n149.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x113b`.
- Dependencies/integration/risks/study: Same role; check name-start table edges.

### `ibm85n15.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1f9` (duplicate-codepoint coverage).
- Dependencies/integration/risks/study: Same role; duplicate case helps detect non-deterministic behavior.

### `ibm85n150.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x113f`.
- Dependencies/integration/risks/study: Same role; verifies excluded Hangul-related point.

### `ibm85n151.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1141`.
- Dependencies/integration/risks/study: Same role; fatal rejection expected.

### `ibm85n152.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x114d`.
- Dependencies/integration/risks/study: Same role; catches Unicode-range drift.

### `ibm85n153.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x114f`.
- Dependencies/integration/risks/study: Same role; strict PI-target start validation.

### `ibm85n154.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1151`.
- Dependencies/integration/risks/study: Same role; parser must not continue as valid.

### `ibm85n155.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1156`.
- Dependencies/integration/risks/study: Same role; confirms excluded code point remains rejected.

### `ibm85n156.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x115a`.
- Dependencies/integration/risks/study: Same role; stable fatal diagnostics expected.

### `ibm85n157.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1162`.
- Dependencies/integration/risks/study: Same role; checks no accidental allowance of vowels/marks.

### `ibm85n158.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1164`.
- Dependencies/integration/risks/study: Same role; catches overly permissive Unicode classes.

### `ibm85n159.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1166`.
- Dependencies/integration/risks/study: Same role; parser should emit not-wf.

### `ibm85n16.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x230`.
- Dependencies/integration/risks/study: Same role; verifies Latin Extended-B exclusions.

### `ibm85n160.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x116b`.
- Dependencies/integration/risks/study: Same role; no script-specific bypass.

### `ibm85n161.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x116f`.
- Dependencies/integration/risks/study: Same role; ensures deterministic tokenizer failure.

### `ibm85n162.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1174`.
- Dependencies/integration/risks/study: Same role; confirms name-start boundary enforcement.

### `ibm85n163.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x119f`.
- Dependencies/integration/risks/study: Same role; catches stale XML-name tables.

### `ibm85n164.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x11ac`.
- Dependencies/integration/risks/study: Same role; expected fatal parse error.

### `ibm85n165.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x11b6`.
- Dependencies/integration/risks/study: Same role; protects against broad Hangul acceptance.

### `ibm85n166.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x11b9`.
- Dependencies/integration/risks/study: Same role; rejects at PI target scan.

### `ibm85n167.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x11bb`.
- Dependencies/integration/risks/study: Same role; verifies exclusion consistency.

### `ibm85n168.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x11c3`.
- Dependencies/integration/risks/study: Same role; checks range-end handling.

### `ibm85n169.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x11f1`.
- Dependencies/integration/risks/study: Same role; ensures no fallback acceptance.

### `ibm85n17.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x2af`.
- Dependencies/integration/risks/study: Same role; validates IPA-extension exclusions.

### `ibm85n170.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x11fa`.
- Dependencies/integration/risks/study: Same role; must remain not-wf across parser refactors.

### `ibm85n171.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1e9c`.
- Dependencies/integration/risks/study: Same role; catches extended Latin edge cases.

### `ibm85n172.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1efa`.
- Dependencies/integration/risks/study: Same role; table correctness test.

### `ibm85n173.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1f16`.
- Dependencies/integration/risks/study: Same role; Greek extended exclusions.

### `ibm85n174.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1f1e`.
- Dependencies/integration/risks/study: Same role; consistent not-wf expected.

### `ibm85n175.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1f46`.
- Dependencies/integration/risks/study: Same role; validates strict PI target rule.

### `ibm85n176.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1f4f`.
- Dependencies/integration/risks/study: Same role; catches accidental char-class expansions.

### `ibm85n177.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1f58`.
- Dependencies/integration/risks/study: Same role; expected immediate lexical error.

### `ibm85n178.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1f5a`.
- Dependencies/integration/risks/study: Same role; no parser recovery into valid document.

### `ibm85n179.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1f5c`.
- Dependencies/integration/risks/study: Same role; compare location stability with peers.

### `ibm85n18.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x2cf`.
- Dependencies/integration/risks/study: Same role; ensures modifier-letter exclusions hold.

### `ibm85n180.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1f5e`.
- Dependencies/integration/risks/study: Same role; guards parser conformance.

### `ibm85n181.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1f7e`.
- Dependencies/integration/risks/study: Same role; check error kind consistency.

### `ibm85n182.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1fb5`.
- Dependencies/integration/risks/study: Same role; catches Greek diacritic-related edge points.

### `ibm85n183.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1fbd`.
- Dependencies/integration/risks/study: Same role; strict NameStart handling.

### `ibm85n184.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1fbf`.
- Dependencies/integration/risks/study: Same role; must remain excluded.

### `ibm85n185.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1fc5`.
- Dependencies/integration/risks/study: Same role; validates parser table fidelity.

### `ibm85n186.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1fcd`.
- Dependencies/integration/risks/study: Same role; not-wf rejection required.

### `ibm85n187.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1fd5`.
- Dependencies/integration/risks/study: Same role; compare with neighboring Greek tests.

### `ibm85n188.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1fdc`.
- Dependencies/integration/risks/study: Same role; catches name-table boundary errors.

### `ibm85n189.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1fed`.
- Dependencies/integration/risks/study: Same role; deterministic failure expected.

### `ibm85n19.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x387`.
- Dependencies/integration/risks/study: Same role; tests punctuation-like Greek point exclusion.

### `ibm85n190.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1ff5`.
- Dependencies/integration/risks/study: Same role; ensure no false positive parse.

### `ibm85n191.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x1ffd`.
- Dependencies/integration/risks/study: Same role; validates upper-edge exclusion.

### `ibm85n192.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x2127`.
- Dependencies/integration/risks/study: Same role; symbol-block exclusions enforced.

### `ibm85n193.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x212f`.
- Dependencies/integration/risks/study: Same role; catches category-based overacceptance.

### `ibm85n194.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x2183`.
- Dependencies/integration/risks/study: Same role; verifies roman numeral/symbol exclusions.

### `ibm85n195.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x3095`.
- Dependencies/integration/risks/study: Same role; CJK kana edge-point rejection.

### `ibm85n196.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x30fb`.
- Dependencies/integration/risks/study: Same role; punctuation-like kana code point excluded.

### `ibm85n197.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x312d`.
- Dependencies/integration/risks/study: Same role; tests Bopomofo-range exclusion.

### `ibm85n198.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#xd7a4`.
- Dependencies/integration/risks/study: Same role; upper BMP boundary stress for classifier/decoder correctness.

### `ibm85n20.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x38b`.
- Dependencies/integration/risks/study: Same role; verifies Greek block excluded point.

### `ibm85n21.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x3a2`.
- Dependencies/integration/risks/study: Same role; checks reserved-gap handling.

### `ibm85n22.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x3cf`.
- Dependencies/integration/risks/study: Same role; must trigger fatal tokenization error.

### `ibm85n23.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x3d7`.
- Dependencies/integration/risks/study: Same role; validates exclusion despite letter-like appearance.

### `ibm85n24.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x3dd`.
- Dependencies/integration/risks/study: Same role; range precision check.

### `ibm85n25.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x3e1`.
- Dependencies/integration/risks/study: Same role; catches stale XML 1.0 tables.

### `ibm85n26.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x3f4`.
- Dependencies/integration/risks/study: Same role; verify strict NameStart semantics.

### `ibm85n27.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x40d`.
- Dependencies/integration/risks/study: Same role; Cyrillic boundary regression test.

### `ibm85n28.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x450`.
- Dependencies/integration/risks/study: Same role; parser must reject consistently.

### `ibm85n29.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x45d`.
- Dependencies/integration/risks/study: Same role; checks excluded Cyrillic point.

### `ibm85n30.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x482`.
- Dependencies/integration/risks/study: Same role; symbol/letter boundary validation.

### `ibm85n31.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x4c5`.
- Dependencies/integration/risks/study: Same role; ensures hole in range is rejected.

### `ibm85n32.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x4c6`.
- Dependencies/integration/risks/study: Same role; adjacent-point exclusion check.

### `ibm85n33.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x4c9`.
- Dependencies/integration/risks/study: Same role; catches widened range bugs.

### `ibm85n34.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x4ec`.
- Dependencies/integration/risks/study: Same role; strict conformance guard.

### `ibm85n35.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x4ed`.
- Dependencies/integration/risks/study: Same role; reject before element parse.

### `ibm85n36.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x4f6`.
- Dependencies/integration/risks/study: Same role; checks Cyrillic extension edge.

### `ibm85n37.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x4fa`.
- Dependencies/integration/risks/study: Same role; not-wf expected.

### `ibm85n38.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x557`.
- Dependencies/integration/risks/study: Same role; Armenian-range exclusion test.

### `ibm85n39.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x558`.
- Dependencies/integration/risks/study: Same role; catches off-by-one in ranges.

### `ibm85n40.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x587`.
- Dependencies/integration/risks/study: Same role; ensures excluded Armenian ligature-like point.

### `ibm85n41.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x5eb`.
- Dependencies/integration/risks/study: Same role; Hebrew block boundary test.

### `ibm85n42.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x5f3`.
- Dependencies/integration/risks/study: Same role; punctuation mark excluded from NameStart.

### `ibm85n43.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x620`.
- Dependencies/integration/risks/study: Same role; Arabic-range disallowed point check.

### `ibm85n44.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x63b`.
- Dependencies/integration/risks/study: Same role; verifies reserved-gap handling.

### `ibm85n45.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x64b`.
- Dependencies/integration/risks/study: Same role; combining mark not valid as start.

### `ibm85n46.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x6b8`.
- Dependencies/integration/risks/study: Same role; checks Arabic extended exclusions.

### `ibm85n47.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x6bf`.
- Dependencies/integration/risks/study: Same role; strict name-start filter.

### `ibm85n48.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x6cf`.
- Dependencies/integration/risks/study: Same role; must produce fatal not-wf.

### `ibm85n49.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x6d4`.
- Dependencies/integration/risks/study: Same role; punctuation-style point exclusion.

### `ibm85n50.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x6d6`.
- Dependencies/integration/risks/study: Same role; combining sign start should fail.

### `ibm85n51.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x6e7`.
- Dependencies/integration/risks/study: Same role; ensures classifier disallows this start.

### `ibm85n52.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x093a`.
- Dependencies/integration/risks/study: Same role; Devanagari combining-mark exclusion.

### `ibm85n53.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x093e`.
- Dependencies/integration/risks/study: Same role; vowel sign cannot start PI target.

### `ibm85n54.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0962`.
- Dependencies/integration/risks/study: Same role; diacritic-like start rejection.

### `ibm85n55.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x098d`.
- Dependencies/integration/risks/study: Same role; Bengali-range exclusion check.

### `ibm85n56.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0991`.
- Dependencies/integration/risks/study: Same role; hole-in-range test.

### `ibm85n57.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0992`.
- Dependencies/integration/risks/study: Same role; ensure adjacent exclusions remain rejected.

### `ibm85n58.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x09a9`.
- Dependencies/integration/risks/study: Same role; catches overinclusive Bengali range.

### `ibm85n59.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x09b1`.
- Dependencies/integration/risks/study: Same role; strict lexical check.

### `ibm85n60.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x09b5`.
- Dependencies/integration/risks/study: Same role; not-wf expected.

### `ibm85n61.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x09ba`.
- Dependencies/integration/risks/study: Same role; validates excluded point remains invalid.

### `ibm85n62.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x09de`.
- Dependencies/integration/risks/study: Same role; boundary precision test.

### `ibm85n63.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x09e2`.
- Dependencies/integration/risks/study: Same role; mark-like start rejection path.

### `ibm85n64.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x09f2`.
- Dependencies/integration/risks/study: Same role; symbol point excluded from NameStart.

### `ibm85n65.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0a0b`.
- Dependencies/integration/risks/study: Same role; Gurmukhi-range exclusion check.

### `ibm85n66.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0a11`.
- Dependencies/integration/risks/study: Same role; expected fatal parser error.

### `ibm85n67.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0a29`.
- Dependencies/integration/risks/study: Same role; catches start-range holes.

### `ibm85n68.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0a31`.
- Dependencies/integration/risks/study: Same role; strict conformance safeguard.

### `ibm85n69.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0a34`.
- Dependencies/integration/risks/study: Same role; no fallback acceptance.

### `ibm85n70.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0a37`.
- Dependencies/integration/risks/study: Same role; lexical validation remains strict.

### `ibm85n71.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0a3a`.
- Dependencies/integration/risks/study: Same role; deterministic failure expected.

### `ibm85n72.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0a5d`.
- Dependencies/integration/risks/study: Same role; excludes script-specific exceptional point.

### `ibm85n73.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0a70`.
- Dependencies/integration/risks/study: Same role; punctuation/mark exclusion in start position.

### `ibm85n74.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0a75`.
- Dependencies/integration/risks/study: Same role; catches table changes over XML versions.

### `ibm85n75.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0a84`.
- Dependencies/integration/risks/study: Same role; Gujarati boundary rejection.

### `ibm85n76.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0abc`.
- Dependencies/integration/risks/study: Same role; combining mark cannot be NameStart.

### `ibm85n77.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0a92`.
- Dependencies/integration/risks/study: Same role; validates excluded Gujarati point.

### `ibm85n78.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0aa9`.
- Dependencies/integration/risks/study: Same role; catches permissive classifier bugs.

### `ibm85n79.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0ab1`.
- Dependencies/integration/risks/study: Same role; expected fatal PI-target parse error.

### `ibm85n80.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0ab4`.
- Dependencies/integration/risks/study: Same role; strict rejection path.

### `ibm85n81.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0aba`.
- Dependencies/integration/risks/study: Same role; range-hole verification.

### `ibm85n82.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0b04`.
- Dependencies/integration/risks/study: Same role; Oriya range boundary test.

### `ibm85n83.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0b0d`.
- Dependencies/integration/risks/study: Same role; expected uniform failure semantics.

### `ibm85n84.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0b11`.
- Dependencies/integration/risks/study: Same role; no script-specific exceptions allowed.

### `ibm85n85.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0b29`.
- Dependencies/integration/risks/study: Same role; strict name-start table enforcement.

### `ibm85n86.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0b31`.
- Dependencies/integration/risks/study: Same role; catches off-by-one range bugs.

### `ibm85n87.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0b34`.
- Dependencies/integration/risks/study: Same role; fatal not-wf expected.

### `ibm85n88.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0b3a`.
- Dependencies/integration/risks/study: Same role; consistency with sibling diagnostics.

### `ibm85n89.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0b3e`.
- Dependencies/integration/risks/study: Same role; mark-like start should be rejected.

### `ibm85n90.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0b5e`.
- Dependencies/integration/risks/study: Same role; ensures stable exclusion handling.

### `ibm85n91.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0b62`.
- Dependencies/integration/risks/study: Same role; decoder/classifier integration check.

### `ibm85n92.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0b8b`.
- Dependencies/integration/risks/study: Same role; Tamil boundary gap test.

### `ibm85n93.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0b91`.
- Dependencies/integration/risks/study: Same role; validates hole exclusion.

### `ibm85n94.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0b98`.
- Dependencies/integration/risks/study: Same role; strict PI tokenization rejection.

### `ibm85n95.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0b9b`.
- Dependencies/integration/risks/study: Same role; no fallback to generic letter class.

### `ibm85n96.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0b9d`.
- Dependencies/integration/risks/study: Same role; must fail consistently.

### `ibm85n97.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0ba0`.
- Dependencies/integration/risks/study: Same role; catches broadened Tamil ranges.

### `ibm85n98.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0ba7`.
- Dependencies/integration/risks/study: Same role; enforce strict NameStart rules.

### `ibm85n99.xml`
- Purpose/symbols: Negative `P85` fixture; illegal PI-target start `#x0bab`.
- Dependencies/integration/risks/study: Same role; ensures final member of this subset still yields fatal not-wf.

**Set-level note (applies to all files above):** each file has identical structural config (`DOCTYPE animal`, `ELEMENT animal ANY`, one malformed PI in internal subset, `<animal/>`) and differs only by the illegal PI-target start code point; this isolates Unicode NameStart conformance in `qxmlstream` parser logic.
