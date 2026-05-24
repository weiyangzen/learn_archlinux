## `ibm72n01.xml`
- **Purpose:** Negative well-formedness case for parameter-entity declaration syntax in DTD (P72 set).
- **Important symbols/config:** `<!ENTITY% paaa "...">` omits required whitespace between `ENTITY` and `%`.
- **Dependencies:** Relies on internal subset parsing (`<!DOCTYPE root [ ... ]>`), PE declaration parsing, and PE reference handling (`%paaa;`).
- **Integration role:** Used by Qt `qxmlstream` XML-Test-Suite (`ibm/not-wf/P72`) to verify parser rejection of malformed DTD markup.
- **Risks:** A lenient tokenizer may incorrectly accept `ENTITY%` as valid and miss a syntax error.
- **Study notes:** Primary failure is lexical/grammar-level in the declaration start, before expansion semantics.

## `ibm72n02.xml`
- **Purpose:** Negative case for missing parameter-entity name.
- **Important symbols/config:** `<!ENTITY % "<!-- comments -->">` has `%` but no `Name`; later `%paaa;` references an undeclared entity.
- **Dependencies:** Same DTD internal-subset and PE machinery; undeclared-reference check may appear as secondary error.
- **Integration role:** Ensures parser flags malformed PE declaration, not just later undeclared usage.
- **Risks:** Error reporting can drift to `%paaa;` instead of declaration site.
- **Study notes:** Useful for checking first-error location quality in diagnostics.

## `ibm72n03.xml`
- **Purpose:** Negative case for missing separator before entity value.
- **Important symbols/config:** `<!ENTITY % paaa"<!-- comments -->">` lacks required space between `paaa` and `PEDef` literal.
- **Dependencies:** Requires strict token boundary handling in declaration grammar.
- **Integration role:** Confirms parser does not recover by implicitly splitting `paaa"..."`.
- **Risks:** Non-strict parsers may attempt permissive recovery and accept invalid markup.
- **Study notes:** Focuses on whitespace significance inside declaration syntax.

## `ibm72n04.xml`
- **Purpose:** Negative case for missing `PEDef`.
- **Important symbols/config:** `<!ENTITY % paaa>` ends declaration without quoted replacement text/system/public form.
- **Dependencies:** Declaration completion checks in DTD parser.
- **Integration role:** Verifies mandatory components of PE declaration are enforced.
- **Risks:** Parser might misclassify as generic “unexpected `>`” without semantic clarity.
- **Study notes:** Good baseline for “incomplete declaration” handling.

## `ibm72n05.xml`
- **Purpose:** Negative case for wrong field order in PE declaration.
- **Important symbols/config:** `<!ENTITY % "<!-- comments -->" paaa>` places value before name.
- **Dependencies:** Grammar ordering enforcement (`%` + `Name` must precede `PEDef`).
- **Integration role:** Tests that parser rejects reordered-but-tokenizable declarations.
- **Risks:** Error recovery may produce confusing follow-on messages.
- **Study notes:** Distinguishes ordering errors from missing-token errors.

## `ibm72n06.xml`
- **Purpose:** Negative case for malformed/incorrectly ordered PE markers.
- **Important symbols/config:** `<!ENTITY "<!-- comments -->" % paaa >` starts like general entity then inserts `% paaa` later.
- **Dependencies:** Branching between general-entity and parameter-entity declaration forms.
- **Integration role:** Ensures parser doesn’t accept mixed-form hybrids.
- **Risks:** Ambiguous recovery path can hide root cause if parser commits to wrong declaration branch.
- **Study notes:** Useful for validating deterministic parse decisions in DTD declarations.

## `ibm72n07.xml`
- **Purpose:** Negative case for wrong keyword casing.
- **Important symbols/config:** Uses `<!entity ...>` instead of `<!ENTITY ...>`.
- **Dependencies:** XML markup keyword case sensitivity in DTD parser.
- **Integration role:** Confirms strict conformance on declaration keyword spelling/case.
- **Risks:** Case-insensitive handling (HTML-like behavior) would be a conformance bug.
- **Study notes:** Small but important guard against accidental non-XML parser behavior.

## `ibm72n08.xml`
- **Purpose:** Negative case for missing declaration terminator.
- **Important symbols/config:** `<!ENTITY % paaa "..."`
  has no closing `>` before `%paaa;`.
- **Dependencies:** Delimiter matching and declaration boundary detection.
- **Integration role:** Tests that parser fails on unterminated DTD declarations.
- **Risks:** Parser may cascade errors deeply if it keeps scanning for a later `>`.
- **Study notes:** Good for checking robust stop conditions and error offsets.

## `ibm72n09.xml`
- **Purpose:** Negative case for invalid close sequence.
- **Important symbols/config:** `<!ENTITY% paaa "... " !>` includes extra `!` before `>`, and also has `ENTITY%` no-space issue.
- **Dependencies:** Strict recognition of declaration closing syntax and earlier tokenization.
- **Integration role:** Multi-fault malformed case to test precedence of syntax errors.
- **Risks:** Different parsers may report different “first” error (missing space vs bad close token).
- **Study notes:** Helpful when comparing diagnostic stability across parser implementations.
