# Research: sources/gaming/wine/dlls/gdi32/Makefile.in

Source group: `group-018842-e7deb54cec15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/gdi32/Makefile.in`
- **Purpose:** Build definition for `gdi32.dll` in Wine, including core DC/EMF/text/object modules and Uniscribe shaping components.
- **Important configuration:**
  - `MODULE = gdi32.dll`, `IMPORTLIB = gdi32`, `EXTRADEFS = -D_GDI32_`.
  - `IMPORTS = user32 advapi32 win32u` and `DELAYIMPORTS = winspool` (print/spool path loaded lazily).
  - `SOURCES` includes `dc.c`, `emfdc.c`, text/render/object files, and `uniscribe/*` sources.
- **Dependencies and role:** Establishes that GDI32 user-mode wrappers depend on USER/ADVAPI and `win32u` syscall bridge; print stack is optional at load time via delayed `winspool`.
- **Risks/notes:** Delay-loading `winspool` means print code paths must handle runtime absence/failure robustly; source list shows broad responsibility (stateful DC ops + text shaping), so regressions can be cross-cutting.

## `sources/gaming/wine/dlls/gdi32/dc.c`
- **Purpose:** Main Win32 GDI Device Context API layer: validates `HDC`, updates client-side `DC_ATTR`, forwards to `NtGdi*`, integrates metafile recording and printer/spool flow.
- **Important symbols/configuration:**
  - `get_dc_attr()` is the central guard (`NTGDI_OBJ_DC` type check + disabled check).
  - Driver loading: `drivers` list + `driver_section` lock, `load_driver()`, `create_driver()`, `get_driver_name()`.
  - Print state: `struct print`, flags (`CALL_START_PAGE`, `CALL_END_PAGE`, `WRITE_DEVMODE`, `BANDING`), `dc_attr->print`.
  - Spool read helper state: `struct spool_handle` + EMF spool record ids (`EMRI_*`).
  - API families implemented: DC creation/reset/deletion, mapping/transforms, drawing primitives, blits, clip/path ops, text/layout/color state, doc/page lifecycle.
- **Dependencies:**
  - Kernel/user bridges: extensive `NtGdi*` and `NtUser*`.
  - Metafile modules: `METADC_*` and `EMFDC_*` hooks.
  - Print/spool: `OpenPrinterW`, `StartDocPrinterW`, `ResetPrinterW`, `ReadPrinter`, `WritePrinter`, `StartPagePrinter`/`EndPagePrinter` via helper calls.
  - Driver/plugin-like path via `wine_driver_open_dc`.
- **Integration role:** This is the dispatch hub: for nearly every GDI entrypoint, it coordinates three paths in order: metafile DC special-case, EMF recording mirror, then real `NtGdi` execution; print DCs add auto-page-start behavior and spool packaging.
- **Risks:**
  - Large mutable state surface (`DC_ATTR`, print flags) can desync across `StartDoc/StartPage/EndPage/ResetDC`.
  - Mixed return conventions (`BOOL`/`INT`/`GDI_ERROR`/`SP_ERROR`) and legacy compatibility behaviors are easy to break.
  - Driver loading and global list locking are concurrency-sensitive.
  - Some stubs/FIXMEs (`NamedEscape`, `DrawEscape`, `GdiIsPlayMetafileDC`, display uniqueness) signal incompleteness.
- **Study notes:**
  - Trace one end-to-end path first: `CreateDCW` (printer) -> `StartDocW` -> drawing call (`BitBlt`) -> `EndPage` -> `EndDoc`.
  - Then map common wrapper pattern: validate -> optional `METADC_*` -> optional `EMFDC_*` -> `NtGdi*`.
  - Compare `Escape/ExtEscape` handling with printer flags to understand implicit page transitions.

## `sources/gaming/wine/dlls/gdi32/emfdc.c`
- **Purpose:** Enhanced Metafile recorder for GDI operations; builds EMR records, tracks EMF header/handles/palette/bounds, and supports EMF spool document/page packaging.
- **Important symbols/configuration:**
  - Core state: `struct emf` (`ENHMETAHEADER`, handle table, palette cache, temp DC pen/brush, path mode, optional backing file).
  - Record helpers: `aligned_size()`, `pad_record()`, `emfdc_record()`, `emfdc_update_bounds()`.
  - Object lifecycle: `emfdc_add_handle/find/delete_object`, plus creation/select helpers for brush/pen/font/palette.
  - Geometry/data encoding: short-point optimization (`*_16` records), point bounds computation, DIB parsing/validation (`emf_parse_user_bitmapinfo`, `is_valid_dib_format`).
  - Spool pipeline: `spool_start_doc`, `spool_start_page`, `spool_end_page`, `spool_end_doc`, `spool_abort_doc`.
- **Dependencies:**
  - Consumes live DC state through `DC_ATTR` and calls back into GDI (`GetObject`, `GetDIBits`, transforms, caps).
  - Cooperates with `dc.c` via `EMFDC_*` hooks and spool helpers.
  - Uses `NtGdi*` internals for region data, path-to-region, transform snapshots.
- **Integration role:** Acts as the “recording mirror” beneath `dc.c`: when EMF mode is active, every significant state or drawing call emits EMR records while normal rendering may proceed separately. Also serializes per-page EMF blobs to spool streams with optional devmode records.
- **Risks:**
  - High complexity in variable-size record construction; overflow/size/alignment bugs are a key hazard.
  - Correct bounds updates are critical for playback/clipping correctness.
  - Object-handle tracking must stay consistent with `GDI_hdc_using_object` callbacks to avoid stale references/leaks.
  - Some areas explicitly approximate native behavior (`FIXME` comments around pattern pens/PLGBLT bounds/etc.).
- **Study notes:**
  - Start with lifecycle functions: `CreateEnhMetaFileW` -> recording helpers -> `emf_eof` -> `CloseEnhMetaFile`.
  - Then inspect one complex raster path (`EMFDC_StretchDIBits`/`EMFDC_MaskBlt`) for size/buffer discipline patterns.
  - Review spool functions together with `dc.c` `StartDoc/StartPage/EndPage` to understand print EMF handoff.

