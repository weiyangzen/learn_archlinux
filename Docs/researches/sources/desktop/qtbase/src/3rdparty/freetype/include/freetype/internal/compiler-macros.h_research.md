# Research: sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/internal/compiler-macros.h

Source group: `group-013909-48954fe01302`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `autohint.h`
- **Purpose:** Defines the internal high-level interface for FreeType’s auto-hinter, especially global-hint caching and glyph auto-hint loading.
- **Important symbols/config:** `FT_AutoHinter`, `FT_AutoHinter_GlobalGetFunc`, `...GlobalDoneFunc`, `...GlobalResetFunc`, `...GlyphLoadFunc`, `FT_AutoHinter_InterfaceRec`, `FT_DECLARE/DEFINE_AUTOHINTER_INTERFACE`.
- **Dependencies:** `freetype/freetype.h`; interface consumed via internal library/module structures.
- **Integration role:** Lets the library call hinter implementations uniformly and optionally persist expensive face-level hint data across `FT_Done_Face`.
- **Risks:** Ownership is manual for `global_hints` (must call `done_global_hints`); stale globals if variation coords change without `reset_face`; `load_glyph` semantics rely on driver behavior with `FT_LOAD_NO_SCALE`.
- **Study notes:** Read with `ftobjs.h` (`FT_LibraryRec.auto_hinter`) and autofit module implementation for lifecycle flow.

## `cffotypes.h`
- **Purpose:** Declares OpenType/CFF-specific runtime object wrappers used by the CFF driver.
- **Important symbols/config:** `CFF_Face` (`TT_Face` alias), `CFF_SizeRec` (`strike_index` sentinel `0xFFFFFFFF`), `CFF_GlyphSlotRec` (`hint`, `scaled`, scales), `CFF_InternalRec` (`PSH_Globals` arrays), `CFF_Transform`.
- **Dependencies:** `ftobjs.h`, `cfftypes.h`, `tttypes.h`, `svpscmap.h`, `pshints.h`.
- **Integration role:** Bridges SFNT/TT face infrastructure with CFF-specific size/slot/internal hint state.
- **Risks:** Fixed-size `subfonts[CFF_MAX_CID_FONTS]`; sentinel-based strike validity can be mishandled; scaling/hint flags must stay coherent with slot metrics.
- **Study notes:** Compare field usage against CFF loader/glyph code to see when `scaled` vs `x_scale/y_scale` are authoritative.

## `cfftypes.h`
- **Purpose:** Core internal type system for CFF/CFF2 parsing, dictionary storage, charstrings/subrs, CID support, and variation/blend machinery.
- **Important symbols/config:** `CFF_IndexRec`, `CFF_EncodingRec`, `CFF_CharsetRec`, `CFF_VStoreRec`, `CFF_BlendRec`, `CFF_FontRecDictRec`, `CFF_PrivateRec`, `CFF_FDSelectRec`, `CFF_SubFontRec`, `CFF_FontRec`, `CFF_MAX_CID_FONTS`.
- **Dependencies:** `freetype.h`, `t1tables.h`, `ftserv.h`, `svpscmap.h`, `pshints.h`, `t1types.h`.
- **Integration role:** Shared data backbone for CFF parser/decoder, PS hinter integration, PS names service, and variation processing.
- **Risks:** Heavy pointer ownership/lifetime complexity (INDEX bytes, string pools, subrs pointers); blend cache invariants (`usedBV`, `lastVsindex`) are easy to violate; large structs with versioned fields increase ABI/internal consistency pressure.
- **Study notes:** Track allocation/free paths for `*_index`, `strings/string_pool`, and blend buffers before changing parser logic.

## `compiler-macros.h`
- **Purpose:** Cross-compiler portability macros for linkage, visibility, callback declarations, fallthrough annotations, and safe statement macros.
- **Important symbols/config:** `FALL_THROUGH`, `FT_BEGIN_STMNT/FT_END_STMNT`, `FT_DUMMY_STMNT`, `FT_UINT_TO_POINTER`, `FT_TYPEOF`, `FT_LOCAL/FT_BASE/FT_EXPORT_DEF`, `FT_CALLBACK_DEF`, `FT_CALLBACK_TABLE`.
- **Dependencies:** `freetype/config/public-macros.h`.
- **Integration role:** Foundational include used across internal headers/sources to normalize compiler behavior and symbol exposure.
- **Risks:** Wrong macro choice can break C/C++ linkage or hidden-visibility assumptions; platform-conditional branches are easy to regress.
- **Study notes:** Understand `FT_MAKE_OPTION_SINGLE_OBJECT` effects before refactoring symbol declarations.

## `ftcalc.h`
- **Purpose:** Internal arithmetic toolkit for fixed-point math, overflow-safe integer ops, matrix/vector helpers, and bit utilities.
- **Important symbols/config:** `ADD_* / SUB_* / MUL_* / NEG_*` overflow-marking macros, optional inline `FT_MulFix` (64-bit or asm), `FT_MulDiv_No_Round`, matrix/vector scaled transforms, `FT_Vector_NormLen`, `FT_MSB`, `FT_Hypot`, `FT_SqrtFixed`.
- **Dependencies:** `freetype.h`, `compiler-macros.h`; compile-time CPU/compiler feature checks.
- **Integration role:** Shared math substrate for rasterization, hinting, transforms, outline operations, and glyph metrics computations.
- **Risks:** Architecture-specific asm paths are brittle; macros are side-effect sensitive; sanitizer-safe overflow wrappers must not be replaced casually.
- **Study notes:** When debugging numeric issues, first verify which `FT_MulFix` path (asm/64-bit/C fallback) is active.

## `ftdebug.h`
- **Purpose:** Internal tracing, logging, assertion, panic, and error-throw infrastructure.
- **Important symbols/config:** `FT_DEBUG_LOGGING`, `FT_DEBUG_LEVEL_TRACE/ERROR`, `FT_TRACE0..7`, `FT_ERROR`, `FT_ASSERT`, `FT_THROW`, trace component enum from `fttrace.h`, logging callbacks/tag helpers.
- **Dependencies:** `ft2build.h`, config header, `freetype.h`, `compiler-macros.h`; optional `dlg` headers and `ftlogging.h`.
- **Integration role:** Uniform diagnostics layer across modules, with per-component runtime trace levels.
- **Risks:** `FT_COMPONENT` must be set correctly per source; macro behavior changes drastically by build flags; global logging handlers/trace arrays imply global state concerns.
- **Study notes:** Inspect `ftdebug.c` for actual output routing, trace enable/disable behavior, and callback threading expectations.

## `ftdrv.h`
- **Purpose:** Defines the internal font driver class interface and callback contracts.
- **Important symbols/config:** `FT_Driver_ClassRec`, init/done/load/request/select callback typedefs, `FT_DECLARE_DRIVER`, `FT_DEFINE_DRIVER`.
- **Dependencies:** `freetype/ftmodapi.h`, `compiler-macros.h`.
- **Integration role:** Primary contract every font driver module implements for face/size/slot lifecycle and glyph loading.
- **Risks:** `load_glyph` is mandatory; object size or callback mismatches can corrupt memory; optional callbacks must still align with base-layer fallback assumptions.
- **Study notes:** Compare instantiated driver classes in each module to understand which responsibilities are delegated to core vs driver.

## `ftgloadr.h`
- **Purpose:** Internal glyph loader abstraction to accumulate outlines/subglyphs, especially for composites.
- **Important symbols/config:** `FT_SubGlyphRec`, `FT_GlyphLoadRec` (`base`/`current`), `FT_GlyphLoaderRec`, check macros (`FT_GLYPHLOADER_CHECK_*`), lifecycle API (`New/Reset/Rewind/Prepare/Add`).
- **Dependencies:** `freetype.h`, `compiler-macros.h`.
- **Integration role:** Shared outline assembly engine used by slot loaders in multiple drivers.
- **Risks:** Capacity growth and pointer stability must be respected; incorrect `Prepare/Add` sequencing can corrupt outline/subglyph state.
- **Study notes:** Read implementation for how base/current are merged and how extra point tables are managed.

## `fthash.h`
- **Purpose:** Internal hash table API for string/integer-keyed mappings.
- **Important symbols/config:** `FT_Hashkey`, `FT_HashnodeRec`, `FT_HashRec`, init/free/insert/lookup/iterator functions, no-overwrite variants.
- **Dependencies:** `freetype/freetype.h`.
- **Integration role:** Utility container used by PS-related parsers/decoders (e.g., subr remapping caches).
- **Risks:** `size_t data` is typeless payload; key/data ownership is caller-defined; collision/load-factor behavior depends on implementation details not shown here.
- **Study notes:** Check `fthash.c` for probing/rehash strategy before using in new performance-sensitive paths.

## `ftmemory.h`
- **Purpose:** Centralized memory allocation/reallocation/free and memory utility macro layer for FreeType internals.
- **Important symbols/config:** `FT_SET_ERROR`, `FT_OFFSET`, C++-safe `FT_ASSIGNP`, debug-memory instrumentation (`FT_DEBUG_INNER`), `ft_mem_*` alloc APIs, high-level macros (`FT_NEW`, `FT_ALLOC`, `FT_RENEW_ARRAY`, `FT_FREE`, `FT_STRDUP`, `FT_DUP`).
- **Dependencies:** `ft2build.h`, config header, `fttypes.h`, `compiler-macros.h`.
- **Integration role:** Standardizes allocation patterns, error propagation (`error` local), and debug hooks across the codebase.
- **Risks:** Many macros require implicit locals (`memory`, `error`); quick alloc/realloc variants leave memory uninitialized; misuse of count/size can still overflow if not using typed array helpers correctly.
- **Study notes:** Follow established allocation idioms in `ftobjs.c`/parsers to avoid cleanup leaks and error-path inconsistencies.

## `ftmmtypes.h`
- **Purpose:** Internal type definitions for OpenType/GX item variation stores and delta index maps.
- **Important symbols/config:** `FT_ItemVarDelta`, `GX_ItemVarDataRec`, `GX_AxisCoordsRec`, `GX_VarRegionRec`, `GX_ItemVarStoreRec`, `GX_DeltaSetIdxMapRec`.
- **Dependencies:** relies on core FT scalar types (via prior includes in includers).
- **Integration role:** Shared representation for variation deltas consumed by MM/variation services and table parsers.
- **Risks:** `outerIndex/innerIndex` and region indices require strict bounds checking; mixed delta widths (`longWords`) complicate decoding correctness.
- **Study notes:** Compare with `ttgxvar` and CFF variation structs to understand cross-format variation handling patterns.

## `ftobjs.h`
- **Purpose:** Main internal object model header for library/modules/drivers/faces/sizes/slots/renderers plus key utility macros.
- **Important symbols/config:** internal structs (`FT_Face_InternalRec`, `FT_GlyphSlot_InternalRec`, `FT_Size_InternalRec`, `FT_ModuleRec`, `FT_DriverRec`, `FT_LibraryRec`), cmap class interfaces, module/renderer/glyph/driver definition macros, many casting/flag utility macros.
- **Dependencies:** broad: rendering/sizes/lcdfilter/public headers + internal memory/gloader/driver/autohint/service/calc.
- **Integration role:** Architectural hub tying together lifecycle, service lookup, renderer selection, glyph slot management, and module registration.
- **Risks:** High coupling and macro indirection hide invariants; ownership flags (`FT_GLYPH_OWN_*`) and refcount semantics must be preserved; changes here ripple widely.
- **Study notes:** Treat as top-level map; pair with `ftobjs.c` and `ftinit.c` for concrete creation/destruction and module wiring behavior.

## `ftpsprop.h`
- **Purpose:** Internal callbacks to get/set PostScript driver properties.
- **Important symbols/config:** `ps_property_set`, `ps_property_get` (`FT_BASE_CALLBACK`), `value_is_string`.
- **Dependencies:** `freetype/freetype.h`.
- **Integration role:** Property bridge used by PS-family drivers/modules and external property APIs/environment property support.
- **Risks:** Untyped `void*` property values and string/non-string mode can mismatch expected driver-side type.
- **Study notes:** Cross-reference property names and handlers in CFF/Type1/CID driver sources.

## `ftrfork.h`
- **Purpose:** Accessor API for embedded Mac resource forks and rule-based location guessing.
- **Important symbols/config:** `FT_RACCESS_N_RULES`, `FT_RFork_Ref`, optional guessing enum/table machinery (`FT_CONFIG_OPTION_GUESSING_EMBEDDED_RFORK`), APIs `FT_Raccess_Guess`, `...Get_HeaderInfo`, `...Get_DataOffsets`.
- **Dependencies:** `ftobjs.h` (library/stream internals).
- **Integration role:** Enables loading font resources stored in classic fork formats and platform-specific wrapper files.
- **Risks:** Guessing heuristics may return invalid candidates; malformed map/data offsets need strict validation; caller must free returned offsets per contract.
- **Study notes:** Use trace component `raccess` when diagnosing legacy Macintosh font loading failures.

## `ftserv.h`
- **Purpose:** Internal service discovery and caching framework for module-provided interfaces.
- **Important symbols/config:** `FT_FACE_FIND_SERVICE`, `FT_FACE_FIND_GLOBAL_SERVICE`, `FT_ServiceDescRec`, `FT_DEFINE_SERVICEDESCREC1..10`, `ft_service_list_lookup`, `FT_ServiceCacheRec`, `FT_FACE_LOOKUP_SERVICE`, `FT_SERVICE_UNAVAILABLE`.
- **Dependencies:** `compiler-macros.h`; uses module/service APIs defined elsewhere (`ft_module_get_service`).
- **Integration role:** Decouples modules by string-identified services and avoids repeated lookups via per-face caches.
- **Risks:** Silent `NULL` on ID mismatch can mask integration bugs; cache sentinel logic must remain consistent; C++ casting variants need care.
- **Study notes:** Audit service IDs and cache fields together when adding new service interfaces.

## `ftstream.h`
- **Purpose:** Internal stream abstraction and binary parsing utilities (frames, endian reads, buffered cursor operations).
- **Important symbols/config:** frame op enums/macros (`FT_Frame_Op`, `FT_FRAME_*`), byte extraction macros (`FT_PEEK/NEXT/GET/READ_*`), stream APIs (`FT_Stream_New/Seek/Read/EnterFrame/...`), convenience wrappers (`FT_STREAM_*`, `FT_FRAME_*`).
- **Dependencies:** `ft2build.h`, `ftsystem.h`, `ftobjs.h`.
- **Integration role:** Core parsing substrate for virtually all font table readers.
- **Risks:** Macros depend on implicit locals (`stream`, `error`); `FT_GET_*` uses frame cursor, not `stream->pos`; nested frames are prohibited; incorrect seek/frame pairing causes hard-to-find bugs.
- **Study notes:** The PEEK/NEXT/GET/READ behavior table is essential; enforce consistent frame enter/exit in parser code reviews.

## `fttrace.h`
- **Purpose:** Canonical list of trace component identifiers used to generate trace enums/names.
- **Important symbols/config:** `FT_MAX_TRACE_LEVEL_LENGTH`, many `FT_TRACE_DEF(...)` entries grouped by subsystem/module.
- **Dependencies:** Included by `ftdebug.h` under `FT_TRACE_DEF` macro expansion.
- **Integration role:** Provides stable component namespace for runtime trace level filtering and logging tags.
- **Risks:** Adding/removing entries affects enum ordering and diagnostics expectations; length macro assumptions should stay aligned.
- **Study notes:** Map component names to source files for targeted tracing during debugging sessions.

## `ftvalid.h`
- **Purpose:** Validation framework for font table sanity checks with structured levels and non-local error exit.
- **Important symbols/config:** `FT_ValidationLevel` (`DEFAULT/TIGHT/PARANOID`), `FT_ValidatorRec`, `ft_validator_init`, `ft_validator_error`, `FT_INVALID_*` macros, warning that `ft_validator_run` is broken.
- **Dependencies:** config stdlib (`ft_jmpbuf`), `compiler-macros.h`, `FT_THROW`.
- **Integration role:** Used by validators (OTV/GXV/etc.) to perform bounds/format checks and abort quickly on corruption.
- **Risks:** `setjmp/longjmp` flow can bypass cleanup if code is not structured carefully; validator base/limit misuse leads to false negatives/positives.
- **Study notes:** Prefer explicit validator init + guarded parsing patterns; avoid relying on `ft_validator_run`.

## `psaux.h`
- **Purpose:** Large internal PostScript auxiliary interface: parsers, token/field descriptors, builders/decoders (T1/CFF/PS), AFM parser hooks, and exported PSAux service table.
- **Important symbols/config:** `PS_DriverRec`, `PS_TableRec/Funcs`, token and field enums/records (`T1_TokenType`, `T1_FieldType`, `T1_FieldRec` + `T1_FIELD_*` macros), parser/builder/decoder structs (`PS_ParserRec`, `PS_Builder`, `PS_Decoder`, `T1_*`, `CFF_*`), `PSAux_ServiceRec`.
- **Dependencies:** `ftobjs.h`, `t1types.h`, `fthash.h`, `tttypes.h`, `svpscmap.h`, `cfftypes.h`, `cffotypes.h`.
- **Integration role:** Shared plumbing layer used by Type1/CID/CFF drivers, charstring interpreters, and PS-related services.
- **Risks:** Complex state machines with raw pointers and fixed stack/depth limits (`*_MAX_OPERANDS`, `*_MAX_SUBRS_CALLS`); multiple compile-time paths (old/new engines) raise maintenance risk; hint and blend state interactions are delicate.
- **Study notes:** Best entry point is `PSAux_ServiceRec` to see callable surface, then drill into parser/token macros and decoder execution contexts separately.

