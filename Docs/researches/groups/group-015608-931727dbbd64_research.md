### `ibm81n01.xml`
- **Purpose:** Negative XML conformance case for production `EncName` (P81): encoding starts with `_`, which is invalid because first char must be a letter.
- **Important symbols/config:** `<?xml version="1.0" encoding="_UTF-8"?>`; minimal internal DTD (`root` element + optional `att`) and `<root/>`.
- **Dependencies:** XML parser must validate XML declaration tokenization/grammar before normal document processing.
- **Integration role:** In `xmlconf/ibm/not-wf/P81`, this should be rejected as **not well-formed** by Qt’s `QXmlStreamReader` test harness.
- **Risks:** Lenient parsers may accept common encoding aliases/patterns and miss strict grammar errors.
- **Study notes:** Confirms “invalid initial character in encoding name” branch.

### `ibm81n02.xml`
- **Purpose:** Negative P81 case where encoding starts with `-` (`"-UTF-8"`), invalid initial char.
- **Important symbols/config:** XML declaration `encoding="-UTF-8"`; same DTD/body scaffold as sibling tests.
- **Dependencies:** Strict `EncName` validation logic.
- **Integration role:** Regression guard that leading punctuation is rejected in encoding pseudo-attribute.
- **Risks:** If parser normalizes or strips leading punctuation, false pass could occur.
- **Study notes:** Same failure class as n01, different illegal starter.

### `ibm81n03.xml`
- **Purpose:** Negative P81 case with leading `.` in encoding (`".UTF-8"`), invalid first character.
- **Important symbols/config:** XML declaration’s `encoding` token is the test vector; rest is structural noise.
- **Dependencies:** XML declaration scanner and name-class checks.
- **Integration role:** Ensures parser does not treat `.` as valid start char for encoding names.
- **Risks:** Tokenizer bugs that apply “subsequent-char” rules to first char.
- **Study notes:** Distinguishes start-char rule from later-char rule.

### `ibm81n04.xml`
- **Purpose:** Negative P81 case where encoding begins with digit (`"8-UTF"`), invalid initial char.
- **Important symbols/config:** `encoding="8-UTF"`; standard internal subset + empty root element.
- **Dependencies:** XML `EncName` grammar enforcement.
- **Integration role:** Validates rejection of numeric-leading encoding names in conformance suite.
- **Risks:** Parsers that treat encoding as free-form label may incorrectly accept.
- **Study notes:** Covers numeric-start edge of initial-character failures.

### `ibm81n05.xml`
- **Purpose:** Negative P81 case with illegal interior character `~` (`"UTF~8"`).
- **Important symbols/config:** Start char is valid (`U`), so failure must come from subsequent-char validation.
- **Dependencies:** Full `EncName` character-class check, not just first char.
- **Integration role:** Guards strict handling of invalid punctuation in encoding names.
- **Risks:** Overly permissive regex/classification may allow `~`.
- **Study notes:** Tests second rule branch: disallowed non-initial chars.

### `ibm81n06.xml`
- **Purpose:** Negative P81 case with illegal `#` in encoding (`"UTF#8"`).
- **Important symbols/config:** Encoding pseudo-attribute is only semantic trigger; document body is valid.
- **Dependencies:** XML declaration parser with strict char allowlist (`[A-Za-z0-9._-]` after first char).
- **Integration role:** Ensures hash is rejected even if rest resembles known encodings.
- **Risks:** Sanitization/URL-like handling could accidentally tolerate `#`.
- **Study notes:** Another forbidden punctuation variant in same class as n05.

### `ibm81n07.xml`
- **Purpose:** Negative P81 case with illegal `:` in encoding (`"UTF:8"`).
- **Important symbols/config:** `encoding="UTF:8"`; DTD and root unchanged.
- **Dependencies:** Correct separation of XML Name rules vs `EncName` rules (colon is not allowed here).
- **Integration role:** Catches accidental reuse of generic XML Name acceptance where `:` might slip through.
- **Risks:** Namespace-related parsing logic leaking into encoding-name validation.
- **Study notes:** Useful for preventing colon-permissive parser bugs.

### `ibm81n08.xml`
- **Purpose:** Negative P81 case with illegal `/` in encoding (`"UTF/8"`).
- **Important symbols/config:** Only malformed part is encoding token; rest intentionally well-formed.
- **Dependencies:** Strict lexical validation of encoding label.
- **Integration role:** Verifies parser rejects slash-containing labels in XML declaration.
- **Risks:** Implementations that accept human-readable variants like `UTF/8` may violate XML conformance.
- **Study notes:** Practical interoperability trap: common informal label but invalid in XML `EncName`.

### `ibm81n09.xml`
- **Purpose:** Negative P81 case with illegal `;` in encoding (`"UTF;8"`).
- **Important symbols/config:** XML declaration value is malformed; document structure otherwise valid.
- **Dependencies:** Encoding-name grammar check at declaration parse time.
- **Integration role:** Final punctuation-negative in this set; ensures consistent rejection behavior.
- **Risks:** Weak tokenizer boundaries around punctuation may defer or miss error.
- **Study notes:** Together with n05–n08, forms a matrix of invalid interior punctuation cases for `EncName`.
