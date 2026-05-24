# Research: sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstcontrolbinding.h

Source group: `group-025232-38a0b250d8f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstcaps.h`
- **Purpose:** Public API for `GstCaps` (media type sets) used in pad templates, capability negotiation, filtering, intersection, fixation, and serialization.
- **Important symbols/config:** `GST_CAPS_ANY/NONE`, `GstCapsIntersectMode`, mutability/refcount helpers (`gst_caps_make_writable`, `gst_caps_replace/take/steal`), foreach/map callbacks, many constructors including `*_id_str_*` and static-string variants.
- **Dependencies:** `gstminiobject`, `gststructure`, `gstcapsfeatures`, `glib` varargs/types.
- **Integration role:** Core contract between elements during caps negotiation; encapsulates structures plus optional per-structure `GstCapsFeatures`.
- **Risks:** Mixing writable/non-writable caps can cause unintended copies; `ANY`/`NONE` singleton misuse (must not unref); varargs setters are type-fragile.
- **Study notes:** Distinguish set-theoretic ops (`intersect`, `subtract`, `normalize`, `simplify`, `fixate`) from mutators (`append`, `set_simple`, feature setters).

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstcapsfeatures.c`
- **Purpose:** Implementation of `GstCapsFeatures`, representing feature constraints (memory/meta requirements) attached to caps structures.
- **Important symbols/config:** Internal struct with `GArray<GstIdStr>`, `is_any`, parent mutability tracking via `parent_refcount`; globals `_gst_caps_features_any` and `_gst_caps_features_memory_system_memory`.
- **Dependencies:** `gstidstr` internals, GLib arrays/quarks/value transforms, GStreamer debug/category init.
- **Integration role:** Controls compatibility beyond media type name/fields; empty features treated as system memory for compatibility checks.
- **Risks:** Mutability depends on parent refcount discipline; ANY features force broad equality/contains semantics; parser rejects spaces/malformed tokens and can fail hard (`NULL`).
- **Study notes:** New API favors `GstIdStr` (`*_id_str*`) over deprecated `GQuark` APIs; feature-name validation enforces `prefix:Token` style.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstcapsfeatures.h`
- **Purpose:** Public API declarations/macros for `GstCapsFeatures`.
- **Important symbols/config:** `GST_CAPS_FEATURE_MEMORY_SYSTEM_MEMORY`, singleton macros `GST_CAPS_FEATURES_ANY` and `GST_CAPS_FEATURES_MEMORY_SYSTEM_MEMORY`, constructors/add/remove/contains/equality APIs with deprecation bridges.
- **Dependencies:** `gstidstr.h`, GLib object/type system.
- **Integration role:** Stable ABI surface consumed by elements/pads during caps feature matching.
- **Risks:** Deprecated `GQuark` paths still present; callers must respect object lifetime rules for `*_static_str` APIs.
- **Study notes:** Prefer `*_id_str` and `*_static_str` variants for modern code/perf.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstchildproxy.c`
- **Purpose:** Implementation of `GstChildProxy` interface for hierarchical child property access (`child::subchild::prop`).
- **Important symbols/config:** Lookup path splitting by `"::"`, default `get_child_by_name` via iterating indexed children and `gst_object_get_name`, proxy get/set varargs wrappers, `child-added`/`child-removed` signals.
- **Dependencies:** GObject property API (`GParamSpec`, `GValue` collectors), `GstObject` ref/unref and naming.
- **Integration role:** Enables bins/composite elements to expose nested child properties through parent-facing API.
- **Risks:** Varargs misuse is easy (type mismatch/copy errors); lookup failures only warn at runtime; recursion assumes child names (not property segments) in path components.
- **Study notes:** `gst_child_proxy_lookup()` is central: resolves target object + property before get/set operations.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstchildproxy.h`
- **Purpose:** Interface declaration for multi-child property proxying.
- **Important symbols/config:** `GstChildProxyInterface` vfuncs (`get_child_by_name/index`, `get_children_count`) and signal hooks (`child_added/removed`), helper APIs for lookup/get/set.
- **Dependencies:** GLib type/interface machinery, `gst/gst.h`.
- **Integration role:** Contract for bins/aggregators/custom containers to expose descendant properties uniformly.
- **Risks:** Implementers must return full refs where annotated; incorrect vfunc ownership leads to leaks/UAF.
- **Study notes:** Default name lookup behavior is provided in `.c`; override for non-`GstObject` children.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstclock.c`
- **Purpose:** Core `GstClock` runtime: clock IDs, sync/async waiting, calibration, master/slave slaving, sync signaling.
- **Important symbols/config:** `GstClockPrivate`, seqlock-style calibration reads/writes, `GstClockEntry` lifecycle and weak clock refs, properties (`window-size`, `window-threshold`, `timeout`), signal `synced`.
- **Dependencies:** `GstObject` locking, GLib atomics/cond/mutex, regression utility (`gst_calculate_linear_regression`), class vfuncs (`wait`, `wait_async`, `unschedule`, timing functions).
- **Integration role:** Timebase for pipeline scheduling/synchronization and cross-clock alignment.
- **Risks:** Threading-heavy path (lock ordering and race sensitivity); IDs become unusable after unschedule; async callbacks can run on arbitrary threads; docs/code mismatch in `gst_clock_id_uses_clock` (`clock` documented nullable, function enforces non-null).
- **Study notes:** Key flow: internal time -> calibrated external time (monotonic clamp) -> waits/callbacks; master slaving samples periodically and recalibrates from observations.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstclock.h`
- **Purpose:** Public `GstClock` API/types/macros.
- **Important symbols/config:** time constants/conversion macros (`GST_SECOND`, `GST_TIME_ARGS`, timeval/timespec converters), `GstClockReturn`, `GstClockEntry`, `GstClockFlags`, class vtable contracts.
- **Dependencies:** GLib types plus `gstobject.h`.
- **Integration role:** Defines scheduler-facing ABI for all clock providers/consumers.
- **Risks:** Macros may evaluate arguments multiple times; custom clock subclasses must satisfy strict vfunc and threading expectations.
- **Study notes:** `GstClockID` ownership is explicit; wait APIs do not auto-unref IDs.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstcompat.h`
- **Purpose:** Backward-compat wrappers/macros for older GStreamer API names and behavior.
- **Important symbols/config:** Timestamp alias macros (`GST_BUFFER_TIMESTAMP` -> `PTS`), inline `gst_pad_set_caps()` via caps event, deprecated metadata/tag/message aliases.
- **Dependencies:** `gstpad.h`, event/pad APIs.
- **Integration role:** Transitional compatibility layer for legacy callers.
- **Risks:** Can mask modern semantics differences; compile-time guards around deprecations can make symbol availability confusing.
- **Study notes:** Prefer modern APIs directly in new code; treat this header as migration aid only.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstconfig.h.in`
- **Purpose:** Template for generated `gstconfig.h` build-time feature toggles and export/deprecation macros.
- **Important symbols/config:** subsystem disables (`GST_DISABLE_*`), padding constants, architecture-derived `GST_HAVE_UNALIGNED_ACCESS`, symbol visibility (`GST_API`, `GST_PLUGIN_EXPORT`), deprecation markers.
- **Dependencies:** Meson/autoconf substitution (`@...@` tokens), compiler/platform macros.
- **Integration role:** Global compile/ABI contract controlling what core features are built and how symbols are exported.
- **Risks:** Non-ABI-compatible when toggles differ; unknown architecture triggers hard `#error`; disabling subsystems requires full downstream rebuild.
- **Study notes:** This file is not directly installed as-is; generated header governs effective API surface.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstcontext.c`
- **Purpose:** Implementation of `GstContext`, a miniobject for sharing external context data across elements.
- **Important symbols/config:** fields: `context_type`, `GstStructure`, `persistent`; miniobject copy/free/writable/ref helpers; structure parent-refcount linkage.
- **Dependencies:** `gstminiobject`, `gststructure`, core init/debug categories.
- **Integration role:** Supports context propagation and bus-driven NEED/HAVE_CONTEXT negotiation.
- **Risks:** Writable structure access requires writable context; persistence semantics affect NULL-state retention and override behavior.
- **Study notes:** Context payload is always a structure named `"context"`; copy preserves persistence and deep-copies structure.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstcontext.h`
- **Purpose:** Public API/macros for `GstContext`.
- **Important symbols/config:** inline miniobject wrappers (unless disabled), constructors/getters, persistence and type checks.
- **Dependencies:** `gstminiobject.h`, `gststructure.h`.
- **Integration role:** Consumer-facing interface for setting/querying element contexts.
- **Risks:** Callers must treat returned structure pointers as owned by context unless using writable path.
- **Study notes:** Inline/non-inline dual path mirrors other miniobjects for build configurability.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstcontrolbinding.c`
- **Purpose:** Abstract base class attaching control logic to object properties (automation over time).
- **Important symbols/config:** construct-only properties `object` and `name`, constructor validation of target property flags (`WRITABLE`, `GST_PARAM_CONTROLLABLE`, not `CONSTRUCT_ONLY`), virtual methods for sync and value retrieval, disabled flag.
- **Dependencies:** `GstObject`, `GParamSpec`, `GValue`, weak refs, subclass-provided methods.
- **Integration role:** Bridge between `GstControlSource` outputs and concrete property updates.
- **Risks:** Missing subclass vfuncs degrade behavior to warnings/failure; type conversion fallback path can be incomplete; weak-ref ownership requires careful lifetime handling.
- **Study notes:** `get_g_value_array` emulates from primitive arrays when subclass lacks direct implementation.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstcontrolbinding.h`
- **Purpose:** Public type/class declarations for control bindings.
- **Important symbols/config:** class vfuncs (`sync_values`, `get_value`, `get_value_array`, `get_g_value_array`), public members `name`/`pspec`, disabled state APIs.
- **Dependencies:** `gstcontrolsource.h`, `gstclock` types via transitive includes.
- **Integration role:** Extensibility point for concrete binding strategies.
- **Risks:** `GST_CONTROL_BINDING_GET_CLASS` macro references `GST_TYPE_CONTOL_SOURCE` (likely typo) and may break/custom-build macro expansion.
- **Study notes:** ABI union with reserved padding indicates long-term binary compatibility strategy.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstcontrolsource.c`
- **Purpose:** Abstract base implementation for time->value control sources.
- **Important symbols/config:** instance function pointers `get_value` and `get_value_array`; wrappers validate timestamps and dispatch.
- **Dependencies:** `GstObject` base type, clock time semantics.
- **Integration role:** Upstream value providers consumed by control bindings.
- **Risks:** Calling before concrete binding/implementation yields runtime errors (`Not bound to a specific property yet!`).
- **Study notes:** Simplicity is intentional; behavior is defined by subclasses.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstcontrolsource.h`
- **Purpose:** Public declarations for control source base class and callback signatures.
- **Important symbols/config:** `GstTimedValue`, callback typedefs for single value and array sampling, instance fields exposing function pointers.
- **Dependencies:** `gstclock.h` for `GstClockTime`.
- **Integration role:** Shared API for automation curves/interpolators in the control subsystem.
- **Risks:** `GST_CONTROL_SOURCE_GET_CLASS` also uses `GST_TYPE_CONTOL_SOURCE` typo; potential macro/type lookup breakage.
- **Study notes:** Undefined samples are expected as `NAN` in array API contract.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstcpuid.c`
- **Purpose:** Runtime SIMD/ISA capability detection for x86 and ARM.
- **Important symbols/config:** one-time init via `g_once_init_enter/leave`, feature struct (`mmx`, `sse*`, `avx*`, `neon*`), platform-specific detection branches (CPUID/XGETBV, `getauxval`, Windows/Apple ARM shortcuts).
- **Dependencies:** compiler intrinsics/asm (`cpuid`, `_xgetbv`), platform headers (`hwcap`, `TargetConditionals`), GLib once/booleans.
- **Integration role:** Central feature probes for optimized code-path selection in higher-level components.
- **Risks:** Architecture/compiler branch complexity is fragile; duplicated `cpuid.sse2` assignment suggests minor maintenance noise; portability edge cases on unusual toolchains/platforms.
- **Study notes:** Detection considers OS-enabled XSAVE state for SSE/AVX, not just CPU feature bits.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstcpuid.h`
- **Purpose:** Public function declarations for runtime CPU capability queries.
- **Important symbols/config:** per-feature booleans for x86 (`mmx`..`avx2`) and ARM (`neon`, `neon64`), all `Since: 1.28` in implementation docs.
- **Dependencies:** `gstconfig.h`, GLib types.
- **Integration role:** Lightweight ABI for consumers to gate optimized implementations.
- **Risks:** API is boolean-only; callers needing richer topology/details must use other mechanisms.
- **Study notes:** No stateful object; all functions are process-global queries.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstdatetime.c`
- **Purpose:** Implementation of immutable, refcounted `GstDateTime` wrapper over `GDateTime`, including partial-date support and ISO-8601 parsing/serialization.
- **Important symbols/config:** `GstDateTimeFields` granularity enum, constructors from epochs/local/UTC/custom tz offset, `new_from_iso8601_string`, comparison helper, serialization with optional microseconds.
- **Dependencies:** GLib `GDateTime`/`GTimeZone`, miniobject system, `gstvalue` comparison constants.
- **Integration role:** Shared date-time representation across tags/metadata/events where partial precision and timezone matter.
- **Risks:** Parser accepts many variants and silently degrades to less-precise forms; compare ignores microseconds by design; timezone parsing is permissive but bounded.
- **Study notes:** Missing date in parse path is filled as “today” in provided timezone (or UTC), which is useful but semantically significant.

### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstdatetime.h`
- **Purpose:** Public API for `GstDateTime`.
- **Important symbols/config:** field-presence queries, accessors, many constructors, ISO-8601 conversion, GDateTime interop, ref/unref and autoptr cleanup.
- **Dependencies:** GLib/object types, generated config macros.
- **Integration role:** Stable ABI for all components requiring date/time transport with optional precision.
- **Risks:** Callers must check field presence before accessors to avoid invalid assumptions.
- **Study notes:** Type is boxed/miniobject-backed and explicitly immutable from API perspective.

