## `sources/desktop/glib/glib/tests/NormalizationTest.txt` (chunk `00002/00011`)

### Purpose
This chunk is a large **test-vector table** for Unicode normalization, focused almost entirely on **Hangul syllables**.  
It provides expected normalized forms used to verify normalization correctness.

### Important symbols / format
- Each record is semicolon-delimited with 5 normalization columns plus a comment:
  - `source; NFC; NFD; NFKC; NFKD; # (...) NAME`
- In this Hangul region, the pattern is consistent:
  - `source == NFC == NFKC` (precomposed Hangul syllable)
  - `NFD == NFKD` (decomposed Jamo sequence, e.g. `1100 1166 11A8`)
- Comments include readable glyphs and Unicode names, e.g. `HANGUL SYLLABLE ...`.
- Code point progression is mostly contiguous and systematic (e.g. ranges around `AC8D` through `B5ED` in this chunk).

### Dependencies
- Depends on Unicode normalization semantics (canonical/compatibility decomposition rules).
- Consumed by GLib normalization tests (data fixture role), so parser expectations are strict:
  - semicolon field count/order
  - valid hex code points
  - UTF-8 text integrity

### Integration role
- Acts as authoritative expected-output data for regression testing normalization behavior (especially Hangul algorithmic decomposition/composition).
- This section specifically stress-tests dense Hangul blocks, not mixed-script edge cases.

### Risks
- High sensitivity to formatting errors (delimiter count, missing fields, bad hex).
- Chunk ends mid-line (`... # (뗭; 뗭; �`), so this view is **boundary-truncated**; don’t treat that as file corruption without checking adjacent chunks.
- Manual edits are risky due to volume and repetitive structure; small mistakes are hard to spot.

### Study notes
- Useful for validating understanding of Hangul algorithmic normalization:
  - precomposed syllable ↔ Jamo triplets (`L V [T]`).
- In this region, compatibility normalization does not diverge from canonical normalization for Hangul entries.
- Good candidate for automated lint/check scripts (field-count + hex validation) if doing repository-wide data integrity checks.
