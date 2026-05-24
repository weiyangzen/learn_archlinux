## Chunk Notes: `sources/desktop/qtbase/tests/auto/corelib/text/qchar/data/NormalizationTest.txt` (chunk-86cffaa15836-00006-of-00010)

### Purpose
This chunk is conformance test data for Unicode normalization in Qt (`qchar` text tests).  
It enumerates code-point mappings across normalization forms (canonical + compatibility), used to verify that Qt’s normalization behavior matches Unicode rules.

### Important symbols / configuration
- Record format is 5 semicolon-separated fields plus comment:
  `c1;c2;c3;c4;c5; # (...) NAME`
- In this chunk, data heavily covers:
  - **Hangul syllables** (`U+D247..U+D7A3`): precomposed syllables mapped to Jamo sequences (e.g., `1110 116F ...`) in decomposition columns.
  - **CJK Compatibility Ideographs** (`U+F900..U+FAxx`): compatibility chars mapped to unified ideographs.
  - **Presentation/Ligature blocks**:
    - Latin ligatures (`FB00..FB06`)
    - Hebrew presentation forms (`FB1D..FB4F`)
    - Arabic presentation forms/ligatures (`FB50..FDC3...` in this partial chunk)
- Comments include human-readable glyphs and Unicode names; useful for manual diff/debug.

### Dependencies
- Depends on Unicode normalization definitions and decomposition mappings for the Unicode version bundled with this Qt snapshot.
- Consumed by Qt autotests under `corelib/text/qchar`; parser/test logic must correctly read semicolon-delimited hex sequences and multi-code-point decompositions.

### Integration role
- Serves as a **golden corpus** for normalization regressions.
- Validates behavior across scripts where normalization is tricky: Hangul algorithmic decomposition, compatibility ideographs, and Arabic/Hebrew presentation forms.

### Risks / edge cases
- Very large generated dataset: easy to break if edited manually.
- Parsing is strict: malformed delimiters/hex tokens can invalidate broad portions of tests.
- This is a **partial chunk** ending mid-entry (`FDC3...`), so local reasoning must avoid assumptions about following lines.
- One visible anomaly to double-check in upstream full file: line near `D78D` comment appears visually inconsistent in the pasted chunk (likely copy/paste/render artifact, but worth verifying against source file).

### Study notes
- For Hangul lines, pattern is highly regular and algorithmic; ideal for verifying canonical decomposition/composition invariants.
- For compatibility/presentation forms (CJK, Hebrew, Arabic), decomposition pressure is mostly in compatibility forms, making this section key for NFK* behavior validation.
