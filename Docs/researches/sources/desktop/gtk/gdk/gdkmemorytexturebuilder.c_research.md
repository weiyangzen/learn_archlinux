# Research: sources/desktop/gtk/gdk/gdkmemorytexturebuilder.c

Source group: `group-010459-088b6852ff23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gdk/gdkmemorylayoutprivate.h`
- **Purpose:** Internal definition/validation helpers for pixel memory layouts (possibly multi-plane).
- **Important symbols/config:** `GdkMemoryLayout`, `GDK_MEMORY_MAX_PLANES=4`, `GDK_MEMORY_LAYOUT_SIMPLE(...)`, init/validation/alignment/copy APIs, `gdk_memory_layout_return*_if_invalid` macros.
- **Dependencies:** `gdkenums.h` (`GdkMemoryFormat`), `gdktypes.h`, Cairo rectangle type for sublayout.
- **Integration role:** Shared low-level contract used by memory textures/builders and conversion/copy code paths.
- **Risks:** Incorrect stride/offset/size math can cause OOB reads/writes; macro-based early-return checks depend on callers using them consistently.
- **Study notes:** Track relationship between `format` plane block size/alignment and computed `size`.

### `sources/desktop/gtk/gdk/gdkmemorytexture.c`
- **Purpose:** Implements `GdkMemoryTexture` (texture backed by `GBytes` + `GdkMemoryLayout`).
- **Important symbols/config:** `gdk_memory_texture_download`, `gdk_memory_sanitize` (realigns/copies if needed), constructors (`new`, `new_from_layout`, `new_subtexture`, `from_texture`), `update_texture/update_region` diff propagation.
- **Dependencies:** `gdkmemorytextureprivate.h`, `gdkmemoryformatprivate.h`, color state APIs, memory layout/copy/convert helpers.
- **Integration role:** Core bridge between generic `GdkTexture` and raw memory-backed pixel data, including conversions and subtexture slicing.
- **Risks:** Alignment/copy path must preserve size/plane semantics; subtle ownership flow with `GBytes` refs/unrefs.
- **Study notes:** `gdk_memory_sanitize()` is key for CPU access guarantees; inspect `gdk_memory_convert()` behavior for format/color conversions.

### `sources/desktop/gtk/gdk/gdkmemorytexture.h`
- **Purpose:** Public API surface for memory textures.
- **Important symbols/config:** `GDK_MEMORY_DEFAULT` (endianness-dependent), `GDK_TYPE_MEMORY_TEXTURE`, `gdk_memory_texture_new(...)`.
- **Dependencies:** Public GDK type/texture headers.
- **Integration role:** Minimal public constructor/type declaration; internal advanced ops live in private header.
- **Risks:** `GDK_MEMORY_DEFAULT` varies by endian; callers assuming fixed channel order may break.
- **Study notes:** Public API intentionally small; use builder/private APIs for multi-plane/update-region workflows.

### `sources/desktop/gtk/gdk/gdkmemorytexturebuilder.c`
- **Purpose:** Mutable builder object to assemble `GdkTexture` from memory data/properties.
- **Important symbols/config:** GObject properties (`bytes`, `format`, `width`, `height`, `stride`, per-plane `stride/offset`, `color-state`, `update-texture`, `update-region`), `build()` validation via `gdk_memory_layout_is_valid`.
- **Dependencies:** `gdkmemorytextureprivate.h`, Cairo region boxed type, color-state APIs.
- **Integration role:** Safer/high-level construction path supporting reuse and incremental updates.
- **Risks:** Setter docs mention nullable/unset in places, but `set_bytes` enforces non-NULL; required-property errors deferred to `build()`.
- **Study notes:** Per-plane APIs (`Since 4.20`) extend beyond legacy single-stride model.

### `sources/desktop/gtk/gdk/gdkmemorytexturebuilder.h`
- **Purpose:** Public declarations for `GdkMemoryTextureBuilder`.
- **Important symbols/config:** Type declaration, full getter/setter set, versioned availability (`4.16`, `4.20`), `build()`.
- **Dependencies:** GDK public types, Cairo region type.
- **Integration role:** Exposes builder pattern for complex memory texture creation.
- **Risks:** API is permissive during setup; semantic correctness is runtime-validated later.
- **Study notes:** Distinguish legacy `stride` property vs per-plane stride/offset methods.

### `sources/desktop/gtk/gdk/gdkmemorytextureprivate.h`
- **Purpose:** Internal extensions around memory textures.
- **Important symbols/config:** internal constructors (`new_from_layout`, `new_subtexture`, `from_texture`), raw getters (`get_bytes`, `get_layout`), pixbuf format aliases.
- **Dependencies:** public memory texture + builder + `gdktextureprivate.h`.
- **Integration role:** Enables internal code to bypass limited public API for conversion/slicing/update operations.
- **Risks:** Exposes internal layout pointer; misuse can violate immutability assumptions.
- **Study notes:** Useful entry points when tracing texture conversion paths in GDK internals.

### `sources/desktop/gtk/gdk/gdkmonitor.c`
- **Purpose:** Implements `GdkMonitor` object state, properties, and invalidation signaling.
- **Important symbols/config:** Properties for geometry/physical size/scales/refresh/subpixel/valid/description; signal `invalidate`; DPI helper `gdk_monitor_get_dpi`.
- **Dependencies:** display/rectangle types, math (`ceil`), enum types.
- **Integration role:** Backend-populated monitor metadata object consumed by layout/render decisions.
- **Risks:** `set_scale_factor` ignored after explicit `set_scale` (`scale_set` latch); monitor validity lifecycle can race with consumers if not observed.
- **Study notes:** Scale and scale-factor are intentionally distinct (fractional vs integer-ceil).

### `sources/desktop/gtk/gdk/gdkmonitor.h`
- **Purpose:** Public monitor API and `GdkSubpixelLayout` enum.
- **Important symbols/config:** getters for geometry/physical metrics/scale/refresh/subpixel/valid/description.
- **Dependencies:** core GDK type headers.
- **Integration role:** Stable app-facing contract for output/monitor introspection.
- **Risks:** connector/manufacturer/model strings are backend-dependent and not stable identifiers.
- **Study notes:** `get_scale()` available since 4.14; older code may rely only on integer scale factor.

### `sources/desktop/gtk/gdk/gdkmonitorprivate.h`
- **Purpose:** Internal struct layout and monitor mutator APIs.
- **Important symbols/config:** `_GdkMonitor` fields; setters for manufacturer/model/geometry/scale/refresh/invalidate; internal `get_dpi`.
- **Dependencies:** public monitor header.
- **Integration role:** Backend implementations mutate monitor state through this private contract.
- **Risks:** Direct mutable fields mean ABI/internal consistency matters tightly across compilation units.
- **Study notes:** Good map for which monitor fields are authoritative vs derived (`scale_factor` from `scale` in one direction).

### `sources/desktop/gtk/gdk/gdkpaintable.c`
- **Purpose:** Implements `GdkPaintable` interface defaults, signals, sizing algorithm, and empty paintable type.
- **Important symbols/config:** vfunc defaults, signals `invalidate-contents`/`invalidate-size`, `gdk_paintable_compute_concrete_size()` (CSS image sizing), immutable fast-path logic, `gdk_paintable_new_empty`.
- **Dependencies:** `gdksnapshotprivate.h`, `gdkprivate.h`, graphene, GTK snapshot helper functions (declared locally).
- **Integration role:** Central rendering abstraction consumed by widgets/textures/media-like producers.
- **Risks:** Implementers must honor static flags vs invalidation rules; default snapshot path logs critical if vfunc missing.
- **Study notes:** `get_current_image()` default snapshots intrinsic size; non-positive intrinsic dims return empty paintable.

### `sources/desktop/gtk/gdk/gdkpaintable.h`
- **Purpose:** Public interface declaration for paintable content.
- **Important symbols/config:** `GdkPaintableFlags`, required `snapshot` vfunc and optional vfuncs, API for snapshot/flags/intrinsic size/invalidation/concrete-size.
- **Dependencies:** public GDK types.
- **Integration role:** Shared rendering contract across many GTK/GDK drawable abstractions.
- **Risks:** Consumers assuming intrinsic size exists may mis-handle zero-valued “no preference” objects.
- **Study notes:** Flags are performance-significant (immutability hints for caching).

### `sources/desktop/gtk/gdk/gdkpango.c`
- **Purpose:** Utilities to compute clip regions for selected text ranges in `PangoLayout`/`PangoLayoutLine`.
- **Important symbols/config:** `layout_iter_get_line_clip_region`, public wrappers `gdk_pango_layout_line_get_clip_region` and `gdk_pango_layout_get_clip_region`.
- **Dependencies:** Pango+Cairo region APIs, coordinate conversions via `PANGO_PIXELS`.
- **Integration role:** Selection/highlight rendering support where clipping by text index ranges is needed.
- **Risks:** Byte-index ranges (not grapheme clusters) can be misused by callers; logical extents used (not ink extents).
- **Study notes:** Region coordinates differ between line-level and layout-level helpers; read docs carefully.

### `sources/desktop/gtk/gdk/gdkpango.h`
- **Purpose:** Public declarations for Pango clip-region helpers.
- **Important symbols/config:** two clip-region functions taking index range arrays.
- **Dependencies:** GDK/Pango/Cairo exposed via `gdktypes.h`.
- **Integration role:** Thin API bridge between text layout and region-based painting.
- **Risks:** API expects alternating start/end pairs and correct `n_ranges`; malformed input yields undefined selection behavior.
- **Study notes:** Functions are marked `(skip)` in docs, suggesting lower-level/less common application use.

### `sources/desktop/gtk/gdk/gdkparalleltask.c`
- **Purpose:** Small internal parallel runner executing the same task function across worker threads.
- **Important symbols/config:** `gdk_parallel_task_run`, static shared `GThreadPool`, processor-based task count, feature gate `GDK_FEATURE_THREADS`.
- **Dependencies:** `gdkparalleltaskprivate.h`, `gdkdebugprivate.h`, GLib thread pool/atomics.
- **Integration role:** Utility for CPU-parallel internal workloads without exposing full async framework.
- **Risks:** Busy-wait completion loop (`g_thread_yield`) may be inefficient; shared `task_data` must be thread-safe for N invocations.
- **Study notes:** One task runs on caller thread; others on pool, so task code must tolerate mixed execution context.

### `sources/desktop/gtk/gdk/gdkparalleltaskprivate.h`
- **Purpose:** Private declaration of parallel task API and callback type.
- **Important symbols/config:** `typedef void (*GdkTaskFunc)(gpointer)`, `gdk_parallel_task_run(...)`.
- **Dependencies:** GLib.
- **Integration role:** Internal contract for call sites that need bounded parallel fan-out.
- **Risks:** No per-task context/index argument; callers must encode partitioning in shared state.
- **Study notes:** Keep as internal utility; no cancellation/error propagation semantics here.

### `sources/desktop/gtk/gdk/gdkpipeiostream.c`
- **Purpose:** Implements an in-memory synchronous pipe-like `GIOStream` using paired custom input/output streams.
- **Important symbols/config:** `GdkIOPipe` state machine (`EMPTY`, `INPUT_BUFFER`, `OUTPUT_BUFFER`), cond/mutex synchronization, close semantics.
- **Dependencies:** `gdkpipeiostreamprivate.h`, GIO stream classes, GLib threading primitives.
- **Integration role:** Internal transport primitive where stream APIs are needed without OS pipes.
- **Risks:** Blocking waits have no cancellable/error handling despite signatures; pointer arithmetic over shared buffer requires strict state correctness.
- **Study notes:** `GIOStream.close` intentionally no-ops to avoid double-closing child streams.

### `sources/desktop/gtk/gdk/gdkpipeiostreamprivate.h`
- **Purpose:** Private constructor declaration for pipe `GIOStream`.
- **Important symbols/config:** `gdk_pipe_io_stream_new()`.
- **Dependencies:** GDK/GIO types.
- **Integration role:** Internal entry point used by subsystems needing loopback stream behavior.
- **Risks:** API simplicity hides blocking semantics from callers.
- **Study notes:** Pair with implementation to understand close/read/write edge cases.

### `sources/desktop/gtk/gdk/gdkpopup.c`
- **Purpose:** Implements `GdkPopup` interface defaults, property definitions, and public wrapper methods.
- **Important symbols/config:** `present`, anchor getters, position getters, parent/autohide property plumbing, `gdk_popup_install_properties`.
- **Dependencies:** `gdkpopupprivate.h`, `gdkprivate.h`, i18n.
- **Integration role:** Core abstraction for parent-attached popup surfaces (menus/popovers/tooltips behavior layer).
- **Risks:** Present may fail silently from caller perspective unless checked; parent getter does get/unref internally and returns borrowed pointer.
- **Study notes:** Actual positioning logic is backend-specific via interface vfuncs.

### `sources/desktop/gtk/gdk/gdkpopup.h`
- **Purpose:** Public popup interface API.
- **Important symbols/config:** present/get-anchor/get-parent/get-position/get-autohide methods.
- **Dependencies:** popup layout + surface headers.
- **Integration role:** App-facing control for popup surfaces.
- **Risks:** Width/height passed to `present` are unconstrained desired size, not guaranteed final size.
- **Study notes:** Must observe `GdkSurface::layout` to read negotiated results.

### `sources/desktop/gtk/gdk/gdkpopuplayout.c`
- **Purpose:** Boxed, refcounted layout descriptor for popup positioning negotiation.
- **Important symbols/config:** anchor rect, rect/surface anchors, `GdkAnchorHints`, offsets, shadow widths, equality/copy/ref/unref.
- **Dependencies:** rectangle and surface-related types.
- **Integration role:** Input to `GdkPopup.present()` describing desired anchor behavior and fallback hints.
- **Risks:** No validation on setters (e.g., shadow widths/signs); consumers/backends must sanitize as needed.
- **Study notes:** Equality includes all fields, useful for layout-change short-circuiting.

### `sources/desktop/gtk/gdk/gdkpopuplayout.h`
- **Purpose:** Public declarations for popup layout object and anchor hint enum.
- **Important symbols/config:** `GdkAnchorHints` bitflags (`FLIP/SLIDE/RESIZE` axes and combined aliases), boxed type API.
- **Dependencies:** GDK core types.
- **Integration role:** Public contract for popup placement preferences/fallback strategy.
- **Risks:** Hint precedence is documented but backend interpretation may vary in edge cases.
- **Study notes:** Shadow width API introduced in 4.2; useful for decorations-aware placement.

### `sources/desktop/gtk/gdk/gdkpopupprivate.h`
- **Purpose:** Internal `GdkPopupInterface` struct and property override indices.
- **Important symbols/config:** vfunc table shape; `GdkPopupProperties` enum; `gdk_popup_install_properties`.
- **Dependencies:** public popup header.
- **Integration role:** Enables concrete popup surface classes to wire interface properties into class properties.
- **Risks:** Property index mismatch would break ABI/behavior in implementers.
- **Study notes:** Thin but critical glue for backend popup classes.

### `sources/desktop/gtk/gdk/gdkprivate.h`
- **Purpose:** Miscellaneous private GDK-wide internal API declarations/macros.
- **Important symbols/config:** init guard (`gdk_ensure_initialized`), portal controls, sandbox checks, startup notification ID, bidi helpers, source naming, `I_` macro.
- **Dependencies:** core GDK types, Pango direction type.
- **Integration role:** Shared internal utilities used across many implementation files.
- **Risks:** `gdk_ensure_initialized` hard-fails via `g_error`; callers must not use in recoverable paths.
- **Study notes:** Portal toggles indicate runtime policy surface for backend service integration.

### `sources/desktop/gtk/gdk/gdkprofiler.c`
- **Purpose:** Sysprof-backed profiling marks/counters wrapper for GDK.
- **Important symbols/config:** `gdk_profiler_add_mark*`, `end_mark*`, `define_*_counter`, `set_*_counter`, category `"GTK"`.
- **Dependencies:** `gdkprofilerprivate.h`, optional `sysprof-capture`, frameclock/time macros.
- **Integration role:** Low-overhead instrumentation hooks compiled to no-ops when Sysprof unavailable.
- **Risks:** Counter description copy uses `sizeof counter.name` for description buffer copy; review for potential truncation bug pattern.
- **Study notes:** Timing units are nanoseconds; conversion responsibility is on callers.

### `sources/desktop/gtk/gdk/gdkprofilerprivate.h`
- **Purpose:** Private profiler API + compile-time no-op macro fallbacks.
- **Important symbols/config:** `GDK_PROFILER_IS_RUNNING`, `GDK_PROFILER_CURRENT_TIME`, varargs no-op macros when !`HAVE_SYSPROF`.
- **Dependencies:** config guard (`GETTEXT_PACKAGE`), frameclock/display headers, optional Sysprof headers.
- **Integration role:** Central include to make instrumentation calls safe across build configurations.
- **Risks:** Macro/function duality can surprise tooling; include order is enforced.
- **Study notes:** Useful for writing instrumentation with zero runtime cost in non-profile builds.

### `sources/desktop/gtk/gdk/gdkrectangle.c`
- **Purpose:** Rectangle geometry utilities + boxed type registration.
- **Important symbols/config:** union/intersect/contains/equal/copy; GValue transform registration with `cairo_rectangle_int_t`.
- **Dependencies:** Cairo gobject type.
- **Integration role:** Fundamental geometry helpers used throughout rendering/input/layout code.
- **Risks:** Arithmetic on `x + width`/`y + height` can overflow `int` for pathological values.
- **Study notes:** `intersect` leaves `x/y` undefined when empty (unless caller ignores them).

### `sources/desktop/gtk/gdk/gdkrectangle.h`
- **Purpose:** Public rectangle utility declarations and boxed type macro.
- **Important symbols/config:** API for intersect/union/equal/contains/type getter.
- **Dependencies:** core GDK types.
- **Integration role:** Shared public geometry API.
- **Risks:** None beyond value-range assumptions typical for integer geometry.
- **Study notes:** `gdk_rectangle_equal` and `contains_point` are `G_GNUC_PURE`.

### `sources/desktop/gtk/gdk/gdkrectangleprivate.h`
- **Purpose:** Internal inline helpers for affine transform and containment-by-rectangle.
- **Important symbols/config:** `gdk_rectangle_transform_affine`, `gdk_rectangle_contains`.
- **Dependencies:** math (`floorf/ceilf`), public rectangle API.
- **Integration role:** Fast private geometry operations, especially around transformed bounds.
- **Risks:** Float->int rounding intentionally expands bounds; callers must expect conservative rectangles.
- **Study notes:** Handles negative/zero scales and guarantees non-negative output width/height.

### `sources/desktop/gtk/gdk/gdkrgba.c`
- **Purpose:** RGBA boxed type operations, parsing, hashing/equality, string formatting, CSS parser integration.
- **Important symbols/config:** `gdk_rgba_parse`, `gdk_rgba_to_string`, `gdk_rgba_print`, internal parser callbacks for `rgb/rgba/hsl/hsla/#hex/ident`.
- **Dependencies:** `gdkrgbaprivate.h`, HSLA conversion helpers, Pango color parsing, GTK CSS parser internals.
- **Integration role:** Core color utility layer bridging public API and CSS/style parsing pipelines.
- **Risks:** Uses global `errno` with `strtod`; must ensure parser call sites are not relying on stale errno semantics.
- **Study notes:** Public parser is liberal vs strict CSS; internal CSS parser path is stricter/token-based.

### `sources/desktop/gtk/gdk/gdkrgba.h`
- **Purpose:** Public RGBA data structure and color utility API.
- **Important symbols/config:** `GdkRGBA` struct fields, copy/free, clear/opaque checks, parse/hash/equal/string functions.
- **Dependencies:** core GDK types.
- **Integration role:** Standard color representation across GTK/GDK APIs.
- **Risks:** Float equality in `gdk_rgba_equal` is exact; not tolerance-based.
- **Study notes:** `gdk_rgba_print` added in 4.22 for appending into existing `GString`.

### `sources/desktop/gtk/gdk/gdkrgbaprivate.h`
- **Purpose:** Private RGBA macros/inlines/constants and CSS parser declaration.
- **Important symbols/config:** compile-time color macros (`GDK_RGBA(...)`, `GDK_RGBA_INIT_FROM_INT`), transparent/black/white constants, inline predicates/equality.
- **Dependencies:** GTK CSS internals.
- **Integration role:** Performance/ergonomic helpers for internal color-heavy code.
- **Risks:** Macro-based decoding assumes valid literal formats; misuse can produce odd compile-time/runtime values.
- **Study notes:** `is_clear/is_opaque` thresholds use 16-bit quantization-inspired cutoffs, not strict `==0`/`==1`.

### `sources/desktop/gtk/gdk/gdkseat.c`
- **Purpose:** Abstract `GdkSeat` base type: signals, properties, and delegation to backend vfuncs.
- **Important symbols/config:** signals (`device-added/removed`, `tool-added/removed`), `display` construct-only property, APIs for capabilities, grab/ungrab, device/tool queries.
- **Dependencies:** display/device/tool private headers, surface/events types.
- **Integration role:** Central input aggregation object representing a user seat across backends.
- **Risks:** Grab correctness depends on backend vfunc implementations; mismatched seat/display validation prevents cross-display grabs.
- **Study notes:** Helper emits also manage `device->seat` association on add/remove.

### `sources/desktop/gtk/gdk/gdkseat.h`
- **Purpose:** Public seat API and capability flags.
- **Important symbols/config:** `GdkSeatCapabilities` bitmask, device/tool query APIs, pointer/keyboard logical device getters.
- **Dependencies:** surface/events/types headers.
- **Integration role:** App-facing input-seat abstraction.
- **Risks:** Returned device lists are container-owned only; caller must free list but not objects.
- **Study notes:** `ALL_POINTING` excludes tablet pad by design.

### `sources/desktop/gtk/gdk/gdkseatdefault.c`
- **Purpose:** Concrete default seat implementation managing logical/physical devices and tools.
- **Important symbols/config:** private storage for logical devices, physical lists, capabilities bitmap, tool array; implementations of grab/ungrab/getters/add/remove device/tool.
- **Dependencies:** `gdkseatdefaultprivate.h`, `gdkdevicetoolprivate.h`, deprecated device grab APIs.
- **Integration role:** Default backend-independent seat behavior used where specialized backend seats are not overriding this pattern.
- **Risks:** In `dispose`, keyboard cleanup clears `logical_pointer` in second branch (likely typo); potential lifecycle bug.
- **Study notes:** Capability recomputation on device removal is incremental via list scan.

### `sources/desktop/gtk/gdk/gdkseatdefaultprivate.h`
- **Purpose:** Private declarations/macros for `GdkSeatDefault`.
- **Important symbols/config:** type macros, constructors/init helpers, physical device/tool add/remove APIs.
- **Dependencies:** seat public/private headers.
- **Integration role:** Internal contract for displays/backends instantiating/managing default seats.
- **Risks:** Misuse of add/remove helpers can desync capabilities and emitted signals.
- **Study notes:** Logical pair init is explicit (`pointer`, `keyboard`) before physical device population.

### `sources/desktop/gtk/gdk/gdkseatprivate.h`
- **Purpose:** Defines `GdkSeatClass` vfunc contract and private helper APIs.
- **Important symbols/config:** vfuncs for grab/ungrab/capabilities/devices/tools/logical-device; prepare callback typedef.
- **Dependencies:** seat public header + device private header.
- **Integration role:** Backend extension point for seat behavior.
- **Risks:** Incomplete vfunc implementations lead to runtime failures in core APIs.
- **Study notes:** Includes internal `gdk_seat_grab/ungrab` declarations not exposed in public header.

### `sources/desktop/gtk/gdk/gdksnapshot.c`
- **Purpose:** Minimal abstract base implementation for `GdkSnapshot`.
- **Important symbols/config:** `G_DEFINE_ABSTRACT_TYPE (GdkSnapshot, ...)`; empty init/class_init.
- **Dependencies:** `gdksnapshotprivate.h`.
- **Integration role:** Base object type for snapshot operations; concrete implementation lives in GTK (`GtkSnapshot`).
- **Risks:** None in this file; behavior is in subclasses.
- **Study notes:** Serves as ABI anchor more than functional logic.

### `sources/desktop/gtk/gdk/gdksnapshot.h`
- **Purpose:** Public type declaration for snapshot objects.
- **Important symbols/config:** type macros, `gdk_snapshot_get_type`.
- **Dependencies:** core types.
- **Integration role:** Lets public APIs refer to snapshot type without exposing internals.
- **Risks:** None specific.
- **Study notes:** No public methods here; consumers typically pass snapshots around.

### `sources/desktop/gtk/gdk/gdksnapshotprivate.h`
- **Purpose:** Private struct/class definitions for snapshot base.
- **Important symbols/config:** `_GdkSnapshot`, `_GdkSnapshotClass`, class/type macros.
- **Dependencies:** public snapshot header.
- **Integration role:** Internal subclassing support.
- **Risks:** Internal ABI-sensitive layout.
- **Study notes:** Keeps public header lean while enabling internal inheritance.

### `sources/desktop/gtk/gdk/gdksubsurface.c`
- **Purpose:** Implements internal `GdkSubsurface` object lifecycle, attach/detach operations, and stacking bookkeeping.
- **Important symbols/config:** doubly-linked sibling chain + above/below parent lists, `gdk_subsurface_attach` validation and class vfunc dispatch, geometry/query getters.
- **Dependencies:** subsurface/surface private headers, texture API, rect helpers, dihedral transforms.
- **Integration role:** Backend-facing primitive for compositing external textures as child/overlay surfaces with z-order and optional background.
- **Risks:** Stacking bookkeeping is nontrivial; inconsistencies can corrupt ordering. Attach returns backend result but still mutates local stacking state afterward.
- **Study notes:** Background is auto-dropped when opaque texture fully covers it; important optimization/semantic detail.

### `sources/desktop/gtk/gdk/gdksubsurfaceprivate.h`
- **Purpose:** Private subsurface type, state fields, vfunc contract, and helper API declarations.
- **Important symbols/config:** class vfuncs (`attach/detach/get_texture/get_*_rect/get_transform/get_background_rect`), parent/sibling fields.
- **Dependencies:** enum/dihedral/surface/graphene types.
- **Integration role:** Defines extension seam for backend-specific subsurface implementations.
- **Risks:** Manual sibling pointers require strict discipline across all mutating paths.
- **Study notes:** `ref_count` field exists in struct but lifecycle here is via `GObject`; worth checking backend code for its intended use.

