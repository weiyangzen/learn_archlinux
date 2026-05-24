### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P83/ibm83n01.xml`
- **Purpose:** Negative XML conformance case for malformed `NOTATION` declaration (`PublicID` keyword casing).
- **Important symbols/config:**
  - Internal DTD with `<!ELEMENT root (#PCDATA)>`, optional `att`.
  - `<!NOTATION JPGformat public "-//JPG//DTD//JPGFormat">` uses lowercase `public` (invalid; expected `PUBLIC`).
  - Unparsed entity: `<!ENTITY aImage SYSTEM "image.jpg" NDATA JPGformat>`.
- **Dependencies:** XML parser must parse internal subset and enforce DTD token grammar for `NOTATION`; no runtime need to load `image.jpg` for this syntax failure.
- **Integration role:** In `not-wf/P83`, should be rejected as not well-formed per grammar around `PublicID`.
- **Risks:** Parser that treats DTD keywords case-insensitively may falsely accept.
- **Study notes:** Good probe for strict keyword matching in declaration syntax.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P83/ibm83n02.xml`
- **Purpose:** Negative case for `PUBLIC` keyword spelling/case, but file also has leading text before XML declaration.
- **Important symbols/config:**
  - Starts with `r<?xml version="1.0"?>` (already not well-formed before DTD parsing).
  - `<!NOTATION JPGformat Public "...">` uses mixed-case `Public` (invalid keyword token).
- **Dependencies:** Parser behavior at prolog and DTD tokenizer.
- **Integration role:** Confirms rejection path; however, this case can fail early due to prolog corruption, not necessarily `P83` logic.
- **Risks:** Confounded test signal: implementations may fail for the initial `r` and never exercise `NOTATION` keyword validation.
- **Study notes:** Treat as multi-fault input; less isolated than neighboring files.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P83/ibm83n03.xml`
- **Purpose:** Negative case for missing required `PUBLIC`/`SYSTEM` keyword in `NOTATION`.
- **Important symbols/config:**
  - `<!NOTATION JPGformat "-//JPG//DTD//JPGFormat">` provides literal without introducer keyword.
  - Same unparsed entity chain via `NDATA JPGformat`.
- **Dependencies:** DTD grammar enforcement for `NotationDecl`.
- **Integration role:** Should fail specifically at `NOTATION` external identifier form.
- **Risks:** Lenient parsers might infer `PUBLIC` from literal position and accept incorrectly.
- **Study notes:** Isolates missing-token detection rather than lexical/case issues.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P83/ibm83n04.xml`
- **Purpose:** Negative case for missing required whitespace in `PUBLIC` identifier syntax.
- **Important symbols/config:**
  - `<!NOTATION JPGformat PUBLIC"-//JPG//DTD//JPGFormat">` has no space between `PUBLIC` and literal.
- **Dependencies:** Lexer/parser must enforce mandatory separation (`S`) between keyword and literal.
- **Integration role:** Exercises token-boundary strictness in internal subset parsing.
- **Risks:** Parsers with permissive tokenization may collapse this and accept.
- **Study notes:** Useful for verifying whitespace-sensitive productions in DTD declarations.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P83/ibm83n05.xml`
- **Purpose:** Negative case for incomplete `PUBLIC` form (missing `PubidLiteral`).
- **Important symbols/config:**
  - `<!NOTATION JPGformat PUBLIC >` ends after keyword with no required literal.
- **Dependencies:** DTD parser must require literal after `PUBLIC`.
- **Integration role:** Checks incomplete declaration handling and error reporting near declaration end.
- **Risks:** Poor diagnostics may misattribute error to subsequent `ENTITY` line.
- **Study notes:** Good for end-of-declaration recovery behavior in streaming parsers.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P83/ibm83n06.xml`
- **Purpose:** Negative case for invalid ordering of `PUBLIC` and literal in `NOTATION`.
- **Important symbols/config:**
  - `<!NOTATION JPGformat "-//JPG//DTD//JPGFormat" PUBLIC>` places literal before keyword.
- **Dependencies:** Grammar/order validation for `ExternalID` inside `NotationDecl`.
- **Integration role:** Ensures parser rejects syntactically reordered but superficially similar tokens.
- **Risks:** Parsers that parse by token set rather than production order may accept.
- **Study notes:** Complements other P83 cases by targeting sequence constraints, not presence/case.
