# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftwinfnt.c

Source group: `group-013919-da78b0e9ddde`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftstroke.c`
- Purpose: Implements FreeType’s outline stroker, converting path segments into stroked border outlines (left/right) with caps, joins, and curve handling.
- Important symbols/configuration: `FT_StrokerRec`, `FT_StrokeBorderRec`, `FT_Stroker_*` API, `FT_Outline_GetInsideBorder/OutsideBorder`, thresholds `FT_SMALL_CONIC_THRESHOLD`, `FT_SMALL_CUBIC_THRESHOLD`, epsilon-based degeneracy checks, join/cap logic, miter limit handling.
- Dependencies: `ftstroke.h`, `fttrigon.h` (angles/vectors), `ftoutln.h`, internal memory/debug/object headers, external `ft_outline_glyph_class`.
- Integration role: Core geometry engine used by high-level APIs `FT_Glyph_Stroke` and `FT_Glyph_StrokeBorder`; parses `FT_Outline`, generates new stroked outlines, and exports via `FT_Outline`.
- Risks: Numerically delicate edge cases (very small segments, near-180° turns, wide-stroke negative sectors), potential instability in trigonometric/division-heavy branches, and strict validity assumptions for tag/contour consistency.
- Study notes: Read in order: border container helpers -> corner/cap logic (`inside`/`outside`) -> `LineTo/ConicTo/CubicTo` subdivision flow -> `ParseOutline` state machine -> glyph-level wrappers.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftsynth.c`
- Purpose: Provides synthetic style transforms for glyph slots: slant/oblique and embolden/weight adjustment.
- Important symbols/configuration: `FT_GlyphSlot_Oblique`, `FT_GlyphSlot_Slant`, `FT_GlyphSlot_Embolden`, `FT_GlyphSlot_AdjustWeight`; default oblique shear `0x0366A`; embolden defaults `0x0AAA`.
- Dependencies: `ftsynth.h`, `ftoutln.h`, `ftbitmap.h`, internal object/debug headers.
- Integration role: Post-load glyph mutation utility for clients needing faux italic/bold when real faces/styles are unavailable.
- Risks: Mutates metrics/advance in place; bitmap branch rounds to full pixels and has partial overflow guarding; behavior differs between outline and bitmap formats.
- Study notes: Focus on delta scaling (`ppem * delta / 1024`) and how metric fields are updated after geometry/bitmap changes.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftsystem.c`
- Purpose: Default low-level system interface for allocation and stream I/O in ANSI C environments.
- Important symbols/configuration: `ft_alloc/ft_realloc/ft_free`, `FT_Stream_Open`, `ft_ansi_stream_io`, `ft_ansi_stream_close`, `FT_New_Memory`, `FT_Done_Memory`; stream code gated by `FT_CONFIG_OPTION_DISABLE_STREAM_SUPPORT`.
- Dependencies: config headers, `ftstream.h`, `ftsystem.h`, `fterrors.h`, internal debug; wrappers around `ft_smalloc/ft_srealloc/ft_sfree`, `ft_fopen/fread/fseek/...`.
- Integration role: Foundation layer that supplies allocator callbacks and file-backed stream implementation used by higher FreeType loaders/parsers.
- Risks: Relies on C stdio semantics and `long`/`unsigned long` conversions; limited explicit seek/read error handling; rejects zero-sized resources as open failure.
- Study notes: Compare with platform overrides to understand what embedders can replace (memory, I/O, synchronization hooks mentioned in comments).

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/base/fttrigon.c`
- Purpose: Fixed-point CORDIC trigonometric/vector math for FreeType’s geometry code.
- Important symbols/configuration: `FT_TRIG_SCALE`, `FT_TRIG_SAFE_MSB`, `FT_TRIG_MAX_ITERS`, `ft_trig_arctan_table`, prenorm/downscale helpers, exported APIs (`FT_Cos/Sin/Tan/Atan2`, vector rotate/length/polarize/from_polar, `FT_Angle_Diff`).
- Dependencies: internal `ftobjs.h`, `ftcalc.h`, public `fttrigon.h`.
- Integration role: Shared math backend used heavily by stroking and outline operations where floating point is avoided.
- Risks: Precision/rounding artifacts are inherent; angle normalization loops and fixed-point scaling require careful bounds; behavior differs slightly with/without `FT_INT64`.
- Study notes: Track data flow `prenorm -> pseudo_rotate/polarize -> downscale`; this pattern explains most numeric safeguards.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/base/fttype1.c`
- Purpose: Exposes PostScript Type1/CFF-related face info through service dispatch.
- Important symbols/configuration: `FT_Get_PS_Font_Info`, `FT_Has_PS_Glyph_Names`, `FT_Get_PS_Font_Private`, `FT_Get_PS_Font_Value`; service lookup via `POSTSCRIPT_INFO`.
- Dependencies: internal service framework (`ftserv.h`, `svpsinfo.h`) and `ftobjs.h`.
- Integration role: Thin public API adapters that route requests to driver-provided PS info services.
- Risks: Returns `Invalid_Argument` when service/function pointer is missing; capability depends on active font driver.
- Study notes: Useful example of FreeType’s service-lookup pattern for optional driver features.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftutil.c`
- Purpose: Implements core memory utility wrappers and doubly-linked list primitives.
- Important symbols/configuration: memory funcs (`ft_mem_alloc/qalloc/realloc/qrealloc/free/dup/strdup/strcpyn`), list funcs (`FT_List_*`), overflow and invalid-argument guards.
- Dependencies: internal `ftmemory.h`, `ftobjs.h`, debug macros, public `ftlist.h`.
- Integration role: Shared utility substrate across FreeType modules for safe-ish allocation patterns and container operations.
- Risks: Correctness depends on caller-supplied counts/sizes and allocator callbacks; list API is non-owning except `FT_List_Finalize` path with destructor/free.
- Study notes: Pay attention to `q*` vs non-`q*` variants (`q*` do not zero-initialize new memory); check `Array_Too_Large` guard path in `ft_mem_qrealloc`.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftver.rc`
- Purpose: Windows VERSIONINFO resource script for FreeType library artifacts.
- Important symbols/configuration: `FT_VERSION 2,14,3,0`, `FT_VERSION_STR "2.14.3"`, `DLL_EXPORT` switch chooses `freetype.dll` vs `freetype.lib`.
- Dependencies: `windows.h` and Windows resource compiler.
- Integration role: Supplies file/product metadata embedded in Windows binaries.
- Risks: Version constants are manual and can drift from actual build version if not synchronized.
- Study notes: Keep this file aligned with FreeType release metadata and build-mode macros.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftwinfnt.c`
- Purpose: Public API bridge for retrieving Windows FNT header data from a face.
- Important symbols/configuration: `FT_Get_WinFNT_Header`; service lookup key `WINFNT`.
- Dependencies: `ftwinfnt.h`, internal objects/debug, service header `svwinfnt.h`.
- Integration role: Driver-agnostic API shim delegating to WINFNT-capable backends.
- Risks: Fails with `Invalid_Argument` when service unavailable; requires valid face/header pointers.
- Study notes: Another minimal service-dispatch wrapper; useful to compare with `fttype1.c`.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/base/md5.c`
- Purpose: Bundled fallback MD5 implementation (OpenSSL-compatible API) compiled when `HAVE_OPENSSL` is not set.
- Important symbols/configuration: `MD5_Init`, `MD5_Update`, `MD5_Final`, internal `body()` compression, round macros `F/G/H/H2/I`, `STEP`, endian/load macros `SET/GET`.
- Dependencies: local `md5.h`, `<string.h>`; conditional architecture fast path for x86/vax unaligned/little-endian access.
- Integration role: Provides digest support used by FreeType internals/builds without OpenSSL.
- Risks: MD5 is cryptographically broken for security-sensitive uses; comment notes potential strict-aliasing concerns in optimized `SET` path.
- Study notes: Algorithm is classic RFC1321 structure; read `Update` buffering and `Final` padding/length encoding for integration understanding.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/base/md5.h`
- Purpose: MD5 interface/type declarations with conditional OpenSSL passthrough.
- Important symbols/configuration: `#ifdef HAVE_OPENSSL` include path, fallback `MD5_CTX` layout, `MD5_u32plus`, three public function prototypes.
- Dependencies: OpenSSL headers when available; otherwise self-contained declarations.
- Integration role: Compile-time abstraction letting callers use one MD5 API regardless of backend.
- Risks: ABI/type expectations depend on compile-time branch; mixed builds must keep `HAVE_OPENSSL` consistent.
- Study notes: Small but important portability switch controlling whether local `md5.c` is active.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/base/rules.mk`
- Purpose: Base-layer build rules and source/object lists for FreeType make-based builds.
- Important symbols/configuration: `BASE_SRC`, `BASE_H`, `BASE_EXT_SRC/OBJ`, `BASE_OBJ_M`, `BASE_OBJ_S`, `BASE_COMPILE`; single-object (`ftbase.c`) and multi-object patterns.
- Dependencies: top-level make variables (`CC`, `ANSIFLAGS`, `BASE_DIR`, `FREETYPE_H`, etc.), optional `ftmac_c`, `BASE_EXTENSIONS`.
- Integration role: Defines how core base modules (including `fttrigon.c`, `ftutil.c`, and md5 headers/source dependency) are compiled and linked.
- Risks: Manual list maintenance can desync with actual source inclusion in `ftbase.c`; extension list correctness depends on external variable setup.
- Study notes: This file is the authoritative map of base compilation units for non-CMake/autotools make workflows.

