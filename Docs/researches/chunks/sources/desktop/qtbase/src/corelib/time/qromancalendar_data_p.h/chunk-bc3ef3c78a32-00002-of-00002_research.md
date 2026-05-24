## CHUNK Notes — `sources/desktop/qtbase/src/corelib/time/qromancalendar_data_p.h` (bytes 262144–428571)

### Purpose
This chunk is the **tail of a generated localization data table** for the Roman/Gregorian calendar in Qt Core.  
It is almost entirely encoded string/codepoint payload (hex literals), then file/namespace closure.

### Important symbols / configuration seen
- `namespace QtPrivate::Roman` closing brace appears at end.
- `// GENERATED PART ENDS HERE` marker confirms tool-generated content.
- `QT_END_NAMESPACE`
- Include guard terminator: `#endif // QROMANCALENDAR_DATA_P_H`
- Data pattern: long `0x....` sequences with `0x3b` (`;`) separators, indicating packed token lists.

### What this chunk contains (observable)
- Large multilingual month-name datasets across many scripts (Latin, Cyrillic, Arabic-derived, Indic, etc.).
- Multiple forms per locale are likely packed together (full, abbreviated, narrow/alt forms), based on repeated 12-item blocks and semicolon-delimited variants.
- Some entries use combining marks/surrogate pairs, so payload is not plain ASCII and includes complex Unicode sequences.

### Dependencies / integration role
- This header is data-only and is expected to be consumed by Roman calendar/locale formatting code in Qt Core.
- It relies on Qt namespace macros and compile-time inclusion conventions.
- Upstream dependency is likely a locale-data generation pipeline (inferred from generated marker and structure).

### Risks
- **Manual edits are high-risk**: easy to break offsets/order/separators in packed tables.
- Unicode normalization/encoding mistakes could corrupt specific locale outputs.
- Any mismatch between generator assumptions and consumer parser logic can cause wrong month rendering.
- Large static table contributes to binary/data footprint.

### Study notes
- Treat this file as an artifact, not handwritten source.
- For behavior changes, inspect/modify the generator and locale source data, then regenerate.
- Validate changes with locale-format tests across scripts, especially RTL and combining-character-heavy locales.
