# Research: sources/gaming/wine/nls/normidna.nls

Source group: `group-020330-b2903f8ea288`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/nls/normidna.nls`

- **Purpose:** Binary normalization table for **IDNA-related Unicode processing** (name strongly indicates IDN/IDNA mapping rules).
- **Important symbols/configuration:** Starts with UTF-16LE-like embedded name (`normidna.nlp`), followed by dense lookup/mapping blocks, character-class bitmaps, and large contiguous table regions.
- **Dependencies:** Consumed by Wine’s NLS/Unicode normalization runtime (likely IDN conversion and normalization code paths rather than app-level code directly).
- **Integration role:** Data-only asset enabling Windows-compatible behavior for internationalized domain-name normalization/mapping.
- **Risks:**  
  - Binary corruption is hard to detect by visual diff.  
  - Format/version mismatch with loader code can silently break normalization.  
  - IDNA tables are security-sensitive (homograph/confusable handling).
- **Study notes:** Validate with checksum and behavioral tests (ASCII/punycode edge cases, combining marks, script-mixing cases). Prefer structured binary inspection tools over plain text view.

---

## FILE: `sources/gaming/wine/nls/normnfc.nls`

- **Purpose:** Binary table for **NFC normalization** (canonical composition form).
- **Important symbols/configuration:** Embedded `normnfc.nlp` header marker; extensive mapping/range tables and packed flag regions suggest decomposition+recomposition decision data.
- **Dependencies:** Loaded by Wine’s Unicode normalization implementation for APIs that require NFC-compatible output.
- **Integration role:** Pairs with NFD data to reproduce Windows canonical composition behavior in text processing.
- **Risks:**  
  - Subtle behavior regressions if even small table regions change.  
  - Unicode-version drift can cause app incompatibilities.  
  - Endianness/offset assumptions in parser are critical.
- **Study notes:** Compare outputs against known NFC test vectors (combining classes, Hangul composition, precomposed Latin/Greek cases). Treat this file as generated canonical data, not hand-edited source.

---

## FILE: `sources/gaming/wine/nls/normnfd.nls`

- **Purpose:** Binary table for **NFD normalization** (canonical decomposition form).
- **Important symbols/configuration:** Embedded `normnfd.nlp`; structure resembles large decomposition maps plus class/range metadata used by normalization state machines.
- **Dependencies:** Used by the same NLS normalization subsystem as NFC, especially for decomposition-first workflows and canonical ordering logic.
- **Integration role:** Foundation decomposition dataset; likely upstream step before NFC recomposition in some call paths.
- **Risks:**  
  - Incorrect decomposition data breaks canonical equivalence and search/sort behavior.  
  - Hard-to-debug regressions in multilingual text handling.  
  - Manual edits are unsafe without regeneration pipeline.
- **Study notes:** Validate with canonical equivalence tests and reorder-sensitive combining-sequence cases. Cross-check NFD↔NFC round-trip behavior with normalization API tests.

