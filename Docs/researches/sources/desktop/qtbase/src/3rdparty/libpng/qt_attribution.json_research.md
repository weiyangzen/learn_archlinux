# Research: sources/desktop/qtbase/src/3rdparty/libpng/qt_attribution.json

Source group: `group-014011-c9dfaf3bff30`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/libpng/pngwio.c`

- **Purpose**: Write-path I/O abstraction for libpng. It routes output bytes/flush calls to user-provided callbacks or stdio defaults.
- **Important symbols/configuration**:
  - `png_write_data`: central dispatch to `png_ptr->write_data_fn`; hard-fails on NULL callback.
  - `png_default_write_data` (`PNG_STDIO_SUPPORTED`): `fwrite`-based default sink.
  - `png_flush` / `png_default_flush` (`PNG_WRITE_FLUSH_SUPPORTED`): optional flush layer.
  - `png_set_write_fn`: installs `io_ptr`, write/flush callbacks, defaulting logic under `PNG_STDIO_SUPPORTED`.
  - Safety guard: clears `read_data_fn` if both read+write get set on same `png_struct`.
- **Dependencies**: `pngpriv.h`, `png_struct` callback fields, `png_error/png_warning`, stdio (`fwrite`, `fflush`) behind feature flags.
- **Integration role**: Lowest I/O layer used by chunk-writing utilities (`pngwutil.c`) and all higher write APIs (`pngwrite.c`).
- **Risks**:
  - Custom callback misuse (wrong buffer mutability/partial writes) leads to corruption or fatal error.
  - `io_ptr` type mismatch if default stdio path is used with non-`FILE*`.
- **Study notes**: This is the main extension point for non-file outputs (memory, sockets, custom streams) via `png_set_write_fn`.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/libpng/pngwrite.c`

- **Purpose**: High-level write pipeline and public write APIs: metadata emission, row/image writing, finalize, compression tuning, simplified write helpers.
- **Important symbols/configuration**:
  - Metadata/chunk sequencing: `png_write_info_before_PLTE`, `png_write_info`, `png_write_end`.
  - Unknown chunk policy: `write_unknown_chunks` + `png_handle_as_unknown` behavior gates.
  - Row/image flow: `png_write_rows`, `png_write_image`, `png_write_row` (interlace pass gating, transforms, filter selection hook).
  - Lifecycle: `png_create_write_struct[_2]`, `png_destroy_write_struct`, internal `png_write_destroy`.
  - Filter/compression tuning APIs: `png_set_filter`, `png_set_compression_*`, text compression variants.
  - Simplified API path (`PNG_SIMPLIFIED_WRITE_SUPPORTED`): `png_image_write_to_memory/stdio/file` with internal format conversion (`png_write_image_16bit`, `png_write_image_8bit`).
- **Dependencies**:
  - Calls into `pngwutil.c` for chunk/IDAT mechanics and row start/finish/filter logic.
  - Calls into `pngwtran.c` for write transforms.
  - zlib (`deflate` settings via struct fields), time APIs (`gmtime`), stdio/errno for simplified file writers.
- **Integration role**: Orchestrator between user-facing API and low-level chunk/compression/transform machinery.
- **Risks**:
  - Complex compile-time feature matrix can silently downgrade behavior (warnings instead of capability).
  - Unknown-chunk handling has documented TODO/weirdness around unsafe-to-copy defaults.
  - Simplified conversion paths include premultiplied-alpha unpremultiply logic; edge-case precision/rounding behavior matters.
  - Stateful mode flags (`PNG_WROTE_*`, `PNG_HAVE_IDAT`, etc.) must stay consistent; misuse order triggers hard errors.
- **Study notes**: Read with `pngwutil.c` side-by-side; many “public API” calls are thin orchestration around internal chunk/compression primitives.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/libpng/pngwtran.c`

- **Purpose**: Per-row pixel transformation stage for writers before filtering/compression.
- **Important symbols/configuration**:
  - Transform kernels: `png_do_pack`, `png_do_shift`, `png_do_write_swap_alpha`, `png_do_write_invert_alpha`.
  - Dispatcher: `png_do_write_transformations` executes transforms in a fixed order based on `png_ptr->transformations` bits.
  - Optional user hook: `png_set_write_user_transform_fn` path (`PNG_WRITE_USER_TRANSFORM_SUPPORTED`).
- **Dependencies**: `png_row_info`, transform flags in `png_struct`, shared helpers (`png_do_bgr`, `png_do_invert`, `png_do_swap`, `png_do_strip_channel`) from broader libpng internals.
- **Integration role**: Called from `png_write_row` (in `pngwrite.c`) after interlace compaction and before filter selection.
- **Risks**:
  - Transform ordering is semantically significant; wrong flag combinations can produce unexpected output.
  - In-place byte shuffling paths for 8/16-bit formats are error-prone if row metadata is inconsistent.
- **Study notes**: Best studied as a flag-driven pipeline; map each `PNG_TRANSFORM_*` API call to the exact branch here.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/libpng/pngwutil.c`

- **Purpose**: Core internal writer utilities: chunk framing/CRC, IHDR/ancillary chunk emitters, IDAT deflate streaming, row filter heuristics, row/interlace progression.
- **Important symbols/configuration**:
  - Chunk I/O primitives: `png_write_chunk_header/data/end`, `png_write_complete_chunk`, `png_write_chunk`.
  - Deflate ownership/config: `png_deflate_claim`, `png_compress_IDAT`, `png_free_buffer_list`, optional `optimize_cmf`.
  - Header/state init: `png_write_IHDR`, `png_write_PLTE`, many ancillary chunk writers (`gAMA`, `sRGB`, `iCCP`, `tEXt/zTXt/iTXt`, `pHYs`, `tIME`, etc.).
  - Row lifecycle: `png_write_start_row`, `png_write_finish_row`, `png_do_write_interlace`.
  - Filter chooser: `png_write_find_filter` + `SUB/UP/AVG/PAETH` setup routines using minimum-sum heuristic.
- **Dependencies**: zlib (`deflate*`), CRC helpers, many png core macros/types/flags, write callback path via `png_write_data`.
- **Integration role**: Shared internal engine used by `pngwrite.c`; this file contains most of the format-correctness-critical write logic.
- **Risks**:
  - Compression stream ownership (`zowner`) misuse causes internal contention; code has release-vs-dev divergence (warning vs error).
  - Filter heuristic is performance-sensitive; incorrect buffer allocation/state swap impacts compression ratio or correctness.
  - Numerous chunk length/range checks prevent malformed output; missing a check here would be security-relevant.
- **Study notes**: If auditing correctness/security, prioritize `png_compress_IDAT`, chunk length checks, and mode-flag transitions around `PNG_HAVE_IDAT/PNG_AFTER_IDAT`.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/libpng/qt_attribution.json`

- **Purpose**: Qt third-party attribution/metadata record for bundled libpng.
- **Important symbols/configuration**:
  - Declares `Version: 1.6.58`, source URL, PURL/CPE identifiers.
  - `QtUsage`: used by Qt `qpng` image plugin; configurable via `-system-libpng`/`-no-libpng`.
  - `SecurityCritical: true` marks elevated review/maintenance sensitivity.
  - License fields: `Libpng AND libpng-2.0` plus copyright list.
- **Dependencies**: Consumed by Qt’s attribution/compliance tooling (not runtime image encode path).
- **Integration role**: Compliance, SBOM-style identification, and security/process metadata for Qt’s vendored libpng.
- **Risks**:
  - Version/identifier drift can break compliance or vulnerability tracking.
  - `SecurityCritical: true` implies downstream patch cadence matters.
- **Study notes**: Keep this in sync with the actual vendored libpng snapshot and Qt build configuration choices (`system` vs bundled).

