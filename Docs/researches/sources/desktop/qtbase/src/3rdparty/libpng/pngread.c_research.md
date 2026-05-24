# Research: sources/desktop/qtbase/src/3rdparty/libpng/pngread.c

Source group: `group-014008-dec85ba39d20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/libpng/pngread.c`

**Purpose**
- Core libpng read pipeline: initializes read structs, parses PNG chunks, reads/deinterlaces/filters rows, applies transforms, and exposes both classic and simplified read APIs (`png_read_*`, `png_image_*`).

**Important symbols/configuration**
- Entry points: `png_create_read_struct(_2)`, `png_read_info`, `png_read_update_info`, `png_read_row(s)`, `png_read_image`, `png_read_end`, `png_destroy_read_struct`.
- Simplified API: `png_image_begin_read_from_stdio/file/memory`, `png_image_finish_read`, plus internal safe callbacks (`png_safe_execute` flow).
- State/mode flags used heavily: `PNG_HAVE_IHDR`, `PNG_HAVE_IDAT`, `PNG_AFTER_IDAT`, `PNG_FLAG_ROW_INIT`, `PNG_FLAG_ZSTREAM_ENDED`, benign/app warning flags.
- Transform controls: `PNG_TRANSFORM_*` bits in `png_read_png`; runtime setters like `png_set_expand`, `png_set_scale_16`, `png_set_alpha_mode_fixed`, `png_set_background_fixed`, `png_set_rgb_to_gray_fixed`, `png_set_interlace_handling`.
- Feature gates via macros: `PNG_SEQUENTIAL_READ_SUPPORTED`, `PNG_SIMPLIFIED_READ_SUPPORTED`, `PNG_READ_INTERLACING_SUPPORTED`, `PNG_HANDLE_AS_UNKNOWN_SUPPORTED`, `PNG_MNG_FEATURES_SUPPORTED`, etc.

**Dependencies**
- Internal libpng subsystems from `pngpriv.h`: chunk dispatch, row filter/inflate path, transform engine, gamma/colorspace logic, unknown chunk policy, safe error-execution wrappers.
- zlib: explicit `inflateEnd(&png_ptr->zstream)` and IDAT decompression flow.
- libc: `memcpy`, `memset`, stdio in simplified stdio readers, `fopen/fclose`, `strerror(errno)`.

**Integration role**
- This is the high-level read orchestrator above lower-level chunk/transform helpers.
- Bridges public API contracts to internal staged processing:
  1. Header/chunk parsing (`png_read_info`)
  2. Transform setup (`png_read_update_info` or simplified-format setup)
  3. Row/whole-image decode (`png_read_row(s)/png_read_image`)
  4. Trailing chunk handling (`png_read_end`)
  5. Cleanup (`png_destroy_read_struct` / `png_image_free`).
- Simplified API path adds guarded execution, stride/size checks, format conversion, colormap synthesis, and background/alpha composition policy.

**Risks**
- Complexity and many compile-time branches increase regression risk in less-tested feature combinations.
- Interlace + transform interactions are fragile; code contains explicit local-buffer workarounds to avoid overflow and ordering bugs.
- Gamma/colorspace handling is nuanced; comments note known historical edge cases and workarounds (e.g., rgb-to-gray + compose + gamma double-correction path).
- Safety depends on strict state invariants (`mode`, row init flags, transformed pixel depth consistency); violations become hard errors.
- Memory ownership is broad (multiple conditional buffers/tables); destruction order correctness is critical.

**Study notes**
- Read this file as three strata: classic sequential API, convenience `png_read_png`, then simplified `png_image_*`.
- Track `png_ptr->mode`, `png_ptr->flags`, and interlace `pass/row_number` to understand control flow.
- For simplified API, follow `png_image_finish_read` dispatch:
  - colormap path: `png_image_read_colormap` -> `png_image_read_colormapped`
  - direct path: `png_image_read_direct` plus local fallback helpers.
- Comments include valuable rationale for security/perf behavior (chunk skipping) and bug/CVE-era mitigations.

---

## `sources/desktop/qtbase/src/3rdparty/libpng/pngrio.c`

**Purpose**
- Central input abstraction for libpng read side: invokes configured read callback, provides default stdio reader, and installs custom read function/context.

**Important symbols/configuration**
- `png_read_data`: internal funnel used by decode logic; errors if no callback installed.
- `png_default_read_data` (`PNG_STDIO_SUPPORTED`): `fread`-based implementation, throws `"Read Error"` on short read.
- `png_set_read_fn`: public API to set `io_ptr` + `read_data_fn`; defaults to stdio reader when available and `read_data_fn==NULL`.
- Cross-mode guardrails: if write callback exists, it is cleared with warning; flush callback cleared when write-flush is enabled.

**Dependencies**
- `pngpriv.h` types/macros and error/warning machinery.
- stdio (`fread`, `FILE*`) when `PNG_STDIO_SUPPORTED`.

**Integration role**
- Low-level I/O seam used by higher-level readers (including logic in `pngread.c`).
- Enables embedding libpng into non-stdio environments (memory, custom streams, network wrappers) without modifying core decode code.

**Risks**
- Callback contract correctness is caller-critical: wrong `io_ptr` or short/incorrect reads surface as decode errors.
- Mixed read/write callback state can cause misuse; function mitigates by nulling write hooks but relies on caller discipline.
- Default reader treats any short read as fatal; no retry semantics.

**Study notes**
- This file is intentionally minimal: policy is “all reads go through one function pointer”.
- Pair with call sites in read pipeline to see how often and with what chunk sizes callbacks are invoked.
- For custom backends, `png_set_read_fn` + strict callback error signaling (`png_error`) is the required integration pattern.

