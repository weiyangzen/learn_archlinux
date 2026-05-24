Context: these are expected-output fixtures for `eduni/xml-1.1` tests, consumed via `xml11.xml` (`rmt-*` cases) and `finalCatalog.xml` `OUTPUT=...`, then compared in Qt’s `tst_qxmlstream` baseline flow.

### [006.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/006.xml)
- Purpose: canonicalized output for `rmt-006`, testing nested external entity expansion across XML 1.1 versioned entities.
- Key symbols/config + dependencies/integration: `<?xml version="1.1"?>`, `&#10;` around `some text`; depends on `006.xml`, `006_1.ent`, `006_2.ent`; baseline target for qxmlstream comparison.
- Risks/study notes: regressions usually show up as wrong LF count/order or dropped whitespace at entity boundaries.

### [007.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/007.xml)
- Purpose: `rmt-007` vanilla XML 1.1 sanity case.
- Key symbols/config + dependencies/integration: output normalizes empty tag form to `<foo></foo>` with XML 1.1 declaration; tied to source `007.xml`.
- Risks/study notes: catches serializer/canonicalizer differences for empty-element representation.

### [010.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/010.xml)
- Purpose: `rmt-010` control-character handling case (`U+0080` in element content).
- Key symbols/config + dependencies/integration: literal non-ASCII control in text (`<foo></foo>`); source is XML 1.0 `iso-8859-1`, output is UTF-8 bytes.
- Risks/study notes: high risk area is encoding transcode + control-char policy drift between parser versions/modes.

### [012.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/012.xml)
- Purpose: `rmt-012` DEL (`U+007F`) in character data.
- Key symbols/config + dependencies/integration: minimal fixture `<foo></foo>`; paired with XML 1.0 source `012.xml`.
- Risks/study notes: useful for detecting sanitization layers that silently strip DEL.

### [015.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/015.xml)
- Purpose: `rmt-015` name-character coverage with long-s (`ſ`) in element name.
- Key symbols/config + dependencies/integration: `<?xml version="1.1"?><eggſ></eggſ>`; output from source `015.xml`.
- Risks/study notes: catches ASCII-only or outdated `NameStartChar`/`NameChar` scanners.

### [017.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/017.xml)
- Purpose: `rmt-017` supplementary-plane element name test.
- Key symbols/config + dependencies/integration: non-BMP tag name (`<𝀲></𝀲>`) with XML 1.1 declaration.
- Risks/study notes: validates UTF-16 surrogate-pair correctness in tokenizer/name parsing.

### [018.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/018.xml)
- Purpose: `rmt-018` boundary-ish high codepoint name test.
- Key symbols/config + dependencies/integration: element name `󯿿` (`U+EFFFF`) in XML 1.1 output.
- Risks/study notes: good for off-by-one range bugs in high-plane name validation.

### [022.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/022.xml)
- Purpose: `rmt-022` NEL (`U+0085`) handling in XML 1.0 document form.
- Key symbols/config + dependencies/integration: output preserves NEL literal (`<foo></foo>`), no XML 1.1 declaration.
- Risks/study notes: paired with `023` to study version-dependent end-of-line normalization behavior.

### [023.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/023.xml)
- Purpose: `rmt-023` NEL handling in XML 1.1 form.
- Key symbols/config + dependencies/integration: NEL normalized to `&#10;` in output with `version="1.1"`.
- Risks/study notes: regression signal is failure to normalize NEL to LF-equivalent in XML 1.1 processing path.

### [024.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/024.xml)
- Purpose: `rmt-024` line-separator (`U+2028`) behavior in XML 1.0 case.
- Key symbols/config + dependencies/integration: output keeps literal ` ` in content.
- Risks/study notes: pairs with `025` to expose XML-version branching in EOL normalization.

### [025.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/025.xml)
- Purpose: `rmt-025` line-separator handling in XML 1.1 case.
- Key symbols/config + dependencies/integration: output converts content to `&#10;` with XML 1.1 declaration.
- Risks/study notes: validates XML 1.1 newline canonicalization for LSEP-origin input.

### [026.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/026.xml)
- Purpose: `rmt-026` mixed CR+NEL handling in XML 1.0 form.
- Key symbols/config + dependencies/integration: output shows `&#10;` followed by literal NEL (`<foo>&#10;</foo>`).
- Risks/study notes: checks that CR normalization and NEL treatment are not conflated incorrectly.

### [027.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/027.xml)
- Purpose: `rmt-027` mixed CR+NEL in XML 1.1 form.
- Key symbols/config + dependencies/integration: output collapses to single LF form `&#10;`.
- Risks/study notes: sensitive to parser’s XML 1.1 EOL sequence normalization order.

### [028.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/028.xml)
- Purpose: `rmt-028` mixed CR+LSEP in XML 1.0 form.
- Key symbols/config + dependencies/integration: output keeps two units (`&#10;` + literal ` `), not merged.
- Risks/study notes: catches accidental over-collapsing of distinct line-end chars.

### [029.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/029.xml)
- Purpose: `rmt-029` mixed CR+LSEP in XML 1.1 form.
- Key symbols/config + dependencies/integration: output `&#10;&#10;` with XML 1.1 declaration.
- Risks/study notes: validates that both members of the pair normalize in XML 1.1 path.

### [030.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/030.xml)
- Purpose: `rmt-030` attribute normalization scenario for `NMTOKENS` with NEL in XML 1.0 form.
- Key symbols/config + dependencies/integration: `<foo bar="abcdef"></foo>`; source DTD declares `bar NMTOKENS`.
- Risks/study notes: key risk is confusing well-formedness output with DTD validity outcome.

### [031.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/031.xml)
- Purpose: `rmt-031` same `NMTOKENS` scenario as `030`, XML 1.1 form.
- Key symbols/config + dependencies/integration: output normalizes attribute whitespace to `bar="abc def"` with XML 1.1 declaration.
- Risks/study notes: validates attribute-value normalization pipeline under XML 1.1 rules.

### [032.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/032.xml)
- Purpose: `rmt-032` `NMTOKENS` with LSEP in XML 1.0 form.
- Key symbols/config + dependencies/integration: output preserves literal LSEP in attribute value (`abc def`).
- Risks/study notes: pair with `033` highlights version-specific attribute normalization differences.

### [033.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/033.xml)
- Purpose: `rmt-033` `NMTOKENS` with LSEP in XML 1.1 form.
- Key symbols/config + dependencies/integration: output normalizes to `bar="abc def"` and keeps XML 1.1 declaration.
- Risks/study notes: catches bugs where XML 1.1 EOL rules are applied in content but not attributes.

### [034.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/034.xml)
- Purpose: `rmt-034` CR-from-character-reference inside internal entity, used in `NMTOKENS` attribute (XML 1.0 form).
- Key symbols/config + dependencies/integration: output `bar="abc def"`; source uses `<!ENTITY val "abc&#x0d;def">`.
- Risks/study notes: verifies interaction of entity expansion + attribute token normalization.

### [035.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/035.xml)
- Purpose: `rmt-035` XML 1.1 counterpart to `034`.
- Key symbols/config + dependencies/integration: same normalized attribute result with explicit XML 1.1 declaration.
- Risks/study notes: ensures CR-from-charref handling is consistent across versions in this specific path.

### [036.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/036.xml)
- Purpose: `rmt-036` NEL-from-character-reference inside internal entity for `NMTOKENS` (XML 1.0 form).
- Key symbols/config + dependencies/integration: output keeps NEL in attribute value (`abcdef`).
- Risks/study notes: important for distinguishing literal-input EOL normalization from charref-derived characters.

### [037.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/037.xml)
- Purpose: `rmt-037` XML 1.1 counterpart to `036`.
- Key symbols/config + dependencies/integration: output serializes NEL as numeric reference `&#133;` in attribute.
- Risks/study notes: serializer policy for control-ish chars is version-sensitive; easy source of cross-implementation mismatch.

### [040.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/040.xml)
- Purpose: `rmt-040` C1 control (`U+008C`) literal in content (XML 1.0 source form).
- Key symbols/config + dependencies/integration: output stores literal `` (`<foo></foo>`).
- Risks/study notes: codec + legality handling may vary by XML edition support in parser backend.

### [043.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/043.xml)
- Purpose: `rmt-043` character reference to C0 control (form feed) in XML 1.1.
- Key symbols/config + dependencies/integration: canonicalized as decimal `&#12;` with XML 1.1 declaration.
- Risks/study notes: validates hex-to-decimal normalization and control-charref acceptance path.

### [044.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/044.xml)
- Purpose: `rmt-044` character reference to C1 control (`U+008C`) in XML 1.0 form.
- Key symbols/config + dependencies/integration: output emits literal char (`<foo></foo>`).
- Risks/study notes: checks serializer choice between literal emission vs escaping in XML 1.0-mode output.

### [045.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/045.xml)
- Purpose: `rmt-045` same C1-charref scenario as `044`, XML 1.1 form.
- Key symbols/config + dependencies/integration: output uses decimal charref `&#140;` with XML 1.1 declaration.
- Risks/study notes: pair (`044`/`045`) is a direct check for version-specific serialization policy.

### [046.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/046.xml)
- Purpose: `rmt-046` NEL in element-content whitespace context, XML 1.0 form.
- Key symbols/config + dependencies/integration: output keeps literal ``.
- Risks/study notes: checks whitespace classification behavior before/after DTD content-model handling.

### [047.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/047.xml)
- Purpose: `rmt-047` XML 1.1 counterpart to `046`.
- Key symbols/config + dependencies/integration: output normalizes to `&#10;` with XML 1.1 declaration.
- Risks/study notes: ensures element-content whitespace normalization applies to NEL in XML 1.1 mode.

### [048.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/048.xml)
- Purpose: `rmt-048` LSEP in element-content whitespace, XML 1.0 form.
- Key symbols/config + dependencies/integration: output keeps literal ` `.
- Risks/study notes: baseline for comparison with XML 1.1 normalization case (`049`).

### [049.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/049.xml)
- Purpose: `rmt-049` XML 1.1 counterpart to `048`.
- Key symbols/config + dependencies/integration: output normalizes to `&#10;`.
- Risks/study notes: catches missed LSEP-to-LF normalization in element-whitespace path.

### [050.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/050.xml)
- Purpose: `rmt-050` CR from character reference inside internal entity, used as element content.
- Key symbols/config + dependencies/integration: output preserves explicit CR as `&#13;`; source entity is `<!ENTITY e "&#x0d;">`.
- Risks/study notes: confirms charref-derived CR is not treated like raw input CR in EOL normalization.

### [051.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/051.xml)
- Purpose: `rmt-051` XML 1.1 counterpart to `050`.
- Key symbols/config + dependencies/integration: same `&#13;` output, plus XML 1.1 declaration.
- Risks/study notes: checks version-invariant behavior for this charref-to-content case.

### [052.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/052.xml)
- Purpose: `rmt-052` NEL from character reference inside entity, expanded into content (XML 1.0 form).
- Key symbols/config + dependencies/integration: output text is `abcdef`.
- Risks/study notes: key study point is charref-origin NEL surviving as character data instead of EOL-normalized LF.

### [053.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/053.xml)
- Purpose: `rmt-053` XML 1.1 counterpart to `052`.
- Key symbols/config + dependencies/integration: output serializes as `abc&#133;def` with XML 1.1 declaration.
- Risks/study notes: verifies escaping strategy for control-ish characters after entity expansion in XML 1.1 output.

### [054.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/eduni/xml-1.1/out/054.xml)
- Purpose: `rmt-054` form-feed charref in entity value, then entity use in content.
- Key symbols/config + dependencies/integration: output `<?xml version="1.1"?><foo>&#12;</foo>`; source defines `<!ENTITY e "&#x0c;">`.
- Risks/study notes: this case is explicitly spec-edge in source comments; good sentinel for parser/writer disagreements around entity replacement-text constraints.
