### `ibm04n01.xml` (`!`)
- **Purpose:** Negative well-formedness case: element/type name contains illegal `!`.
- **Important symbols/config:** `<!DOCTYPE IllegalNameChar! ...>`, `<!ELEMENT IllegalNameChar! EMPTY>`, `<IllegalNameChar!/>`.
- **Dependencies:** XML parser name-token validation (doctype name, element decl name, start-tag name).
- **Integration role:** Ensures qxmlstream test harness marks this IBM `not-wf/P04` case as rejected.
- **Risks/study notes:** `!` is also markup syntax (`<!...`), so tokenizer/parser boundary handling is stressed.

### `ibm04n02.xml` (`(`)
- **Purpose:** Reject `(` in XML name positions.
- **Important symbols/config:** `IllegalNameChar(` used in DOCTYPE, ELEMENT decl, and instance element.
- **Dependencies:** Name scanner + DTD grammar parser.
- **Integration role:** Confirms parser does not accept grouping punctuation as name chars.
- **Risks/study notes:** `(` is meaningful in DTD content models; weak parsers may misclassify context.

### `ibm04n03.xml` (`)`)
- **Purpose:** Reject `)` in names.
- **Important symbols/config:** `IllegalNameChar)` appears consistently across DTD and element tag.
- **Dependencies:** Same lexical name validation path.
- **Integration role:** Companion to `(` test for balanced-group punctuation misuse.
- **Risks/study notes:** Can trigger cascading DTD parse errors if first failure is not reported cleanly.

### `ibm04n04.xml` (`+`)
- **Purpose:** Reject `+` in element/type names.
- **Important symbols/config:** `IllegalNameChar+` in DOCTYPE/ELEMENT/tag.
- **Dependencies:** DTD parser and QName/name validation.
- **Integration role:** Guards against accepting regex-like quantifier chars in names.
- **Risks/study notes:** `+` is a DTD occurrence indicator; parser must keep grammar tokens separate from name tokens.

### `ibm04n05.xml` (`,`)
- **Purpose:** Reject `,` in names.
- **Important symbols/config:** `IllegalNameChar,` in all key name sites.
- **Dependencies:** DTD sequence-operator parsing and name tokenization.
- **Integration role:** Ensures separators are not accepted as identifier chars.
- **Risks/study notes:** `,` is a DTD sequence separator; malformed-name diagnostics may be offset.

### `ibm04n06.xml` (`/`)
- **Purpose:** Reject `/` in names.
- **Important symbols/config:** `IllegalNameChar/` and `<IllegalNameChar//>`.
- **Dependencies:** Tag parser (empty-element slash handling) + name scanner.
- **Integration role:** Verifies parser does not reinterpret invalid name slash as structural slash.
- **Risks/study notes:** High ambiguity with empty-element/end-tag syntax; good for error recovery behavior checks.

### `ibm04n07.xml` (`;`)
- **Purpose:** Reject `;` in names.
- **Important symbols/config:** `IllegalNameChar;` in DTD and instance.
- **Dependencies:** Name validation + entity syntax tokenizer.
- **Integration role:** Confirms entity-reference terminator char is disallowed in names.
- **Risks/study notes:** Could be mishandled if lexer confuses with entity parsing state.

### `ibm04n08.xml` (`<`)
- **Purpose:** Reject `<` in names.
- **Important symbols/config:** `IllegalNameChar<` in declarations and tag.
- **Dependencies:** Core markup delimiter handling.
- **Integration role:** Ensures parser treats `<` strictly as markup opener, never name data.
- **Risks/study notes:** Usually causes immediate structural break; useful for earliest-failure location checks.

### `ibm04n09.xml` (`=`)
- **Purpose:** Reject `=` in names.
- **Important symbols/config:** `IllegalNameChar=` across DOCTYPE/ELEMENT/tag.
- **Dependencies:** Name validation and attribute-assignment token handling.
- **Integration role:** Prevents accidental acceptance of assignment punctuation in identifiers.
- **Risks/study notes:** May expose lexer bugs where attribute grammar leaks into name scanning.

### `ibm04n10.xml` (`?`)
- **Purpose:** Reject `?` in names.
- **Important symbols/config:** `IllegalNameChar?` in all three contexts.
- **Dependencies:** PI delimiter parsing (`<? ... ?>`) and name rules.
- **Integration role:** Confirms question-mark punctuation is not accepted as element/type name char.
- **Risks/study notes:** Potential confusion with processing-instruction syntax if tokenizer is loose.

### `ibm04n11.xml` (`[`)
- **Purpose:** Reject `[` in names.
- **Important symbols/config:** `IllegalNameChar[` in DOCTYPE/ELEMENT/tag.
- **Dependencies:** DTD internal subset bracket parsing + name scanner.
- **Integration role:** Checks delimiter chars for subsets/sections are blocked from names.
- **Risks/study notes:** Bracket state-machine errors can produce misleading downstream diagnostics.

### `ibm04n12.xml` (`\`)
- **Purpose:** Reject backslash in names.
- **Important symbols/config:** `IllegalNameChar\` and `<IllegalNameChar\/>`.
- **Dependencies:** Character-class validation for XML Name productions.
- **Integration role:** Validates parser does not apply non-XML escape assumptions.
- **Risks/study notes:** Backslash is not an XML escape character; implementations influenced by other grammars may mishandle it.

### `ibm04n13.xml` (`]`)
- **Purpose:** Reject `]` in names.
- **Important symbols/config:** `IllegalNameChar]` in DTD and element tag.
- **Dependencies:** DTD section closing token handling.
- **Integration role:** Companion to `[` case; verifies close-delimiter isn’t accepted as name char.
- **Risks/study notes:** Can interact badly with `]]>` detection logic in fragile tokenizers.

### `ibm04n14.xml` (`^`)
- **Purpose:** Reject `^` in names.
- **Important symbols/config:** `IllegalNameChar^` used consistently.
- **Dependencies:** ASCII punctuation classification in name scanner.
- **Integration role:** Broadens negative coverage for non-name punctuation.
- **Risks/study notes:** Simple char-class bug detector; catches permissive parsers.

### `ibm04n15.xml` (<code>`</code>)
- **Purpose:** Reject grave accent in names.
- **Important symbols/config:** `IllegalNameChar\`` in DOCTYPE/ELEMENT/tag.
- **Dependencies:** Same name-char classifier path.
- **Integration role:** Another punctuation boundary case in IBM negative suite.
- **Risks/study notes:** Useful for spotting locale/encoding-influenced classification mistakes.

### `ibm04n16.xml` (`{`)
- **Purpose:** Reject `{` in names.
- **Important symbols/config:** `IllegalNameChar{` in all name positions.
- **Dependencies:** Name validation logic.
- **Integration role:** Ensures brace punctuation is consistently disallowed.
- **Risks/study notes:** Helps detect parsers that borrow identifier rules from programming languages.

### `ibm04n17.xml` (`|`)
- **Purpose:** Reject `|` in names.
- **Important symbols/config:** `IllegalNameChar|` across DTD/instance.
- **Dependencies:** DTD choice-operator parsing and name scanning.
- **Integration role:** Confirms operator symbols are not consumed as name chars.
- **Risks/study notes:** `|` is meaningful in DTD content models; context-sensitive lexer correctness is key.

### `ibm04n18.xml` (`}`)
- **Purpose:** Reject `}` in names.
- **Important symbols/config:** `IllegalNameChar}` appears in declaration and tag names.
- **Dependencies:** Name-char classifier.
- **Integration role:** Completes punctuation-focused negative set for this `P04` subset.
- **Risks/study notes:** Good regression guard for overly broad “printable ASCII allowed” bugs.
