### `ibm23v01.xml`
- **Purpose:** Baseline valid XML declaration test with only required `version` pseudo-attribute.
- **Important symbols/configuration:**  
  - XML decl: `<?xml version='1.0'?>`  
  - Internal DTD: `<!ELEMENT doc EMPTY>`  
  - Root instance: `<doc/>`
- **Dependencies:** Relies on XML 1.0 declaration parsing and minimal DTD handling.
- **Integration role:** Serves as a control case in Qt `qxmlstream` conformance tests for XML declaration grammar (P23 set).
- **Risks:** If parser incorrectly requires `encoding`/`standalone`, this valid file could be falsely rejected.
- **Study notes:** Compare with other files here to isolate optional declaration fields vs required structure.

### `ibm23v02.xml`
- **Purpose:** Validates declaration including explicit `encoding` plus trailing whitespace before `?>`.
- **Important symbols/configuration:**  
  - XML decl: `version='1.0' encoding='UTF-8'` with space before close.
  - Same DTD/root pattern as baseline.
- **Dependencies:** Correct tokenization of encoding pseudo-attribute and legal declaration whitespace.
- **Integration role:** Checks parser acceptance of optional `encoding` and whitespace-tolerant declaration close.
- **Risks:** Overly strict lexer may reject legal spacing or encoding placement.
- **Study notes:** Useful for testing declaration normalization and attribute-order constraints.

### `ibm23v03.xml`
- **Purpose:** Validates declaration with `standalone='yes'` and no explicit encoding.
- **Important symbols/configuration:**  
  - XML decl: `version='1.0' standalone='yes'` (with trailing space before `?>`).
  - Minimal internal DTD and empty root element.
- **Dependencies:** Proper support for standalone declaration parsing.
- **Integration role:** Confirms parser accepts optional `standalone` when `encoding` is omitted.
- **Risks:** Parsers that assume `standalone` must follow `encoding` can mis-handle this.
- **Study notes:** Good discriminator for declaration field optionality logic.

### `ibm23v04.xml`
- **Purpose:** Another baseline valid declaration variant emphasizing optional whitespace handling.
- **Important symbols/configuration:**  
  - XML decl: `<?xml version='1.0' ?>` (space before `?>`).
  - Same DTD/root structure.
- **Dependencies:** XML declaration whitespace grammar (`S?` before closing).
- **Integration role:** Ensures parser accepts legal space before declaration terminator even without extra pseudo-attributes.
- **Risks:** Tight pattern matching on `?>` could reject this form.
- **Study notes:** Pair with `ibm23v01.xml` to isolate whitespace-only variation.

### `ibm23v05.xml`
- **Purpose:** Validates full declaration with both `encoding` and `standalone`, no extra trailing space.
- **Important symbols/configuration:**  
  - XML decl: `version='1.0' encoding='UTF-8' standalone='yes'`.
  - Same minimal DTD/root.
- **Dependencies:** Correct parsing of combined optional pseudo-attributes in valid order.
- **Integration role:** Covers maximal declaration content case in this P23 subset.
- **Risks:** Order-sensitive bugs or incorrect handling of adjacent pseudo-attributes.
- **Study notes:** Acts as reference for “fully populated” declaration form.

### `ibm23v06.xml`
- **Purpose:** Same as `ibm23v05.xml`, but includes trailing space before `?>`.
- **Important symbols/configuration:**  
  - XML decl: `version='1.0' encoding='UTF-8' standalone='yes' ` (space before close).
  - Unchanged DTD/root.
- **Dependencies:** Combined pseudo-attribute parsing plus tolerant end-of-declaration whitespace handling.
- **Integration role:** Verifies parser remains compliant when full declaration is used with optional trailing space.
- **Risks:** Edge-case regressions where whitespace acceptance differs by declaration complexity.
- **Study notes:** Compare directly with `ibm23v05.xml` to test only final-space behavior.
