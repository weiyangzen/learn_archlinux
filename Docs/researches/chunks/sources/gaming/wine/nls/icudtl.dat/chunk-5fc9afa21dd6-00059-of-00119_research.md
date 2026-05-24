## CHUNK Notes — `sources/gaming/wine/nls/icudtl.dat` (bytes `15204352-15466496`)

- **Purpose**: This chunk is binary ICU data, not executable code. The visible patterns strongly indicate **character conversion and Unicode mapping tables** (large codepoint grids, dense lookup/index blocks, and converter metadata).
- **Important symbols/configuration seen in-chunk**:
  - Data tag/name fragments: `cnvt` (converter section marker), `icu-internal-25546`, `icu-internal-compound-d1`
  - Converter IDs: `ibm-970_P110_P110-2006_U2`, `ibm-971_P100-1995`
  - Embedded ICU copyright/license string from Unicode, Inc.
  - Repeated structured offset/stride blocks and long character sequences imply precompiled table-driven mappings.
- **Dependencies**: This data requires a matching ICU runtime loader/parser (typically ICU `udata`/converter subsystems). It is data-only and depends on external ICU code to interpret it.
- **Integration role**: Acts as a runtime NLS/i18n resource bundle for encoding conversion and Unicode handling in the Wine stack; this chunk appears to be one slice of those packaged resources.
- **Risks**:
  - **Version skew** between ICU library and `icudtl.dat` can cause conversion failures or subtle text bugs.
  - **Binary corruption** is hard to diagnose and can break specific code pages only.
  - **Patch/review opacity**: binary diffs are not human-auditable without ICU tooling.
- **Study notes**:
  - Treat this as generated/vendor data; avoid manual edits.
  - For deeper attribution, use tooling (`strings`, `icupkg -l`, ICU data dump tools) to enumerate resource entries and map names to converters.
  - For repo research, track **which binaries load this file** and confirm expected ICU version compatibility.
