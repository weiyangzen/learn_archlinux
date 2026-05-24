## `sources/gaming/wine/nls/c_949.nls`

- **Purpose**
  - Binary NLS codepage table for **code page 949** (Korean CP949/UHC) used by Wine’s locale/charset conversion layer.
  - Provides byte/DBCS-to-Unicode (and likely reverse) mappings plus fallback behavior (`?` replacements are visible throughout the dump).

- **Important symbols / configuration**
  - The key identifier is in the filename: **`c_949.nls`** (`949` = code page ID).
  - Data is table-driven binary (not source code): repeated fixed-width blocks, ASCII passthrough region, and many extended mapping regions.

- **Dependencies**
  - Consumed by Wine NLS/runtime conversion code (e.g., MultiByte/Unicode conversion paths).
  - Tied to Windows-compatible codepage behavior; accuracy depends on parser expectations for this binary format.

- **Integration role**
  - Enables Korean text interoperability for Windows apps running under Wine (file paths, UI strings, API boundary conversions).
  - Acts as locale infrastructure asset rather than executable logic.

- **Risks**
  - **Corruption/regeneration drift** can cause mojibake or conversion mismatches.
  - Because this is opaque binary, manual edits are high-risk and hard to review/diff.
  - If parser assumptions and table layout diverge, conversion failures or boundary bugs are possible.

- **Study notes**
  - Treat as generated/reference data, not hand-maintained text.
  - For validation, use round-trip conversion tests with known CP949 samples (Hangul + punctuation + fallback cases).
  - If investigating behavior, inspect the loader/parser in Wine’s NLS code and compare against authoritative CP949 mapping references rather than editing this blob directly.
