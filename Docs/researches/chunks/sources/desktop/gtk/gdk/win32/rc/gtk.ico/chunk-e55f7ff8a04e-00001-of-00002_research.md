### `sources/desktop/gtk/gdk/win32/rc/gtk.ico` (CHUNK 1/2)

**Purpose**
- Windows `.ico` resource used by GTK’s Win32 backend/resource set (`gdk/win32/rc`), likely for executable/window/taskbar icon branding on Windows builds.

**Important symbols / configuration (from binary header)**
- ICO header (`ICONDIR`) indicates:
  - `reserved=0`, `type=1` (icon), `count=14`.
- 14 `ICONDIRENTRY` records, all `32 bpp` (`bitcount=32`, `planes=1`), with sizes:
  - `8, 10, 14, 16, 20, 22, 24, 32, 40, 48, 64, 96, 128, 256`  
  - (`0x00` width/height byte in last entry means 256 in ICO format).
- Entry table starts at byte `0x0006`; first image payload starts at `0x00E6`, which matches `6 + 14*16`.
- First payload begins with `BITMAPINFOHEADER` (`0x28`), showing DIB/BMP-style icon image data (not PNG in this observed part).

**Dependencies**
- Consumed by Windows icon/resource loading and the Win32 resource toolchain.
- Runtime dependence on Windows shell/icon selection behavior (size-dependent icon pick).
- Build-time integration likely through `.rc` compilation in the Win32 GTK/GDK path.

**Integration role**
- Provides multi-resolution icon variants for different DPI/scaling contexts.
- Acts as a static binary asset in the Win32 resource subtree; not executable code but directly affects UI identity and icon quality.

**Risks / maintenance concerns**
- Binary asset: hard to review diffs; corruption in size/offset/length fields can silently break icon loading.
- Any mismatch between directory entries and payload offsets can cause missing/incorrect icons at specific scales.
- If some payloads are malformed/low quality, visual regressions appear only at certain DPI/zoom levels.
- Because this is chunk 1/2, full-file integrity of later entries cannot be confirmed from this partial view alone.

**Study notes**
- For verification, inspect with `file`, `icotool`, or a parser to validate all 14 entries and offsets.
- Confirm each size renders correctly on Windows (`8..256`) and that alpha channel handling is clean.
- For future edits, prefer regenerating via a deterministic icon pipeline and re-validating entry metadata automatically.
