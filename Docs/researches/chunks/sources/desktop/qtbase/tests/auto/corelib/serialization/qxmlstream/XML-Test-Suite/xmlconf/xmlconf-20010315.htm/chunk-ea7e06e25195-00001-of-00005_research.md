## CHUNK Notes: `xmlconf-20010315.htm` (bytes 0–262144)

### Purpose
This file is a human-readable catalog for the OASIS XML 1.0 Conformance Test Suite (Second Edition WD, 2001-03-15).  
In this chunk, it defines test methodology and then lists a large portion of **valid-document** test cases with per-test metadata.

### Important symbols / configuration in this chunk
- **Test model split**:
  - **Binary tests**: accept/reject expectations by parser class.
  - **Output tests**: expected canonicalized output and reporting behavior.
- **Parser matrix concepts**:
  - Validating vs nonvalidating processors.
  - External entity handling differences (read vs ignored).
- **Per-test metadata fields** (repeated table pattern):
  - `Sections [Rules]` (W3C XML 1.0 clause mapping)
  - `Test ID`
  - `Collection` (IBM / James Clark / Sun / OASIS-NIST)
  - Optional “There is an output test associated…” note
- **Document anchors/sections** used for navigation:
  - `#intro`, `#matrix`, `#binary`, `#output`, `#listings`, `#valid`, etc.

### Dependencies
- Depends on linked suite assets and docs:
  - Local image assets (`files/a_oasis-logo.gif`, `files/top3.jpe`)
  - Linked suite archive and XML/HTML docs on `oasis-open.org`
  - Referenced canonical output descriptions (Sun canonical forms)
- Test entries reference many external test artifacts (XML/DTD/entity files) not embedded in this HTML.

### Integration role in repository
- Acts as **reference metadata** for the bundled XML test suite under Qt’s XML stream test area.
- Provides traceability from each testcase to XML spec clauses and expected behavior, useful for:
  - validating parser conformance,
  - interpreting failures,
  - distinguishing parser-mode-sensitive outcomes (especially external entities).

### Risks / caveats
- **Aged and draft status** (2001 working draft): potential mismatch with modern interpretations/tooling.
- Many external URLs may be stale.
- Contains editorial/typing inconsistencies in descriptions (spelling/wording), so treat as guidance, not strict machine data.
- Outcome expectations can vary by parser mode (validating/nonvalidating, entity loading), which can cause false alarms if test harness mode is unclear.
- This is only **chunk 1/5**; coverage here is partial and cuts off mid-list.

### Study notes
- Most of this chunk is dense testcase inventory for rules in sections roughly `2.x` through early `4.3.x`.
- High-frequency themes:
  - whitespace and EOL normalization,
  - attribute typing/defaulting/normalization,
  - entity/PE expansion behavior,
  - DTD/prolog/conditional sections.
- For practical research, build a map keyed by `Test ID -> Sections [Rules] -> expected parser mode/output requirement`; that map is the fastest path for debugging conformance regressions.
