# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-directwrite-shape.cc

Source group: `group-013962-14171814dfcc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-cff2-interp-cs.hh`
- **Purpose:** CFF2 charstring interpreter environment/opset extensions, especially variable-font blending (`blend`, `vsindex`) on top of shared CFF interpreter infrastructure.
- **Important symbols:** `blend_arg_t` (number + stored deltas), `cff2_cs_interp_env_t` (coords, IVS, region scalars cache), `cff2_cs_opset_t::process_blend/process_vsindex`, `blend_deltas()`.
- **Dependencies:** `hb-cff-interp-cs-common.hh`, `CFF2ItemVariationStore`, HarfBuzz vector/atomic alloc primitives.
- **Integration role:** Connects CFF2 var-store math into glyph charstring execution; invoked by templated `cs_interpreter_t` alias.
- **Risks:** Silent allocation-failure paths set interpreter error; disabled checks (`#if 0`) leave blended subr/vsindex validation relaxed; blend behavior differs when coords absent (stores deltas vs resolves).
- **Study notes:** Track lifecycle of cached scalar vectors (`acquire/release`) and one-time `seen_blend`/`seen_vsindex` semantics for correctness.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-common.cc`
- **Purpose:** Core runtime implementations for common HarfBuzz types/APIs: tags, directions, languages, scripts, version helpers, feature/variation parsing, color channel wrappers, allocator wrappers.
- **Important symbols:** `hb_tag_*`, `hb_direction_*`, lock-free language intern pool (`langs`, `lang_find_or_insert`), `hb_script_get_horizontal_direction`, parsers (`parse_tag`, `parse_feature_*`, `parse_one_variation`), locale lazy loader for numeric formatting.
- **Dependencies:** `hb.hh`, `hb-machinery.hh`, atomics, locale helpers (`newlocale`, `hb_uselocale`), allocator backends (`hb_*_impl`).
- **Integration role:** Shared low-level API surface used by almost all HarfBuzz clients and internal modules.
- **Risks:** Locale default fetch notes thread-unsafety of `setlocale`; parser permissiveness/edge cases (`-1` cast tricks) can surprise callers; language pool is process-global and only reclaimed at exit.
- **Study notes:** Useful anchor file for string-to-struct conversion behavior and canonicalization rules (especially BCP47 normalization map).

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-common.h`
- **Purpose:** Public declarations/macros for common HarfBuzz datatypes and API contracts.
- **Important symbols:** scalar types (`hb_bool_t`, `hb_codepoint_t`, `hb_position_t`), tag macros (`HB_TAG`, `HB_UNTAG`), direction enum/macros, language/script APIs, feature/variation structs, color accessors/macros, allocator API declarations.
- **Dependencies:** C stdint/inttypes portability branches; `hb-script-list.h`.
- **Integration role:** Foundational header included by higher-level HarfBuzz headers; defines ABI-visible types.
- **Risks:** Macro/function dual definitions (e.g., `hb_color_get_*`) rely on exact naming pattern in `.cc`; direction bit macros assume enum layout.
- **Study notes:** Keep this as source of truth for API semantics and sentinel values (`HB_*_INVALID`, global feature range constants).

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-config.hh`
- **Purpose:** Compile-time feature configuration and option-closure logic (`HB_LEAN`, `HB_MINI`, `HB_TINY`, etc.).
- **Important symbols/config:** Defines feature-disable flags (`HB_NO_*`), cascaded closures (`HB_NO_VAR`→`HB_NO_VAR_COMPOSITES`, etc.), override include hook (`HB_CONFIG_OVERRIDE_H`), numeric flags (`HB_OPTIMIZE_SIZE_VAL`).
- **Dependencies:** Optional external `config.h` and override header.
- **Integration role:** Central preprocessor policy controlling code inclusion/exclusion across the codebase.
- **Risks:** Macro combinations can disable large subsystems unexpectedly; closure rules can hide transitive feature losses.
- **Study notes:** When debugging missing APIs/behavior, inspect effective macro set from this file first.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-coretext-font.cc`
- **Purpose:** CoreText-backed `hb_font_funcs_t` implementation for glyph mapping, metrics, advances, extents, drawing, and glyph names.
- **Important symbols:** `hb_coretext_get_nominal_glyph(s)`, `hb_coretext_get_variation_glyph`, advance/extents callbacks, `hb_coretext_draw_glyph_or_fail`, lazy loader `static_coretext_funcs`, `hb_coretext_font_set_funcs`.
- **Dependencies:** CoreText/CoreGraphics APIs, HarfBuzz font/draw internals, AAT `trak` lookup.
- **Integration role:** Optional backend to source font metrics/outlines directly from CoreText instead of default HarfBuzz font funcs.
- **Risks:** Variation selector detection is acknowledged imperfect (can return true on fallback behavior); mixed fast/slow UTF-16 paths; scaling/rounding may differ from other backends.
- **Study notes:** Compare with DirectWrite counterpart for backend parity and API coverage gaps (e.g., glyph names support).

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-coretext-shape.cc`
- **Purpose:** CoreText shaping backend (`_hb_coretext_shape`) and CoreText face/font shaper data creation.
- **Important symbols:** feature event/range machinery (`feature_event_t`, `range_record_t`), UTF-16 conversion + cluster mapping, run iteration via `CTLine/CTRun`, fallback-font detection heuristics, monotonic cluster fixup.
- **Dependencies:** CoreText attributed strings/typesetter APIs, `hb-aat-layout.hh`, HarfBuzz buffer internals.
- **Integration role:** Platform shaper path for Apple systems, converting CoreText run output into HarfBuzz glyph info/positions.
- **Risks:** Complex fallback-font detection can false-match/false-miss; scratch-buffer resize path is delicate; noted TODO about negative advances.
- **Study notes:** High-value file for understanding platform-shaper divergence from `ot` shaper and cluster semantics.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-coretext.cc`
- **Purpose:** Public CoreText integration APIs for creating faces/fonts from CGFont/files/blobs and extracting font tables.
- **Important symbols:** `_hb_cg_reference_table`, `_hb_cg_get_table_tags`, `create_cg_font(...)` overloads, `create_ct_font`, `hb_coretext_face_create*`, `hb_coretext_font_create`.
- **Dependencies:** CoreText/CGFont/CF APIs, HarfBuzz blob/face/font infrastructure.
- **Integration role:** Bridge layer between CoreText object model and HarfBuzz face/font abstractions.
- **Risks:** TTC index unsupported in this path; named-instance support gated by OS availability; cascade-list reconfiguration includes crash/workaround heuristics.
- **Study notes:** Review comments around cascade-list and named-instance handling for platform-specific edge cases.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-coretext.h`
- **Purpose:** Public C API declarations for CoreText integration.
- **Important symbols:** `HB_CORETEXT_TAG_MORT/MORX/KERX`, face/font create/get APIs, `hb_coretext_font_set_funcs`.
- **Dependencies:** `hb.h`, Apple platform headers.
- **Integration role:** Stable public entry points for clients using CoreText-native font objects.
- **Risks:** API availability depends on `HAVE_CORETEXT` build-time config, but header exposes contract regardless.
- **Study notes:** Good entry map before diving into CoreText `.cc` implementation details.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-coretext.hh`
- **Purpose:** Internal CoreText helper declarations.
- **Important symbols:** internal `create_cg_font` overloads and `create_ct_font`.
- **Dependencies:** `hb-coretext.h`, `hb-aat-layout.hh`.
- **Integration role:** Shared internal declarations consumed by CoreText implementation/shaper/font modules.
- **Risks:** Thin header; real complexity and platform behavior is in `.cc`.
- **Study notes:** Use this to trace call graph boundaries between public API and backend internals.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-cplusplus.hh`
- **Purpose:** C++ RAII helpers wrapping HarfBuzz C objects (`shared_ptr`/`unique_ptr`-like wrappers + vtables).
- **Important symbols:** `hb::shared_ptr`, `hb::unique_ptr`, `vtable_t`, `HB_DEFINE_VTABLE`, `std::hash` specializations.
- **Dependencies:** C++ STL (`<functional>`, `<utility>`), HarfBuzz C APIs and optional subsystem macros (`HB_SUBSET_H`, etc.).
- **Integration role:** Safer C++ ownership ergonomics for HarfBuzz objects without changing C ABI.
- **Risks:** Custom smart pointers are not `std::shared_ptr` compatible semantics; conversion operators can enable implicit/raw usage.
- **Study notes:** Check per-type `HB_DEFINE_VTABLE` bindings when extending new public object types.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-debug.hh`
- **Purpose:** Compile-time-controlled debug logging and trace framework.
- **Important symbols/config:** `DEBUG_MSG*` macros, `_hb_debug_msg[_va]`, `hb_auto_trace_t`, `hb_no_trace_t`, per-subsystem `HB_DEBUG_*` levels, trace macros (`TRACE_APPLY`, etc.).
- **Dependencies:** `hb.hh`, `hb-atomic.hh`, stdio/varargs.
- **Integration role:** Uniform diagnostic/tracing hooks across shaping/sanitizing/subsetting subsystems.
- **Risks:** Unicode box-drawing in logs may render poorly in some terminals; misuse of `return_trace` contract triggers runtime warning.
- **Study notes:** Read alongside a traced subsystem to understand depth/entry/exit formatting behavior.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-decycler.hh`
- **Purpose:** Constant-memory DFS cycle detector using tortoise/hare adaptation for traversal stacks.
- **Important symbols:** `hb_decycler_t`, `hb_decycler_node_t` ctor/dtor state transitions, `visit(uintptr_t)`.
- **Dependencies:** `hb.hh`; no heap allocations in core algorithm.
- **Integration role:** Lightweight alternative to set/map-based visited tracking in recursive graph/table traversals.
- **Risks:** Detects cycles eventually, not immediately; correctness depends on caller providing unique/stable `value` per node and strict RAII scope discipline.
- **Study notes:** Constructor/destructor invariants are key; comments document the union-based pointer packing trick.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-deprecated.h`
- **Purpose:** Deprecated API surface and compatibility aliases.
- **Important symbols:** legacy macro aliases, deprecated callback typedefs/setters (font/unicode/draw/paint), deprecation annotations (`HB_DEPRECATED_FOR`).
- **Dependencies:** core headers (`hb-common.h`, `hb-unicode.h`, `hb-font.h`, `hb-set.h`).
- **Integration role:** Preserves source compatibility for older client code while steering migration.
- **Risks:** Can hide stale API usage if `HB_DISABLE_DEPRECATED` is not enabled; mixed old/new callback signatures require care.
- **Study notes:** Useful migration checklist for downstream consumers upgrading HarfBuzz versions.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-directwrite-font.cc`
- **Purpose:** DirectWrite-backed `hb_font_funcs_t` callbacks for glyph mapping, metrics, extents, drawing.
- **Important symbols:** `hb_directwrite_get_nominal_glyphs`, `*_h/v_advances`, `*_glyph_extents`, `GeometrySink`, `hb_directwrite_draw_glyph_or_fail`, lazy funcs loader, `hb_directwrite_font_set_funcs`.
- **Dependencies:** DirectWrite (`IDWriteFontFace/Face1`), D2D geometry interfaces, HarfBuzz draw/font internals.
- **Integration role:** Optional backend for deriving font operations from DirectWrite APIs.
- **Risks:** `QueryInterface` asserts may fail in unusual environments; variation glyph/name functions absent/commented; vertical-origin behavior marked effectively untested.
- **Study notes:** Compare em-scaling math and sign conventions with CoreText backend for consistency checks.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-directwrite-shape.cc`
- **Purpose:** DirectWrite shaping backend implementation (`_hb_directwrite_shape`) plus shaper face/font data setup.
- **Important symbols:** `TextAnalysis` COM helper (script runs), UTF-16/log-cluster conversion, feature-range conversion via `hb-ms-feature-ranges`, `GetGlyphs` retry loop, placement-to-HarfBuzz position mapping.
- **Dependencies:** DirectWrite analyzer APIs, `hb-directwrite.hh`, `hb-ms-feature-ranges.hh`, HarfBuzz buffer internals.
- **Integration role:** Windows platform shaper path converting DirectWrite analysis/shaping output into HarfBuzz buffers.
- **Risks:** Manual `new[]/delete[]` paths are error-prone under early failures; reading-direction assignment appears non-obvious (uses `buffer->props.direction` truthiness); vertical shaping marked TODO.
- **Study notes:** Focus on cluster reconstruction (`vis_clusters`) and retry sizing behavior for robustness analysis.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-directwrite.cc`
- **Purpose:** Public DirectWrite integration APIs and shared DirectWrite global/loader plumbing.
- **Important symbols:** `hb_directwrite_global_t` lazy singleton, `DWriteFontFileLoader/Stream`, `dw_face_create`, `_hb_directwrite_reference_table`, `hb_directwrite_face_create*`, `hb_directwrite_font_create`.
- **Dependencies:** DirectWrite factory/interfaces, HarfBuzz blob/face/font APIs, custom font-file loader registration.
- **Integration role:** Converts file/blob/IDWrite objects into HarfBuzz faces/fonts and exposes table access.
- **Risks:** Mixed ownership/lifetime is intricate (COM refs + blob refs + custom loader map); some paths return immutable empty objects rather than `nullptr`.
- **Study notes:** Key file for understanding custom in-memory font loading into DirectWrite.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-directwrite.h`
- **Purpose:** Public C API declarations for DirectWrite integration.
- **Important symbols:** face/font create APIs (from `IDWriteFontFace`, file, blob), getters, `hb_directwrite_font_set_funcs`, deprecated getter aliases.
- **Dependencies:** `hb.h`, `<dwrite_3.h>`.
- **Integration role:** External contract for Windows clients integrating HarfBuzz with DirectWrite objects.
- **Risks:** Requires DirectWrite headers/ABI availability at build-time.
- **Study notes:** Start here when mapping application-level integration calls.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-directwrite.hh`
- **Purpose:** Internal DirectWrite helper declarations/classes and global state.
- **Important symbols:** `DWriteFontFileLoader`, `DWriteFontFileStream`, `hb_directwrite_global_t`, `get_directwrite_global`, `dw_face_create`.
- **Dependencies:** `hb-mutex.hh`, `hb-map.hh`, COM interfaces.
- **Integration role:** Internal machinery enabling custom blob-backed DirectWrite font faces and shared factory access.
- **Risks:** Thread-safety relies on internal mutex around stream map; COM `QueryInterface` stubs returning `S_OK` without iid checks are permissive.
- **Study notes:** Inspect loader stream key lifecycle (`Register`/`Unregister`) to reason about leak/use-after-free safety.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-dispatch.hh`
- **Purpose:** Generic CRTP dispatch-context base for table/object dispatch patterns.
- **Important symbols:** `hb_dispatch_context_t<Context, Return, MaxDebugDepth>`, `dispatch()`, `may_dispatch()`, `no_dispatch_return_value()`, `stop_sublookup_iteration()`.
- **Dependencies:** `hb.hh`, template dispatch conventions in other modules.
- **Integration role:** Common abstraction for format/table dispatch and contextual return handling.
- **Risks:** Template misuse can silently pick defaults (`default_return_value` expectations on `Context`).
- **Study notes:** Read with concrete context implementations to see real dispatch policy.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-draw.cc`
- **Purpose:** Implementation of draw callback object lifecycle and draw helper primitives.
- **Important symbols:** nil callbacks, callback setters macro (`HB_DRAW_FUNC_IMPLEMENT`), `hb_draw_funcs_create/destroy`, immutability/user-data APIs, path commands, shape helpers (`hb_draw_line/rectangle/circle`), extents-only draw funcs lazy singleton.
- **Dependencies:** `hb-draw.hh`, `hb-geometry.hh`, `hb-machinery.hh`, `<cmath>`.
- **Integration role:** Core plumbing for extracting/consuming glyph outlines across backends and tools.
- **Risks:** Callback setter memory-allocation paths can fail mid-update; geometric helpers rely on winding assumptions for holes and cap behavior.
- **Study notes:** New primitive helpers (line/rectangle/circle) are good candidates for cross-backend render parity tests.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-draw.h`
- **Purpose:** Public C API for draw callbacks, draw state, and shape helpers.
- **Important symbols:** `hb_draw_state_t`, callback typedefs, `hb_draw_funcs_*` management and setters, drawing command APIs, `hb_draw_line_cap_t`, primitive helper declarations.
- **Dependencies:** `hb.h`.
- **Integration role:** External interface used by clients/backends to receive or emit glyph outlines.
- **Risks:** API relies on caller-managed state object and callback correctness; `stroke_width` uses `NaN` sentinel semantics (easy to misuse without docs).
- **Study notes:** Treat as ABI contract; pair with `.cc` for exact behavior (auto-close paths, quadratic fallback to cubic).

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-draw.hh`
- **Purpose:** Internal C++ implementation details for draw funcs and draw sessions.
- **Important symbols:** internal `hb_draw_funcs_t` layout (callbacks/user_data/destroy tables), stateful wrappers (`move_to/line_to/...`), `hb_draw_session_t`, macro list `HB_DRAW_FUNCS_IMPLEMENT_CALLBACKS`.
- **Dependencies:** `hb.hh`.
- **Integration role:** Bridges public C callbacks with internal stateful path management and emission.
- **Risks:** Correctness depends on path-open bookkeeping and consistent callback tables; macro list is a single expansion point for callback set evolution.
- **Study notes:** Read this with `hb-draw.cc` to understand how emitted operations update `hb_draw_state_t` and auto-close behavior.

