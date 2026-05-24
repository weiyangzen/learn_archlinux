## CHUNK: `xmlconf-20020521.htm` (partial: bytes 0–262144)

### Purpose
- Human-readable conformance catalog for the XML 1.0 (Second Edition) W3C test suite.
- Defines testing model (binary accept/reject + output/canonical-output checks) and documents many individual test cases.
- Serves as descriptive metadata for test assets (not the parser tests themselves).

### Important symbols/configuration in this chunk
- Document structure anchors: `#intro`, `#matrix`, `#binary`, `#output`, `#listings`, `#valid`, etc.
- Core test taxonomy:
  - Valid documents
  - Invalid documents
  - Not-WF documents
  - Optional errors
- Parsing matrix dimensions:
  - Validating vs nonvalidating processors
  - External entities read vs ignored
- Per-test metadata pattern (repeated tables):
  - `Sections [Rules]`
  - `Test ID`
  - `Collection`
  - Free-text behavior description
  - Optional note: “There is an output test associated with this input file.”
- Frequent rule areas covered in this chunk: XML spec sections `2.x`, `3.x`, `4.x` (names, whitespace, entities, prolog/DTD, attributes, mixed content, standalone, etc.).

### Dependencies and references
- Strong linkage to companion machine-readable manifest: `xmlconf-20020521.xml`.
- References external assets and standards:
  - W3C XML recommendation pages
  - XML Core WG pages
  - Historical archive links (`zip`/`tar`)
  - External image URLs for page branding
- Test case provenance collections include IBM, James Clark, Sun, and OASIS/NIST sets.

### Integration role (in repo/test flow)
- Likely acts as a documentation/index artifact inside `qxmlstream`’s bundled XML test suite corpus.
- Useful for mapping a failing test file to spec clauses and intended behavior.
- The executable/automated mapping is more likely driven by the XML manifest and actual test files; this HTML is explanatory support.

### Risks / caveats
- Chunk is partial and ends mid-HTML tag/content; full-file conclusions require remaining chunks.
- Old external links and image hosts may be dead; not reliable for runtime fetching.
- Human-authored text contains typos/inconsistencies; unsafe as strict machine input.
- Repetition and large size increase maintenance/readability cost.
- Some tests depend on external entities and output baselines; harness behavior can differ if entity loading is disabled.

### Study notes
- For tooling/automation, prioritize `xmlconf-20020521.xml`; use this HTML for context and diagnostics.
- Use `Test ID + Collection` as the stable identity key when cross-referencing files.
- When debugging parser differences, first classify by matrix bucket (valid/invalid/not-wf + entity handling mode), then check whether the case is binary-only or also output-sensitive.
