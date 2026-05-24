## `sources/base-system/systemd/hwdb.d/ma-large.txt` (chunk `e6173c2fbf63-00004-of-00025`)

**Purpose**
- This chunk is a large, static vendor-assignment dataset for MAC address OUIs/MA-L prefixes (e.g., `00-1E-CB`, `001ECB`) mapped to organization names and postal/country metadata.
- It appears to be source material for hardware database enrichment (vendor name resolution from MAC prefixes), not executable logic.

**Important symbols / data structure**
- Repeating record pattern:
  - `XX-XX-XX (hex)` form
  - `XXXXXX (base 16)` form
  - organization name
  - optional multi-line address and country code
- Key data fields are implicit by position/format rather than explicit keys.
- Includes special entries like `Private`, repeated vendors with multiple OUIs (notably many Cisco ranges), and legacy OUIs (`00-xx-xx`, `00-E0-xx`, etc.).

**Dependencies**
- Depends on downstream parsers/generators in the `systemd` hwdb pipeline that consume this text format.
- Parsing depends on whitespace/newline conventions, continuation lines, and tolerant handling of optional/malformed address fields.

**Integration role**
- Acts as a raw vendor registry input used to build/query MAC-to-vendor mappings in the broader base-system/hwdb flow.
- This chunk is mid-file data; it starts/ends inside the global stream (first line fragment `8664 ...`, final line truncated at `00-80-28 ...`).

**Risks / quality concerns**
- Data hygiene issues: inconsistent capitalization, spelling, punctuation, country labeling, and encoding artifacts (e.g., mojibake).
- Non-uniform record completeness (missing address lines, blank lines, partial/truncated records at chunk boundaries).
- Potential staleness versus current IEEE assignments; correctness depends on snapshot freshness.
- Any strict parser could break on formatting variance.

**Study notes**
- Treat this file as canonical imported data, not hand-curated logic.
- If modifying tooling, prioritize robust parsing over strict formatting assumptions.
- For validation, sample edge cases: duplicated vendor OUIs, `Private` entries, malformed locales, non-ASCII text, and boundary-truncated records in chunked processing.
