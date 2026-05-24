### `ibm39i01.xml` (`.../invalid/P39/ibm39i01.xml`)
- **Purpose:** Invalidity case for DTD content-model enforcement: element `a` is declared `EMPTY` but contains text.
- **Important symbols/config:**  
  - `<!ELEMENT root (a,b)>` enforces strict child sequence.  
  - `<!ELEMENT a EMPTY>` forbids any content.  
  - `<!ELEMENT b (#PCDATA|c)*>` allows mixed text + `c` only.  
  - `<!ELEMENT c ANY>`.
- **Dependencies:** Internal DTD subset in the same file; no external entities.
- **Integration role:** Test vector in XML conformance suite (`invalid/P39`) for validating parser behavior.
- **Risks:** Non-validating parsers may still treat this as well-formed XML; test meaning depends on validation mode.
- **Study notes:** Focus on distinction between *well-formedness* and *validity* (`EMPTY` violation is validity).

### `ibm39i02.xml` (`.../invalid/P39/ibm39i02.xml`)
- **Purpose:** Invalidity case where `root` has disallowed character data despite model `(a,b)`.
- **Important symbols/config:**  
  - `root` content model is element-only sequence `(a,b)`, so text node `root can't have text content` is illegal.  
  - `a` is serialized as `<a></a>` (still empty, so not the failure point).
- **Dependencies:** Same internal DTD declarations as above.
- **Integration role:** Validity test for element-content models rejecting stray text.
- **Risks:** Whitespace handling can confuse analysis; this case uses non-whitespace text, making failure unambiguous.
- **Study notes:** Good example of element-content vs mixed-content rules.

### `ibm39i03.xml` (`.../invalid/P39/ibm39i03.xml`)
- **Purpose:** Invalidity case for mixed-content restriction in `b`.
- **Important symbols/config:**  
  - `b` is `(#PCDATA|c)*`, permitting only text and `c`.  
  - Embedded `<a/>` inside `b` violates this model.
- **Dependencies:** Internal DTD subset; no external references.
- **Integration role:** Conformance case for validating parser checks of mixed-content alternatives.
- **Risks:** Easy to miss because surrounding text and valid `<c>` nodes make document look plausible.
- **Study notes:** Mixed content is permissive for text, but still strict about allowed element names.

### `ibm39i04.xml` (`.../invalid/P39/ibm39i04.xml`)
- **Purpose:** Invalidity case for `ANY` content with undeclared element usage.
- **Important symbols/config:**  
  - Adds `<!ELEMENT f EMPTY>`.  
  - `c` is `ANY`, so `<f/>` under first `c` is valid (declared).  
  - Second `c` contains `<d>...`, but `d` is undeclared, causing invalidity.
- **Dependencies:** Internal DTD subset with explicit declaration set; validity depends on declaration completeness.
- **Integration role:** Tests that `ANY` does not allow undeclared element names.
- **Risks:** Common misconception: `ANY` means “any declared element,” not literally arbitrary tags.
- **Study notes:** Useful for teaching declaration-scope constraints in DTD validation.
