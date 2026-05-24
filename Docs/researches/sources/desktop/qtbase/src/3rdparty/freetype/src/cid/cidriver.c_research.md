# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/cid/cidriver.c

Source group: `group-013924-9756d3f741fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/cid/ciderrs.h`
- **Purpose:** Defines CID-module-specific error enum names by rebasing generic FreeType error macros.
- **Important symbols/configuration:** `FT_ERR_PREFIX` -> `CID_Err_`; `FT_ERR_BASE` -> `FT_Mod_Err_CID`; includes `fterrors.h` after macro setup.
- **Dependencies:** `freetype/ftmoderr.h`, `freetype/fterrors.h`.
- **Integration role:** Shared error namespace glue for all `src/cid/*` implementation files.
- **Risks:** Macro-order sensitive; wrong include order would generate wrong error symbol mappings.
- **Study notes:** This is declarative plumbing, not runtime logic.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/cid/cidgload.c`
- **Purpose:** Loads and decodes CID-keyed Type 1 glyph data into FreeType glyph slots.
- **Important symbols/configuration:** `cid_compute_fd_and_offsets`, `cid_load_glyph`, `cid_slot_load_glyph`; conditional paths for `FT_CONFIG_OPTION_INCREMENTAL` and `T1_CONFIG_OPTION_OLD_ENGINE`; `lenIV` controls decryption; `Glyph_Too_Big` retry path sets `scaled` forcing post-scale.
- **Dependencies:** CID face/dict/subrs data from loader; stream/frame APIs; PSAux decoder/decrypt services; outline transform/metrics APIs; FreeType driver flags.
- **Integration role:** Core per-glyph execution path used by driver class load callback (`cid_slot_load_glyph`).
- **Risks:** Corrupt offsets/lengths can trigger invalid reads (guarded, but sensitive); multiple decode engines increase behavioral complexity; incremental callback contracts can fail or return malformed data.
- **Study notes:** Track the dataflow: CIDMap entry -> FD select + charstring bytes -> subr setup -> decrypt -> parse -> metrics/outline scaling.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/cid/cidgload.h`
- **Purpose:** Public internal declarations for CID glyph loading helpers.
- **Important symbols/configuration:** Prototypes for `cid_slot_load_glyph` and `cid_compute_fd_and_offsets`; disabled `cid_face_compute_max_advance` block.
- **Dependencies:** `cidobjs.h` for CID types.
- **Integration role:** Interface boundary between glyph loader implementation and driver/object manager.
- **Risks:** Signature drift would break module-internal linkage.
- **Study notes:** Shows intended external callable surface of `cidgload.c`.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/cid/cidload.c`
- **Purpose:** Parses CID PostScript dictionaries, validates font tables/offsets, loads subroutines, and opens CID face data stream.
- **Important symbols/configuration:** `cid_get_offset`; keyword handlers (`cid_parse_font_matrix`, `parse_fd_array`, `parse_expansion_factor`, `parse_font_name`); `cid_parse_dict`; `cid_read_subrs`; `cid_hex_to_binary`; `cid_face_open`.
- **Dependencies:** PS parser field table machinery (`cidtoken.h` + T1 field APIs), stream APIs, PSAux decrypt, CID parser (`cidparse`), FreeType alloc/error macros.
- **Integration role:** Face bootstrap path called during `cid_face_init`; produces validated runtime structures (`font_dicts`, `subrs`, `cid_stream`, offsets).
- **Risks:** Complex parsing of semi-structured PostScript; malformed fonts can stress boundary checks; ad-hoc sanity clamps (e.g., BlueShift/Fuzz ranges) imply compatibility tradeoffs.
- **Study notes:** Most security-critical logic is here: offset bounds, multiplication overflow prechecks, subr map ordering checks.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/cid/cidload.h`
- **Purpose:** Declares CID loader struct and face-open/offset helper APIs.
- **Important symbols/configuration:** `CID_Loader` containing `CID_Parser` and `num_chars`; prototypes for `cid_get_offset`, `cid_face_open`.
- **Dependencies:** `ftstream.h`, `cidparse.h`.
- **Integration role:** Shared header used by face init and glyph loader logic.
- **Risks:** Minimal; mostly type/interface contract.
- **Study notes:** `num_chars` exists but is not central in shown code paths.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/cid/cidobjs.c`
- **Purpose:** Implements CID driver object lifecycle: slot, size, face, and driver init/done.
- **Important symbols/configuration:** `cid_slot_init/done`, `cid_size_init/done/request`, `cid_face_init/done`, `cid_driver_init/done`; default driver properties (`hinting_engine`, stem darkening params, random seed).
- **Dependencies:** `cidload`/`cidgload`; PSAux/PSHinter services; FreeType module interface and face metrics APIs.
- **Integration role:** Binds parsed font data to FreeType object model and runtime services; prepares face flags, naming, bbox/metrics defaults.
- **Risks:** Service discovery failures (`psaux` required); style-name heuristics may misclassify odd names; global hinter data tied to face index/dict assumptions.
- **Study notes:** `cid_face_init` is the top-level face constructor for this driver; compare with `t1cid_driver_class` hookups in `cidriver.c`.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/cid/cidobjs.h`
- **Purpose:** Declares CID-specific object handles/records and lifecycle function prototypes.
- **Important symbols/configuration:** `CID_SizeRec`, `CID_GlyphSlotRec` (`hint`, `scaled`, `x_scale`, `y_scale`); face/size/slot/driver function declarations.
- **Dependencies:** FreeType core object headers and Type1 internal types.
- **Integration role:** Structural contract consumed by driver class registration and module internals.
- **Risks:** ABI/layout sensitivity for internal driver structs.
- **Study notes:** Keeps CID-specific runtime state small; most heavy data is in `CID_FaceInfo` from FreeType internals.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/cid/cidparse.c`
- **Purpose:** Creates and tears down CID parser state; extracts PostScript section and locates binary `StartData`.
- **Important symbols/configuration:** `cid_parser_new`, `cid_parser_done`; scanning for `StartData`/`/sfnts`; hex/binary mode detection via `(Hex)` and length token.
- **Dependencies:** Stream frame/read APIs, PS parser funcs from PSAux, CID error macros.
- **Integration role:** First-stage format gate and data-slice preparation before dictionary parsing.
- **Risks:** Token scanning over raw stream is subtle; false positives in comments/strings are explicitly mitigated by second-pass “first real token” logic.
- **Study notes:** Rejects Type 11 (`/sfnts`) early; parser requires contiguous memory extraction of PS header section.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/cid/cidparse.h`
- **Purpose:** Defines `CID_Parser` struct and parser helper macro wrappers.
- **Important symbols/configuration:** `CID_Parser` fields (`postscript`, `data_offset`, `binary_length`, `num_dict`); macro adapters to PS parser funcs (`to_int`, `load_field`, etc.).
- **Dependencies:** `t1types.h`, `ftstream.h`, `psaux.h`.
- **Integration role:** Common parser contract used by `cidload.c` and parser implementation.
- **Risks:** Macro indirection can hide call sites during debugging.
- **Study notes:** Wrapper macros make CID code look domain-specific while delegating to generic PS parser backend.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/cid/cidriver.c`
- **Purpose:** Registers CID driver class and exposes FreeType service interfaces (PS name/info, CID info, properties).
- **Important symbols/configuration:** `cid_get_postscript_name`, `cid_ps_get_font_info`, `cid_get_ros`, `cid_get_cid_from_glyph_index`; `cid_services[]`; `t1cid_driver_class`.
- **Dependencies:** `cidobjs` lifecycle functions, `cidgload` helper, FreeType service headers, property service (`ps_property_set/get`).
- **Integration role:** Module entrypoint table that connects FreeType core to CID implementation callbacks.
- **Risks:** Service behavior assumptions (e.g., always CID-keyed) may not reflect ambiguous ROS cases; glyph-index-to-CID mapping intentionally limited for incremental fonts.
- **Study notes:** `t1cid_driver_class` is the authoritative wiring map for constructor/destructor/load callbacks.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/cid/cidriver.h`
- **Purpose:** Declares exported CID driver class symbol.
- **Important symbols/configuration:** `t1cid_driver_class`.
- **Dependencies:** `freetype/internal/ftdrv.h`.
- **Integration role:** Header-level linkage point for module build/registration.
- **Risks:** None beyond symbol consistency.
- **Study notes:** Pure declaration file.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/cid/cidtoken.h`
- **Purpose:** Defines dictionary keyword-to-struct-field mappings for CID/PostScript parsing.
- **Important symbols/configuration:** `T1_FIELD_*` macros mapping tokens like `CIDMapOffset`, `FDBytes`, `GDBytes`, `SubrMapOffset`, `lenIV`, `BlueValues`, `FontBBox`, etc., across `CID_FaceInfoRec`, `PS_FontInfoRec`, `CID_FaceDictRec`, `PS_PrivateRec`.
- **Dependencies:** Consumed by `cid_field_records` in `cidload.c` under Type1 parser field framework.
- **Integration role:** Central schema translating PostScript dictionary keys into in-memory FreeType structures.
- **Risks:** Schema mismatch with real-world fonts can break parsing; field-location macros must stay aligned with struct definitions.
- **Study notes:** Treat as the parser’s declarative grammar for known keys.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/cid/module.mk`
- **Purpose:** Registers CID driver in FreeType module-generation pipeline.
- **Important symbols/configuration:** `FTMODULE_H_COMMANDS += TYPE1CID_DRIVER`; emits `t1cid_driver_class` entry and description string.
- **Dependencies:** FreeType build system macros (`OPEN_DRIVER`, `ECHO_DRIVER`, etc.).
- **Integration role:** Ensures CID driver is discoverable in generated module tables.
- **Risks:** Build integration only; wrong macro invocation would omit driver at compile-time.
- **Study notes:** Complements `rules.mk` (compile rules) with module registration metadata.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/cid/rules.mk`
- **Purpose:** Defines build rules, sources, headers, and object lists for CID driver.
- **Important symbols/configuration:** `CID_DRV_SRC` (`cidparse.c`, `cidload.c`, `cidriver.c`, `cidgload.c`, `cidobjs.c`); single-object target `type1cid.c`; appends to `DRV_OBJS_S`/`DRV_OBJS_M`.
- **Dependencies:** FreeType make variables/toolchain flags.
- **Integration role:** Controls whether CID is built as monolithic or multi-object component.
- **Risks:** Incorrect dependency lists can cause stale builds or missing recompiles.
- **Study notes:** Useful for tracing compile inclusion order and feature packaging.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/cid/type1cid.c`
- **Purpose:** Single-object amalgamation unit for CID driver build mode.
- **Important symbols/configuration:** `#define FT_MAKE_OPTION_SINGLE_OBJECT`; directly includes all CID `.c` files.
- **Dependencies:** All CID implementation translation units.
- **Integration role:** Enables “single build” mode target referenced by `rules.mk`.
- **Risks:** Include-order coupling and macro side effects are concentrated here.
- **Study notes:** No new logic; packaging/compilation strategy file only.

