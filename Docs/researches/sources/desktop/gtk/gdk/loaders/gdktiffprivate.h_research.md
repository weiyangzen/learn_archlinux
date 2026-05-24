# Research: sources/desktop/gtk/gdk/loaders/gdktiffprivate.h

Source group: `group-010471-a21ee3493bf0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gdk/loaders/gdkjpeg.c`
- **Purpose:** In-memory JPEG codec bridge between `GBytes` and `GdkTexture` using libjpeg; decode to GDK memory textures and encode textures back to JPEG bytes.
- **Important symbols/config:**
  - `struct error_handler_data`, `fatal_error_handler()`, `output_message_handler()` implement libjpeg error routing via `setjmp/longjmp`.
  - `JPEG_MEM_DEST_USES_SIZE_T` handles libjpeg API type differences for `jpeg_mem_dest` size parameter.
  - `convert_cmyk_to_rgba()` post-processes CMYK decode path.
  - `gdk_load_jpeg()` supports `JCS_GRAYSCALE`, `JCS_RGB`, `JCS_CMYK`; assigns `GDK_COLOR_STATE_SRGB`; decode memory cap `1GB`.
  - `gdk_save_jpeg()` converts texture to `GDK_MEMORY_R8G8B8`, quality fixed at `75`, encode memory cap `300MB`.
- **Dependencies:** libjpeg (`jpeglib.h`, `jerror.h`), GLib/GObject, GDK texture builder/downloader, GDK color state, profiler hooks.
- **Integration role:** Loader/saver implementation used by higher-level format dispatch; produces canonical `GdkTexture` objects and `GBytes` payloads for JPEG I/O.
- **Risks/quirks:**
  - `gdk_save_jpeg()` sets custom error handlers, then overwrites `info.err` with a plain `jpeg_error_mgr`; this can bypass custom `setjmp` error behavior.
  - CMYK conversion correctness depends on libjpeg CMYK semantics; can be fragile for Adobe/YCCK variants.
  - Encoding path has fixed quality and no metadata/color-profile write support.
  - `input` variable in saver is unused/dead.
- **Study notes:** Verify upstream call graph for error propagation expectations; compare CMYK handling against gdk-pixbuf/libjpeg-turbo behavior for edge files.

### `sources/desktop/gtk/gdk/loaders/gdkjpegprivate.h`
- **Purpose:** Private JPEG loader interface and lightweight signature sniffing.
- **Important symbols/config:**
  - `JPEG_SIGNATURE` (`0xFF 0xD8`).
  - `gdk_load_jpeg()`, `gdk_save_jpeg()`.
  - `gdk_is_jpeg()` checks leading bytes.
- **Dependencies:** `GBytes`, `GdkTexture`.
- **Integration role:** Header used by loader registry/dispatcher for type detection and function linkage.
- **Risks/quirks:** Signature check is minimal (SOI only), so non-JPEG data sharing prefix could pass sniffing and fail later in decoder.
- **Study notes:** Good candidate to pair with stronger validation in dispatcher if false-positive cost matters.

### `sources/desktop/gtk/gdk/loaders/gdkpng.c`
- **Purpose:** PNG codec path with richer format handling (8/16-bit), color-state extraction/embedding, and text metadata round-trip.
- **Important symbols/config:**
  - `png_io` + `png_read_func`/`png_write_func` for in-memory I/O.
  - `png_simple_error_callback()` uses `longjmp`; Windows `sigsetjmp` compatibility macros.
  - Color handling:
    - `gdk_png_get_color_state()` reads `cICP` (native or custom chunk parser for older libpng) and `sRGB` fallback.
    - `gdk_png_set_color_state()` writes `cICP` (or unknown chunk fallback) and optionally `sRGB` chunk.
  - `gdk_load_png()` normalizes palette/gray/tRNS/interlace, maps PNG type/depth to `GdkMemoryFormat`, preserves text chunks into `options`.
  - `gdk_save_png()` maps many `GdkMemoryFormat` variants into PNG-compatible canonical formats (`RGB/RGBA/GRAY/GRAY_ALPHA`, 8/16-bit), writes optional text metadata.
- **Dependencies:** libpng, GLib, GDK memory layout/texture/downloader, GDK color state, profiler.
- **Integration role:** Main high-fidelity lossless path for PNG with metadata and color-state awareness, feeding/from generic `GdkTexture` APIs.
- **Risks/quirks:**
  - Several early returns in load path can skip cleanup (`png_destroy_*`, color-state unref) if not guarded carefully.
  - Save path uses `png_destroy_read_struct` in write-side error branches (likely cleanup typo).
  - ICC profile path is stubbed (`#if 0`), so color management is primarily `cICP/sRGB`-based.
  - Color-state fallback assumptions may flatten nuanced source color intent to sRGB.
- **Study notes:** Review error-path resource hygiene and `png_destroy_*` correctness; inspect downstream expectations for `options` text key/value encoding.

### `sources/desktop/gtk/gdk/loaders/gdkpngprivate.h`
- **Purpose:** Private PNG loader interface and signature sniffing helper.
- **Important symbols/config:**
  - `PNG_SIGNATURE` (`\x89PNG` prefix).
  - `gdk_load_png()`, `gdk_save_png()`.
  - `gdk_is_png()` prefix check.
- **Dependencies:** `GBytes`, `GdkTexture`, optional `GHashTable` metadata map.
- **Integration role:** Dispatch-facing contract for PNG codec.
- **Risks/quirks:** Prefix-only sniffing can accept truncated/corrupt streams; full validation deferred to libpng.
- **Study notes:** Keep in mind `options` doubles as metadata transport channel (text chunks).

### `sources/desktop/gtk/gdk/loaders/gdktiff.c`
- **Purpose:** TIFF codec emphasizing faithful round-trip of many internal `GdkMemoryFormat` values; fallback decode for non-native TIFF layouts.
- **Important symbols/config:**
  - `TiffIO` and `tiff_io_*` callbacks for `TIFFClientOpen` in-memory read/write.
  - Global libtiff handlers: `TIFFSetWarningHandler`, `TIFFSetErrorHandler`.
  - `format_data[]`: exhaustive mapping from `GdkMemoryFormat` to TIFF tag tuple (`bits/sample`, `samples/pixel`, `sample_format`, alpha semantics, photometric).
  - `gdk_save_tiff()` writes uncompressed scanlines (`COMPRESSION_NONE`, `PLANARCONFIG_CONTIG`).
  - `gdk_load_tiff()` attempts exact native format match; otherwise `load_fallback()` via `TIFFReadRGBAImageOriented`.
- **Dependencies:** libtiff, GLib, GDK texture downloader/memory layout/texture, color state, profiler.
- **Integration role:** High-coverage internal archival/interchange path for texture formats that PNG/JPEG cannot preserve without conversion.
- **Risks/quirks:**
  - Save is uncompressed, so output size and I/O cost can be large.
  - TIFF color/profile metadata is not mapped to GDK color states on load (native path uses sRGB).
  - Fallback path allocates `width*height*4` directly; large-image pressure and overflow safety rely on upstream limits.
  - TIFF warning/error handlers are process-global in libtiff; potential cross-thread/global side effects.
  - Loader reads directory `0` only (no multi-page traversal).
- **Study notes:** Verify whether uncompressed output is intentional policy; evaluate adding profile propagation and optional compression flags.

### `sources/desktop/gtk/gdk/loaders/gdktiffprivate.h`
- **Purpose:** Private TIFF loader API and byte-order-aware signature detection.
- **Important symbols/config:**
  - `TIFF_SIGNATURE1` (`MM\0*`) and `TIFF_SIGNATURE2` (`II*\0`).
  - `gdk_load_tiff()`, `gdk_save_tiff()`.
  - `gdk_is_tiff()` accepts either endian signature.
- **Dependencies:** `GBytes`, `GdkTexture`.
- **Integration role:** Type sniff + function declarations for loader dispatch.
- **Risks/quirks:** Signature-only sniffing does not validate IFD structure; malformed streams are deferred to libtiff error paths.
- **Study notes:** Endian dual-signature handling is correct and necessary for TIFF.

