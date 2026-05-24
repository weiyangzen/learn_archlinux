## CHUNK Research Notes: `sources/base-system/glibc/localedata/cmn_TW.UTF-8.in` (chunk-3c6e4374d86d-00010-of-00010)

**Purpose (inferred from filename + structure)**
- This chunk is the tail of a very large Traditional Chinese locale mapping table.
- It appears to define collation/input ordering records as `character ; <Unicode codepoint> # numeric key`.

**Important symbols / configuration**
- Record format is consistent: `字 ; <U...> # ...` (example pattern visible throughout).
- The `#` suffix is a numeric sequence key (often long digit strings), likely a sort/index key.
- File has no visible `LC_*` section headers in this source; it behaves like pure data content.
- The file ends with standalone lines `a` and `z` (lines 75648–75649), which look like sentinel/anchor markers rather than normal mapping entries.

**Dependencies**
- Depends on Unicode codepoint notation (`<UXXXX>` / `<UXXXXXXXX>`) and UTF-8 source encoding.
- Likely consumed by glibc locale build tooling (`localedef`/localedata collation pipeline), not by runtime code directly.

**Integration role**
- Acts as a locale data asset for `cmn_TW.UTF-8`, providing ordering/mapping coverage for a very large Han/ext-B/ext-C/etc. character set plus symbols.
- This final chunk closes the dataset and includes terminal markers.

**Risks / maintenance concerns**
- Naive parsers may fail on non-entry terminal lines (`a`, `z`) if they assume every line matches `char ; <U...> # key`.
- Very large table size (75,647 mapping lines) increases risk of silent ordering regressions from small edits.
- Non-BMP characters and compatibility ideographs require strict UTF-8-safe tooling.

**Study notes**
- Treat this file as generated/curated data, not hand-edited logic.
- For future analysis, inspect where this `.in` file is referenced in glibc localedata build scripts to confirm exact semantics of the numeric key and final `a`/`z` markers.
