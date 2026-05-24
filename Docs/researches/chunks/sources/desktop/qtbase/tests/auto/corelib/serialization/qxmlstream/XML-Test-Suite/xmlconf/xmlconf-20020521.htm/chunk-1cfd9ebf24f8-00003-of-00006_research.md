### CHUNK Notes — [xmlconf-20020521.htm](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/xmlconf-20020521.htm)

**Purpose**
- This chunk is an index/catalog of **negative XML conformance tests** (`not-wf`), not executable logic.
- It maps test files/IDs to XML spec productions and brief failure intents, mainly for XML 1.0 well-formedness checks.

**Important symbols / configuration fields**
- Repeated metadata schema per test:
  - `Sections [Rules]` (e.g., `2.2`, `2.3 [10]`, `2.8 [27]`)
  - `Test ID` (e.g., `ibm-not-wf-Pxx-*`, `not-wf-sa-*`, `o-p*fail*`, `pubid*`)
  - `Collection` (IBM, James Clark XMLTEST, OASIS/NIST, Sun)
  - Occasionally `Entities` qualifier (`parameter`, `both`)
- This chunk heavily covers:
  - Illegal characters (control chars, surrogates, `#xFFFE/#xFFFF`, out-of-range refs)
  - Name/NameStart constraints
  - Entity/attribute/SystemLiteral/PubidLiteral syntax errors
  - CharData / CDATA / comment / PI syntax and termination rules
  - Prolog/XML declaration/DOCTYPE ordering and structure constraints
  - WFC rules around parameter entities in internal subset

**Dependencies**
- Depends on external test corpora referenced by ID conventions and collections.
- Depends on XML spec production numbering semantics (2.2–2.8 in this slice).

**Integration role**
- Serves as the manifest-like documentation layer for Qt’s XML test suite ingestion/selection.
- Lets `qxmlstream` conformance tests tie expected parser failures to specific spec rules and upstream corpus cases.

**Risks / caveats**
- High redundancy and repeated short descriptions; easy to overfit tests to string patterns rather than grammar behavior.
- Some entries are terse/ambiguous (“illegal character within XML document”), so expectations likely need companion expected-output files.
- Legacy corpus wording/rule indexing may reflect older XML editions; parser behavior differences across versions can create false positives/negatives.
- This is a partial chunk ending mid-table, so coverage is incomplete.

**Study notes**
- Treat this file as a **test index**, not normative spec text.
- For parser debugging, triage by `Sections [Rules]` first, then by corpus (`ibm` vs `not-wf-sa` vs `o-p*fail*`).
- Group failures by grammar area (Char, Name, EntityValue, PI, CDATA, prolog) to quickly isolate tokenizer vs parser-stage defects.
