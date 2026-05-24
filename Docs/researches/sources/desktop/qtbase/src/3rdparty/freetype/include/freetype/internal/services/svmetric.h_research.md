# Research: sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/internal/services/svmetric.h

Source group: `group-013911-b2fecc6faf71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/internal/services/svbdf.h`
- **Purpose:** Declares internal BDF service contract for charset metadata and BDF properties.
- **Important symbols/config:** `FT_SERVICE_ID_BDF` (`"bdf"`), callbacks `FT_BDF_GetCharsetIdFunc`, `FT_BDF_GetPropertyFunc`, service struct `FT_Service_BDFRec`, constructor macro `FT_DEFINE_SERVICE_BDFRec`.
- **Dependencies:** `ftbdf.h` (`BDF_PropertyRec`), `ftserv.h` (service macros/types).
- **Integration role:** Driver exposes this service so higher-level APIs can query BDF charset registry/encoding and named properties.
- **Risks:** Output pointer lifetime depends on face/driver internals; property-name mismatches and unsupported properties must be handled via `FT_Error`.
- **Study notes:** Map this to the public BDF API entrypoints and see which modules publish `"bdf"`.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/internal/services/svcfftl.h`
- **Purpose:** Internal CFF table-loader service, including variable-font blend helpers.
- **Important symbols/config:** `FT_SERVICE_ID_CFF_LOAD` (`"cff-load"`), callbacks for standard encoding lookup, private dict load, FD select access, blend vector check/build; `FT_Service_CFFLoadRec`; `FT_DEFINE_SERVICE_CFFLOADREC`.
- **Dependencies:** `ftserv.h`, `cfftypes.h` (`CFF_Font`, `CFF_SubFont`, `CFF_FDSelect`, `CFF_Blend`).
- **Integration role:** Shared CFF operations used by modules needing low-level CFF parsing/blending without duplicating logic.
- **Risks:** NDV/vector length and `vsindex` consistency are critical; wrong blend vector handling can corrupt glyph metrics/outlines.
- **Study notes:** Trace callers that use `"cff-load"` in CFF/CFF2 variable-font paths.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/internal/services/svcid.h`
- **Purpose:** Declares CID-font introspection service.
- **Important symbols/config:** `FT_SERVICE_ID_CID` (`"CID"`); callbacks for ROS (`registry/order/supplement`), “internally CID-keyed” flag, glyph-index→CID mapping; `FT_Service_CIDRec`; `FT_DEFINE_SERVICE_CIDREC`.
- **Dependencies:** `ftserv.h`.
- **Integration role:** Lets CID-capable drivers expose metadata queried by CID-related public/internal APIs.
- **Risks:** Returned string pointers and CID mapping validity depend on face data quality.
- **Study notes:** Verify how ROS data is surfaced to clients and fallback behavior on non-CID faces.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/internal/services/svfntfmt.h`
- **Purpose:** Defines the font-format name service identifiers/constants.
- **Important symbols/config:** `FT_SERVICE_ID_FONT_FORMAT` (`"font-format"`), string constants like `FT_FONT_FORMAT_TRUETYPE`, `FT_FONT_FORMAT_CFF`, etc.
- **Dependencies:** `ftserv.h`.
- **Integration role:** Drivers provide a constant format-name string used by format query APIs.
- **Risks:** Pure string contract; inconsistency in naming breaks consumers relying on exact tokens.
- **Study notes:** Check where format strings are compared (must stay stable for compatibility).

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/internal/services/svgldict.h`
- **Purpose:** Service for glyph-name lookup and reverse name→index mapping.
- **Important symbols/config:** `FT_SERVICE_ID_GLYPH_DICT`, callbacks `get_name` and optional `name_index`; `FT_Service_GlyphDictRec`; `FT_DEFINE_SERVICE_GLYPHDICTREC`.
- **Dependencies:** `ftserv.h`.
- **Integration role:** Backs APIs that need PostScript-style glyph names/charmap building.
- **Risks:** `name_index` is explicitly optional; callers must null-check and handle truncated output buffers in `get_name`.
- **Study notes:** Confirm buffer semantics and error codes used by each driver implementation.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/internal/services/svgxval.h`
- **Purpose:** Internal validation service contracts for TrueTypeGX/AAT (`gx`) and classic kern tables.
- **Important symbols/config:** `FT_SERVICE_ID_GX_VALIDATE`, `FT_SERVICE_ID_CLASSICKERN_VALIDATE`, callback types `gxv_validate_func`, `ckern_validate_func`, service structs `GXvalidate` and `CKERNvalidate`.
- **Dependencies:** `ftgxval.h` (GX validate constants), `ftvalid.h` (validator infra).
- **Integration role:** Validator modules register these services for table integrity checking before use.
- **Risks:** Validation flag misuse or wrong table-length parameters can cause incomplete validation or false failures.
- **Study notes:** Compare with OpenType validator service (`svotval.h`) to understand coverage split.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/internal/services/svkern.h`
- **Purpose:** Defines kerning service focused on track kerning retrieval.
- **Important symbols/config:** `FT_SERVICE_ID_KERNING`, callback `FT_Kerning_TrackGetFunc`, service struct `Kerning`.
- **Dependencies:** `ftserv.h`, `tttables.h`.
- **Integration role:** Optional per-driver service for APIs needing track kerning by size/degree.
- **Risks:** Unit interpretation (`FT_Fixed`, point size, degree) must match caller expectations.
- **Study notes:** Distinguish track kerning here from pair kerning APIs elsewhere.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/internal/services/svmetric.h`
- **Purpose:** Service contract for OpenType metrics variation tables (`HVAR`, `VVAR`, `MVAR`).
- **Important symbols/config:** `FT_SERVICE_ID_METRICS_VARIATIONS`; many adjust callbacks (`hadvance`, side bearings, vertical origin), plus `metrics_adjust` and `size_reset`; `FT_Service_MetricsVariationsRec`; constructor macro.
- **Dependencies:** `ftserv.h`.
- **Integration role:** Central hook for applying variation deltas to advances/bearings/global metrics during load/size changes.
- **Risks:** Per-glyph adjust functions mutate output values in-place; missing reset/adjust sequencing can yield stale metrics.
- **Study notes:** Study call order between variation-coordinate changes and these adjustment hooks.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/internal/services/svmm.h`
- **Purpose:** Primary Multiple Masters / GX variable-font internal service interface.
- **Important symbols/config:** `FT_SERVICE_ID_MULTI_MASTERS`; broad callback set for MM data fetch/set, var design/blend coords, named instances, weight vectors, PS name construction, item variation store/delta map lifecycle, blend lifecycle; `FT_Service_MultiMastersRec`; `FT_DEFINE_SERVICE_MULTIMASTERSREC`.
- **Dependencies:** `ftmm.h`, `ftserv.h`, `ftmmtypes.h`.
- **Integration role:** Shared backbone for variable-font coordinate management and delta computation across modules.
- **Risks:** Sentinel `FT_Error` value `-1` is special for “no coordinate change” (nonstandard); many ownership/lifecycle-sensitive pointers (`coords`, `mm_var`, var-store objects).
- **Study notes:** This is a high-value hub; trace who calls `get_var_blend`/`done_blend` and var-store load/free pairs.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/internal/services/svotval.h`
- **Purpose:** OpenType layout table validation service contract.
- **Important symbols/config:** `FT_SERVICE_ID_OPENTYPE_VALIDATE`; `otv_validate_func` returning table buffers for `BASE/GDEF/GPOS/GSUB/JSTF`; service struct `OTvalidate`.
- **Dependencies:** `ftotval.h`, `ftvalid.h`.
- **Integration role:** Plugs validator backend into API that verifies OpenType tables.
- **Risks:** Caller must manage returned buffers and requested flags correctly; misuse can leak or skip needed validation.
- **Study notes:** Compare required memory ownership with gx validation service semantics.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/internal/services/svpfr.h`
- **Purpose:** Internal PFR metrics/kerning/advance service.
- **Important symbols/config:** `FT_SERVICE_ID_PFR_METRICS`; callbacks `get_metrics`, `get_kerning`, `get_advance`; service struct `PfrMetrics`.
- **Dependencies:** `ftpfr.h`, `ftserv.h`.
- **Integration role:** Exposes PFR-specific metric retrieval to shared API layer.
- **Risks:** Scale outputs and outline/metrics flags must be interpreted consistently; limited to PFR-capable faces.
- **Study notes:** Check interaction with generic metrics paths when PFR service is absent.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/internal/services/svpostnm.h`
- **Purpose:** Service for retrieving PostScript font name.
- **Important symbols/config:** `FT_SERVICE_ID_POSTSCRIPT_FONT_NAME`; callback `FT_PsName_GetFunc`; service struct `PsFontName`; constructor macro.
- **Dependencies:** `ftserv.h`.
- **Integration role:** Supports APIs exposing PS font names from compatible drivers.
- **Risks:** Service callback itself should be non-null, but callback may return `NULL` when name unavailable; returned string lifetime is tied to face.
- **Study notes:** Validate null handling in callers to avoid dereference issues.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/internal/services/svprop.h`
- **Purpose:** Module-level property get/set service contract.
- **Important symbols/config:** `FT_SERVICE_ID_PROPERTIES`; callbacks `set_property` and `get_property` with module/property/value abstraction; `FT_Service_PropertiesRec`; constructor macro.
- **Dependencies:** (implicitly FreeType core types/macros via included umbrella headers; this header itself has no direct include).
- **Integration role:** Enables dynamic configuration of module behavior through property names.
- **Risks:** String property parsing (`value_is_string`) and type safety are runtime-only; bad property names/types return errors.
- **Study notes:** Identify which modules publish this service and their accepted property keys.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/internal/services/svpscmap.h`
- **Purpose:** PostScript charmap utility service: glyph-name/unicode conversion and PS unicode cmap helpers.
- **Important symbols/config:** `FT_SERVICE_ID_POSTSCRIPT_CMAPS`; name lookup callbacks; `PS_UniMap`, `PS_UnicodesRec`; init/index/next callbacks; standard/expert encoding tables in `FT_Service_PsCMapsRec`; constructor macro.
- **Dependencies:** `ftobjs.h` (`FT_CMapRec`, memory/core internals).
- **Integration role:** Shared implementation hooks for Type1/CFF-style glyph-name-based cmap construction and traversal.
- **Risks:** Glyph-name memory ownership via `PS_GetGlyphNameFunc`/`PS_FreeGlyphNameFunc` contract is easy to misuse; unicode variant bit usage (`bit 31`) needs careful handling.
- **Study notes:** Follow `unicodes_init` and cmap iteration code paths for lifecycle and performance characteristics.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/internal/services/svpsinfo.h`
- **Purpose:** PostScript font info/private-dict service contract.
- **Important symbols/config:** `FT_SERVICE_ID_POSTSCRIPT_INFO`; callbacks for `PS_FontInfoRec`, `PS_FontExtraRec`, glyph-name availability, private dict, and generic dict value fetch (`PS_Dict_Keys`); `FT_Service_PsInfoRec`; constructor macro.
- **Dependencies:** `ftserv.h`, `t1types.h`.
- **Integration role:** Lets PS-family drivers expose structured font dictionary data to APIs/tools.
- **Risks:** `ps_get_font_value` is generic and index/length sensitive; callers must provide correctly sized buffers.
- **Study notes:** Useful for deep Type1/CID inspection tooling; map key coverage by driver.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/internal/services/svsfnt.h`
- **Purpose:** SFNT table access service for load/get/info operations.
- **Important symbols/config:** `FT_SERVICE_ID_SFNT_TABLE`; callbacks `load_table`, `get_table`, `table_info`; `FT_Service_SFNT_TableRec`; constructor macro.
- **Dependencies:** `ftserv.h`, `tttables.h`.
- **Integration role:** Underpins APIs like `FT_Load_Sfnt_Table`, `FT_Get_Sfnt_Table`, `FT_Sfnt_Table_Info`.
- **Risks:** Buffer length/offset management is caller-sensitive; `get_table` returns internal pointers with lifetime constraints.
- **Study notes:** Critical bridge between public SFNT API and driver internals.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/internal/services/svttcmap.h`
- **Purpose:** Extra TrueType/sfnt cmap metadata service (beyond generic `FT_CharMap`).
- **Important symbols/config:** `FT_SERVICE_ID_TT_CMAP`; `TT_CMapInfo` (`language`, `format`), `TT_CMap_Info_GetFunc`; `FT_Service_TTCMapsRec`; constructor macro.
- **Dependencies:** `ftserv.h`, `tttables.h`.
- **Integration role:** Supports `FT_Get_TT_CMap_Info` style queries for cmap format/language.
- **Risks:** Format-specific interpretation is versioned by OpenType specs; unsupported/unknown formats must be handled.
- **Study notes:** Useful for diagnosing cmap selection behavior across platform encodings.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/internal/services/svtteng.h`
- **Purpose:** Service exposing current TrueType engine type.
- **Important symbols/config:** `FT_SERVICE_ID_TRUETYPE_ENGINE`; service struct `TrueTypeEngine` with field `FT_TrueTypeEngineType engine_type`.
- **Dependencies:** `ftserv.h`, `ftmodapi.h`.
- **Integration role:** Backs engine-type query API (`FT_Get_TrueType_Engine_Type`).
- **Risks:** Static capability reporting; callers must not assume feature parity solely from engine enum.
- **Study notes:** Check where this impacts hinting/interpreter-path decisions.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/internal/services/svttglyf.h`
- **Purpose:** TrueType `glyf` table location lookup service.
- **Important symbols/config:** `FT_SERVICE_ID_TT_GLYF`; callback `TT_Glyf_GetLocationFunc(face, gindex, psize)` returning offset; service struct `TTGlyf`; constructor macro.
- **Dependencies:** `ftserv.h`, `tttables.h`.
- **Integration role:** Provides low-level glyph data offset/size access for TT-specific consumers.
- **Risks:** Invalid glyph index or malformed `loca/glyf` tables can produce unsafe offsets if not validated upstream.
- **Study notes:** Pair with SFNT load service to understand full glyph extraction flow.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/internal/services/svwinfnt.h`
- **Purpose:** Windows FNT/FONT header access service.
- **Important symbols/config:** `FT_SERVICE_ID_WINFNT` (`"winfonts"`); callback `FT_WinFnt_GetHeaderFunc`; service struct `WinFnt`.
- **Dependencies:** `ftserv.h`, `ftwinfnt.h`.
- **Integration role:** Enables retrieval of `FT_WinFNT_HeaderRec` for FNT/FON faces.
- **Risks:** Only valid on winfnt-compatible faces; callers must branch on face format/service presence.
- **Study notes:** Inspect winfnt driver implementation for exact header field population and error behavior.

