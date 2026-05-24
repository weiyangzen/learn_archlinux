# Research: sources/gaming/wine/dlls/cabinet/cabinet_main.c

Source group: `group-018505-b460e192ccca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/cabinet/Makefile.in`
- **Purpose:** Build definition for Wine’s `cabinet.dll` module.
- **Important config/symbols:**  
  `MODULE = cabinet.dll`, `IMPORTLIB = cabinet`, `SOURCES = cabinet_main.c compressapi.c fci.c fdi.c`.
- **Dependencies:** Pulls zlib via `$(ZLIB_PE_LIBS)` and `$(ZLIB_PE_CFLAGS)`.
- **Integration role:** Wires together legacy CAB APIs (FCI/FDI), `Extract`, and newer Compression API entrypoints in one DLL.
- **Risks:** Build/runtime feature set depends on zlib availability; missing zlib affects MSZIP paths in compression code.
- **Study notes:** Start here to confirm compilation unit boundaries and external library linkage.

### FILE: `sources/gaming/wine/dlls/cabinet/cabinet.h`
- **Purpose:** Shared internal header for CAB format constants, decompressor state, and session/file/folder/cabinet structures.
- **Important symbols/configuration:**  
  CAB header offsets (`cfhead_*`, `cffold_*`, `cffile_*`, `cfdata_*`), compression flags (`cffoldCOMPTYPE_*`), block limits (`CAB_BLOCKMAX`, `CAB_INPUTMAX`), multipart limit (`CAB_SPLITMAX`), `SESSION` and `FILELIST`, plus macro-heavy bitstream/Huffman helpers for Quantum/LZX/MSZIP.
- **Dependencies:** Windows base types + public CAB APIs (`fdi.h`, `fci.h`); shared by `fdi.c`, `fci.c`, `cabinet_main.c`.
- **Integration role:** Defines the ABI-facing extraction session shape and the internal decompression machinery used across modules.
- **Risks:** Very macro-dense decode logic is hard to audit; subtle bit-buffer bugs or bounds mistakes can be security-relevant. `CAB_SPLITMAX` hard-caps tracked split cabinets.
- **Study notes:** Treat this as the canonical CAB-on-disk map and decompression state reference before reading implementation files.

### FILE: `sources/gaming/wine/dlls/cabinet/cabinet.spec`
- **Purpose:** Export table for `cabinet.dll` ordinals and calling conventions.
- **Important symbols/configuration:**  
  Exports FCI (`10-14`), FDI (`20-24`), Compression API (`30-45`), `Extract` (`3`), `DllGetVersion` private mapping (`2`), plus stubs (`GetDllVersion`, `DeleteExtractedFiles`).
- **Dependencies:** Must match implementation signatures in C files.
- **Integration role:** Defines what external Windows callers can import and which APIs are functional vs stubbed.
- **Risks:** Stub exports can satisfy link/load but break behavior at runtime if callers expect real implementation.
- **Study notes:** Use alongside source to quickly separate implemented vs placeholder APIs.

### FILE: `sources/gaming/wine/dlls/cabinet/cabinet_main.c`
- **Purpose:** DLL-side glue: version reporting, generic `Extract` API, and FDI callback adapters (alloc/file I/O/notify).
- **Important symbols/configuration:**  
  `cabinet_DllGetVersion`, `Extract`, callback set for `FDICreate`/`FDICopy`, `fdi_notify_extract`, `SESSION` operation flags (`EXTRACT_FILLFILELIST`, `EXTRACT_EXTRACTFILES`).
- **Dependencies:** Win32 file APIs, heap APIs, `shlwapi` `DllGetVersion`, FDI interfaces.
- **Integration role:** User-facing extraction wrapper around lower-level FDI engine; builds file lists, filters extraction, creates output directories/files, sets timestamps.
- **Risks:**  
  - `Extract` returns `S_OK` when destination directory does not exist (early exit), which can look like false success.  
  - Path handling is ANSI and manual; no long-path/Unicode robustness.  
  - Directory creation logic is iterative and could be brittle on malformed paths.
- **Study notes:** Good entry point for app-level behavior; then drill into `fdi.c` for decode semantics.

### FILE: `sources/gaming/wine/dlls/cabinet/compressapi.c`
- **Purpose:** Implements exported Windows Compression API surface (`CreateCompressor/Compress/...`) for this DLL.
- **Important symbols/configuration:** All functions currently `FIXME` stubs; `Compress`/`Decompress` perform raw memcpy passthrough and size checks.
- **Dependencies:** `compressapi.h`, Win32 error reporting.
- **Integration role:** Provides ABI compatibility for callers expecting Compression API symbols, but not actual compression algorithms.
- **Risks:** Behavioral mismatch: APIs report success/operate as identity transform, which can silently violate caller expectations.
- **Study notes:** Treat as compatibility scaffolding; not production-equivalent compression support yet.

### FILE: `sources/gaming/wine/dlls/cabinet/fci.c`
- **Purpose:** CAB **creation** engine (FCI): collects input files, compresses blocks, manages folders/cabinets/splits, writes CAB structures.
- **Important symbols/configuration:**  
  Internal `FCI_Int` state machine; temp-file staging; `compress_NONE` and `compress_MSZIP` (zlib); `fci_flush_folder`, `fci_flush_cabinet`, `write_cabinet`; endian helpers; checksum generation.
- **Dependencies:** zlib (`deflateInit2` etc.), Wine list utilities, callback-heavy FCI API contract.
- **Integration role:** Backs exported `FCICreate/FCIAddFile/FCIFlushFolder/FCIFlushCabinet/FCIDestroy`; supports spanning cabinets and folder thresholds.
- **Risks:**  
  - File/cab size edge cases called out in source (`>=2GB`/`>=4GB`) remain unresolved.  
  - Complex split-cabinet logic with many “should never happen” branches indicates fragile state transitions.  
  - Heavy dependence on callback correctness (open/read/write/seek/delete/status/getnextcab).
- **Study notes:** Follow lifecycle in order: `FCICreate` -> `FCIAddFile` -> flush paths -> `write_cabinet` -> `FCIDestroy`.

### FILE: `sources/gaming/wine/dlls/cabinet/fdi.c`
- **Purpose:** CAB **extraction/decompression** engine (FDI) with support for NONE, MSZIP, Quantum, and LZX, including multi-cab continuation.
- **Important symbols/configuration:**  
  `FDI_Int`, `fdi_decomp_state`, `FDI_read_entries`, `FDICopy`, `fdi_decomp`, decompressor init/decode paths (`QTMfdi_*`, `LZXfdi_*`, ZIP inflate helpers), `FDIIsCabinet` bug compatibility (`hasnext = FALSE`).
- **Dependencies:** Shared constants/macros from `cabinet.h`, caller-provided file/memory callbacks, Win32 error model.
- **Integration role:** Core worker used by `Extract` and by direct FDI consumers; parses cabinet metadata, emits notifications, manages block decode and file output.
- **Risks:**  
  - Large, stateful function paths (`FDICopy`, `fdi_decomp`) are hard to reason about and test.  
  - Known intentional compatibility bug (`FDIIsCabinet` always reports no next cabinet).  
  - TODO/FIXME notes around `fdintNEXT_CABINET`, enumeration callback, and truncation API indicate incomplete semantics.
- **Study notes:** For comprehension, separate concerns: (1) header parsing/notifications, (2) folder/file graph loading, (3) per-algorithm decode, (4) multi-cab continuation handling.

