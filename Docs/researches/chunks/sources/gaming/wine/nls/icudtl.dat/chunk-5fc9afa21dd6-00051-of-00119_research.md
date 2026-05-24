## CHUNK Notes — `sources/gaming/wine/nls/icudtl.dat` (bytes `13107200-13369344`)

### Purpose
This chunk is binary ICU data, not human-authored source.  
From visible strings and structure, it contains **character conversion/localization tables** (likely ICU converter payloads).

### Important symbols / configuration seen
- Visible marker: `cnvt` (ICU converter data section indicator).
- Embedded license text: Unicode copyright and terms URL.
- Converter names present in this chunk:
  - `ibm-1383_P110-1999`
  - `ibm-1386_P100-2001`
- Large dense index/range blocks and mapping tables (offset-heavy binary layout), consistent with compiled `.dat` resource bundles.

### Dependencies
- Consumed by an ICU runtime/tooling layer; this file is data-coupled to a specific ICU data format/version.
- Depends on loader expectations for binary table layout and converter IDs.

### Integration role
- Provides runtime locale/encoding conversion assets for the stack under `wine/nls`.
- Likely used indirectly by text handling paths (charset decode/encode, locale-sensitive operations), not directly edited by application logic.

### Risks
- Any byte-level change can silently corrupt mappings or break converter lookup.
- Version mismatch risk: runtime ICU expecting different data schema may fail or misbehave.
- Locale/encoding regressions are hard to detect without broad i18n test coverage.
- Licensing compliance must preserve embedded Unicode attribution in distributed artifacts.

### Study notes
- Treat as generated/vendor artifact; avoid manual edits.
- For investigation, use binary-aware tools (`strings`, `icupkg`, checksum diff) and compare against known-good ICU data builds.
- Validate via targeted encoding tests around identified converters (IBM-1383/1386) and startup/runtime loading checks.
