# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/xml-1.1/ibm_invalid.xml

Source group: `group-015909-80d84ffe1e56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `ibm_invalid.xml` (XML 1.1 invalid cases manifest)

- **Purpose**: Manifest of XML 1.1 **invalid-but-well-formedness-relevant** conformance cases for IBM’s XML test suite, here focused on element-content validity constraints.
- **Important symbols/configuration**:
  - Root/nested `<TESTCASES PROFILE=...>` containers group tests by suite/profile.
  - Each `<TEST>` carries key metadata: `VERSION="1.1"`, `RECOMMENDATION="XML1.1"`, `TYPE="invalid"`, `URI`, `ID`, `ENTITIES`, `SECTIONS`.
  - `SECTIONS="3.2.1, 2.2"` ties cases to XML spec productions (element content + character classes).
- **Dependencies**:
  - Depends on target files under `invalid/P46/...`.
  - Consumed by a harness that understands this XML manifest schema and loads referenced files.
- **Integration role**:
  - Provides negative assertions that parser should reject as **invalid** (not necessarily malformed), specifically NEL (`#x85`) and LS (`#x2028`) appearing where `S`-whitespace is expected in element-only content.
- **Risks/edge points**:
  - Double `<TESTCASES>` nesting can confuse simplistic manifest readers expecting a single flat root group.
  - Classification boundary (`invalid` vs `not-wf`) must match harness semantics, or expected outcomes can flip.
- **Study notes**:
  - Small, targeted file useful as a sanity anchor for XML 1.1 whitespace handling differences from XML 1.0 behavior.

---

## `ibm_not-wf.xml` (XML 1.1 not-well-formed cases manifest)

- **Purpose**: Large manifest of XML 1.1 **not-well-formed** tests, covering illegal characters, illegal name chars/start chars, and cross-entity version/TextDecl interactions.
- **Important symbols/configuration**:
  - `TYPE="not-wf"` throughout; failure is expected at WF level.
  - Grouping by production/profile (`P02`, `P04`, `P04a`, `P05`, `P77`) maps to specific grammar/spec areas.
  - `ENTITIES` varies (`none`, `general`, `both`) to force parser behavior across internal/external entity expansion paths.
  - `SECTIONS` commonly `2.2`, `2.3`, `4.1`, `4.3.4` indicating char range legality, naming, references, and entity/version rules.
- **Dependencies**:
  - Strong dependency on many referenced payload files under `not-wf/...`.
  - Requires harness support for external entities/DTDs and TextDecl/version resolution logic.
- **Integration role**:
  - Stress-tests parser rejection logic for:
    - Embedded control chars and forbidden code points.
    - Illegal `NameStartChar` / `NameChar` placements.
    - XML 1.0 vs 1.1 compatibility boundaries in external DTD/entity contexts.
- **Risks/edge points**:
  - Extremely broad matrix can expose non-determinism if parser entity loading/config differs (e.g., external entity disabled).
  - Commented-out test (`ibm02n13`) may create coverage gap if suite assumes contiguous IDs.
  - Typo/wording noise in descriptions (“embeded”, “VersioNum”, etc.) means tooling should rely on attributes, not prose.
- **Study notes**:
  - `P77` block is especially valuable for understanding version negotiation and TextDecl absence behavior across entity boundaries.
  - Good source for building parser regression buckets by failure class (encoding/char, name grammar, entity/version).

---

## `ibm_valid.xml` (XML 1.1 valid cases manifest)

- **Purpose**: Manifest of XML 1.1 **valid/conformant** cases, complementing negative suites by asserting acceptance and, in some cases, normalized output.
- **Important symbols/configuration**:
  - `TYPE="valid"` with sectioned groups (`P02`, `P03`, `P04`, `P04a`, `P05`, `P07`, `P77`).
  - `OUTPUT="..."` appears in normalization-focused tests (notably `P03`) for expected post-parse canonicalized text/newline behavior.
  - `NAMESPACE="no"` appears on selected name tests, signaling namespace-independent name validation scenarios.
  - `ENTITIES` toggles between `none` and `general` to validate both direct and external-entity paths.
- **Dependencies**:
  - Depends on referenced inputs under `valid/...` plus expected-output files under `valid/P03/out/...`.
  - Harness must compare parser output for cases with `OUTPUT` metadata.
- **Integration role**:
  - Confirms acceptance of legal XML 1.1 character/name ranges and reference usage.
  - Verifies newline normalization semantics for NEL/LS and CR+NEL patterns.
  - Exercises XML 1.1 vs XML 1.0 interop boundaries in external DTD/entity declarations that are still valid under scenario rules.
- **Risks/edge points**:
  - If output comparison is whitespace-normalization-sensitive, platform/text-mode differences can cause false failures.
  - One test note is explicitly “questionable”; this may indicate historical ambiguity and potential cross-parser disagreement.
- **Study notes**:
  - Read alongside `ibm_not-wf.xml` as a paired boundary map: many constructs differ only by representation (literal control char vs character reference, referenced vs unreferenced entity text).

