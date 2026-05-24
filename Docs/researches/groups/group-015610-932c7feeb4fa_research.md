### `ibm82n01.xml`
- **Purpose:** Negative XML conformance case for `NotationDecl` (XML production P82): missing required whitespace after `<!NOTATION`.
- **Important symbols/config:** Uses malformed `<!NOTATIONJPGformat SYSTEM "JPGFormat">`; also defines unparsed entity `aImage` with `NDATA JPGformat`.
- **Dependencies:** XML parser must process internal DTD subset, notation declarations, and unparsed entity rules.
- **Integration role:** Ensures `QXmlStream` rejects glued tokenization of declaration keyword + name.
- **Risks:** Lenient parsers may tokenize this as recoverable and incorrectly accept document.
- **Study notes:** Compare with canonical form `<!NOTATION JPGformat SYSTEM "JPGFormat">` to verify exact whitespace requirement.

### `ibm82n02.xml`
- **Purpose:** Negative case where `NotationDecl` omits the notation name.
- **Important symbols/config:** Malformed `<!NOTATION PUBLIC "-//JPG//DTD//JPGFormat">` (has external identifier form but no `Name`).
- **Dependencies:** DTD grammar enforcement for `Name` placement before `ExternalID/PublicID`.
- **Integration role:** Confirms parser rejects declarations that skip required `Name` token.
- **Risks:** If accepted, downstream entity/notation mapping can become inconsistent.
- **Study notes:** Useful for checking parser error location near `PUBLIC` keyword.

### `ibm82n03.xml`
- **Purpose:** Negative case where `NotationDecl` has name but lacks `ExternalID|PublicID`.
- **Important symbols/config:** `<!NOTATION JPGformat >` is syntactically incomplete; later `NDATA JPGformat` references it.
- **Dependencies:** DTD validation of notation declaration right-hand side.
- **Integration role:** Verifies parser requires identifier payload after notation name.
- **Risks:** Parser may incorrectly treat bare notation name as declared.
- **Study notes:** Good boundary test for optional trailing whitespace vs missing required branch.

### `ibm82n04.xml`
- **Purpose:** Negative case for token order in `NotationDecl`.
- **Important symbols/config:** `<!NOTATION SYSTEM "JPGFormat" JPGformat >` places `SYSTEM` clause before notation `Name`.
- **Dependencies:** Strict declaration ordering per XML grammar.
- **Integration role:** Ensures parser does not accept reordered declaration components.
- **Risks:** Accepting reordered syntax weakens standards conformance and portability.
- **Study notes:** Distinguish grammar-order errors from missing-token errors when classifying failures.

### `ibm82n05.xml`
- **Purpose:** Negative case for incorrect keyword casing.
- **Important symbols/config:** Uses `<!notation ...>` instead of uppercase `<!NOTATION ...>`.
- **Dependencies:** XML markup declarations are case-sensitive.
- **Integration role:** Confirms lexer/parser enforces exact declaration keyword case.
- **Risks:** Case-insensitive handling would diverge from XML spec behavior.
- **Study notes:** Useful regression guard if tokenizer changes around ASCII case folding.

### `ibm82n06.xml`
- **Purpose:** Negative case with missing `>` terminator in `NotationDecl`.
- **Important symbols/config:** `<!NOTATION JPGformat PUBLIC "..."`
  runs into next declaration without closure.
- **Dependencies:** DTD declaration boundary detection and error recovery behavior.
- **Integration role:** Tests parser’s handling of unterminated declarations in internal subset.
- **Risks:** Unterminated declaration can cascade into misleading secondary errors.
- **Study notes:** Track whether parser reports primary error at missing bracket or at next token.

### `ibm82n07.xml`
- **Purpose:** Negative case for wrong opening sequence of declaration.
- **Important symbols/config:** Starts with `<NOTATION ...>` instead of `<!NOTATION ...>`.
- **Dependencies:** Lexer differentiation between markup declarations and normal tags.
- **Integration role:** Ensures parser rejects declaration-like syntax lacking `!`.
- **Risks:** Misclassification could treat DTD text as element markup and desynchronize parse state.
- **Study notes:** Also useful to observe handling of extra trailing blank lines after document element.

### `ibm82n08.xml`
- **Purpose:** Negative case for wrong closing sequence in `NotationDecl`.
- **Important symbols/config:** `<!NOTATION JPGformat SYSTEM "JPGFormat"!>` uses `!>` instead of `>`.
- **Dependencies:** Exact declaration terminator parsing in internal subset.
- **Integration role:** Confirms parser flags malformed terminator even when preceding tokens are valid.
- **Risks:** Over-tolerant terminator parsing can hide malformed DTD input.
- **Study notes:** Good test for single-character lookahead correctness at declaration end.
