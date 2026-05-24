# Research: sources/gaming/wine/dlls/mspatcha/mspatcha_main.c

Source group: `group-019118-36edffb67443`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/mspatcha/Makefile.in`
- **Purpose:** Build config for Wine’s `mspatcha.dll` (PatchAPI implementation).
- **Important symbols/config:** `MODULE=mspatcha.dll`, `IMPORTLIB=mspatcha`, `EXTRADLLFLAGS=-Wb,--prefer-native`, version metadata, source list (`lzxd_dec.c`, `mspatcha_main.c`, `pa19.c`).
- **Dependencies:** Wine DLL build system conventions; links against whatever `patchapi.h`/Win32 APIs require via source files.
- **Integration role:** Defines the module boundary and compilation units for the whole PatchAPI DLL.
- **Risks:** `--prefer-native` can bias toward native override behavior at runtime; source omissions here would silently remove functionality.
- **Study notes:** Entry point for understanding what is shipped vs. stubbed: only 3 C units implement all exports.

### `sources/gaming/wine/dlls/mspatcha/lzxd_dec.c`
- **Purpose:** Core LZXD decompressor used by PA19 patch streams.
- **Important symbols/config:** `struct LZXD_dec` state machine; Huffman constants/tables; `decode_lzxd_stream()` public entry; block decoders (`decode_lzxd_block`, `copy_uncompressed`), distance decoders (`decode_dist_verbatim`, `decode_dist_aligned`), E8 reversal (`reverse_e8_transform`).
- **Dependencies:** `patchapi.h` types (`PPATCH_PROGRESS_CALLBACK`), Wine debug macros, `lzxd_dec.h` window limits; C runtime (`malloc`, `memcpy`, etc.).
- **Integration role:** Called from `pa19.c` after header parsing/old-file preprocessing; produces patched payload region.
- **Risks:** Complex bitstream/Huffman logic is corruption-sensitive; TODO notes missing interleaved decoding; alignment heuristics (`align_16_or_maybe_advance_anyway`) are intentionally heuristic and may fail on rare streams.
- **Study notes:** Error path maps decode issues to `ERROR_PATCH_DECODE_FAILURE`; window size is inferred from `predef_size + output_size` and `large_window` flag, not serialized explicitly.

### `sources/gaming/wine/dlls/mspatcha/lzxd_dec.h`
- **Purpose:** Public interface for LZXD decoder unit.
- **Important symbols/config:** `MAX_NORMAL_WINDOW` (8 MiB), `MAX_LARGE_WINDOW` (32 MiB), `decode_lzxd_stream(...)` signature.
- **Dependencies:** Win32/Wine scalar and callback types (`DWORD`, `BYTE`, `PPATCH_PROGRESS_CALLBACK`).
- **Integration role:** Contract consumed by `pa19.c` to invoke decompression with progress callback.
- **Risks:** Window constants constrain supported patch scenarios; mismatch with PA19 expectations would surface as unsupported/decode failures.
- **Study notes:** Keep aligned with `pa19.c` interleave checks and patch flags (`PATCH_OPTION_USE_LZX_LARGE`).

### `sources/gaming/wine/dlls/mspatcha/mspatcha.spec`
- **Purpose:** Export table for `mspatcha.dll` stdcall APIs.
- **Important symbols/config:** Exports Apply/Test APIs, buffer/handle/file variants, signature/normalization APIs.
- **Dependencies:** Must match implementations in `mspatcha_main.c` and ordinals/signatures expected by Windows apps.
- **Integration role:** ABI surface exposed to consumers; dispatches into implemented core or stubs.
- **Risks:** Signature mismatch breaks compatibility; several exported functions are intentionally stubbed in C, so callers may get `ERROR_CALL_NOT_IMPLEMENTED`.
- **Study notes:** Useful checklist for feature completeness vs. Windows PatchAPI.

### `sources/gaming/wine/dlls/mspatcha/mspatcha_main.c`
- **Purpose:** User-facing API wrappers and ANSI/Unicode/handle/buffer entrypoints for PatchAPI.
- **Important symbols/config:** `strdupAW` converter; `ApplyPatch*`/`TestApplyPatch*` wrappers; stubs for `GetFilePatchSignature*` and `NormalizeFileForPatchSignature`.
- **Dependencies:** Win32 APIs (`MultiByteToWideChar`, `SetLastError`), internal PA19 handlers from `pa19.h`.
- **Integration role:** Thin translation layer from exported ABI to `apply_patch_to_file*` internals.
- **Risks:** Large functionality gap: signature and normalization APIs unimplemented; TODO notes missing 32-bit executable special processing and interleaved decode handling.
- **Study notes:** Wrapper behavior mirrors Windows quirks (e.g., preserving/setting last error semantics in buffer APIs).

### `sources/gaming/wine/dlls/mspatcha/pa19.c`
- **Purpose:** PA19 patch container parser, old-file matching/validation, retained/ignored range handling, and orchestration of LZXD decode + output writing.
- **Important symbols/config:**  
  - Header parsing: `read_header`, VLI decoders (`read_uvli`, `read_svli`), magic `PA19_FILE_MAGIC`.  
  - Matching/CRC: `find_matching_old_file`, `compute_zero_crc32`, `compute_target_crc32`.  
  - Patch application: `apply_patch_to_file_by_buffers`, `apply_patch_to_file_by_handles`, `apply_patch_to_file`.
  - Supported flags gate: `PATCH_OPTION_SUPPORTED_FLAGS`.
- **Dependencies:** `RtlComputeCrc32`, file/memory mapping APIs, `VirtualAlloc/VirtualFree`, `lzxd_dec.h` decoder.
- **Integration role:** Core engine behind almost all non-stubbed exports in `mspatcha_main.c`.
- **Risks:**  
  - Explicit unsupported path for 32-bit executable special processing (`unknown_count != 0` -> package unsupported).  
  - Interleaved LZXD not supported for large old files requiring it.  
  - Header parsing correctness is critical; CRC hack check can expose subtle parse bugs.
- **Study notes:** Pipeline is: parse header -> pick matching old-file entry by CRC with zeroed regions -> prepare combined decode buffer -> decode stream -> reapply retained ranges -> verify target CRC -> emit output/time metadata.

### `sources/gaming/wine/dlls/mspatcha/pa19.h`
- **Purpose:** Internal PA19 API declarations shared with wrapper layer.
- **Important symbols/config:** Prototypes for buffer/handle/file patch-apply functions and options/progress/test-header parameters.
- **Dependencies:** Win32/PatchAPI types (`HANDLE`, `FILETIME`, `PATCH_PROGRESS_CALLBACK`, `BOOL`, `DWORD`).
- **Integration role:** Defines internal call contract between `mspatcha_main.c` and `pa19.c`.
- **Risks:** Signature drift would break wrapper-to-core calls and error propagation behavior.
- **Study notes:** `test_header_only` parameter is the mechanism used by “TestApply” paths to validate applicability without producing output.

