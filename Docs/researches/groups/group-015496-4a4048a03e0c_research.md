### `ibm17n01.xml`
- **Purpose**: Negative well-formedness test for XML processing instruction target rules (invalid PI target).
- **Key symbols/config**:
  - XML declaration: `<?xml version="1.0"?>`
  - Internal DTD defines `student` as `(#PCDATA)`.
  - Invalid PI: `<?XML This is a test ?>` (target `XML`).
- **Dependencies**: Relies on XML 1.0 PI target constraints and a parser that validates well-formedness (here via Qt’s XML conformance test harness).
- **Integration role**: Part of `not-wf/P17` IBM XML-Test-Suite cases used by `qxmlstream` tests to ensure rejection of reserved PI target spellings.
- **Risks**: A parser bug that only rejects lowercase `xml` could incorrectly accept this uppercase variant.
- **Study notes**: Good candidate for verifying error tokenization and exact failure position at PI target.

### `ibm17n02.xml`
- **Purpose**: Same negative rule, mixed-case variant coverage.
- **Key symbols/config**:
  - Same minimal `student` DTD scaffold.
  - Invalid PI: `<?xML This is a test ?>`.
- **Dependencies**: XML PI target reserved-name rule (`xml` disallowed in any case variant).
- **Integration role**: Expands case-permutation coverage for parser conformance in `qxmlstream` not-well-formed tests.
- **Risks**: Case-normalization defects may allow this variant while rejecting others.
- **Study notes**: Useful when checking whether implementation compares PI target case-insensitively as required by spec intent.

### `ibm17n03.xml`
- **Purpose**: Canonical negative case for reserved PI target name.
- **Key symbols/config**:
  - Same XML declaration + internal DTD.
  - Invalid PI: `<?xml This is a test ?>` (exact reserved token).
- **Dependencies**: Core XML lexer/parser behavior around PI parsing and reserved target handling.
- **Integration role**: Baseline `not-wf` control case likely expected to fail in every compliant parser.
- **Risks**: If parser treats this as a secondary XML declaration or tolerates it, conformance is broken.
- **Study notes**: Use as baseline when comparing diagnostics against mixed-case siblings (`01/02/04`).

### `ibm17n04.xml`
- **Purpose**: Additional mixed-case invalid PI target test.
- **Key symbols/config**:
  - Same minimal document structure.
  - Invalid PI: `<?xmL This is a test ?>`.
- **Dependencies**: Same PI target validation path as other P17 cases.
- **Integration role**: Completes a small matrix of case variants under IBM `P17` not-wf set for regression protection.
- **Risks**: Inconsistent case handling across parser codepaths could cause flaky conformance results.
- **Study notes**: Together with the other three files, this set isolates one rule while keeping all other document features constant.
