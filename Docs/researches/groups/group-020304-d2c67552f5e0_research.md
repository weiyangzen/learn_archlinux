### `sources/gaming/wine/nls/c_10003.nls`
- **Purpose:** Binary NLS code-page table used by Wine for legacy byte↔Unicode conversion; by ID this is very likely **Windows code page 10003 (`x-mac-korean`)**.
- **Important structure/config:**  
  - Starts with binary header/metadata (not human-readable in this dump).  
  - Clear 0x00–0x7F ASCII identity region.  
  - Large high-byte mapping regions and additional lookup blocks (likely forward map + reverse map + char-class/case data).  
  - Dump shows many `?` placeholders, meaning the text view is lossy for non-ASCII bytes.
- **Dependencies:** Consumed by Wine NLS/locale conversion paths (e.g., APIs in the `MultiByteToWideChar` / `WideCharToMultiByte` family and related locale behavior).
- **Integration role:** Provides compatibility for apps/files that still emit Mac Korean-encoded text in a Windows API environment.
- **Risks:**  
  - Treat as opaque binary; text editors or encoding normalization can corrupt it.  
  - Lossy inspection (`?`) can hide real regressions.  
  - Incorrect table bytes cause silent mojibake or failed round-trip conversions.
- **Study notes:** Validate with byte-level tooling (`xxd`, `hexdump`, binary diff) and round-trip test vectors for CP10003 edge bytes, not just printable ASCII.

### `sources/gaming/wine/nls/c_10004.nls`
- **Purpose:** Binary NLS code-page table for legacy conversion; by ID this is very likely **Windows code page 10004 (`x-mac-arabic`)**.
- **Important structure/config:**  
  - Similar binary header + table layout pattern as other `c_*.nls` files.  
  - Visible ASCII identity mapping for low bytes.  
  - High-byte area appears sparse/placeholder-heavy in this rendered dump (`?`), consistent with non-ASCII binary data not safely represented as text.
- **Dependencies:** Same Wine NLS conversion infrastructure as above; participates in ANSI-style string conversion for this specific code page.
- **Integration role:** Enables compatibility with software/data that uses Mac Arabic byte encoding.
- **Risks:**  
  - Binary corruption risk from accidental text-mode edits.  
  - `?`-heavy textual dumps are not reliable for semantic review.  
  - Arabic text issues may surface as wrong glyph codepoints or conversion fallbacks if table bytes are wrong.
- **Study notes:** Verify behavior with explicit CP10004 conversion fixtures (forward + reverse), and inspect binary sections with hex-level tools rather than Unicode-rendered text dumps.
