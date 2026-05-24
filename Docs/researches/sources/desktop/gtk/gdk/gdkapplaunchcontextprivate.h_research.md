# Research: sources/desktop/gtk/gdk/gdkapplaunchcontextprivate.h

Source group: `group-010451-6d617e905c12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gdk/COPYING`
- Purpose: Repository copy of GNU LGPL 2.1 license text governing redistribution/modification terms.
- Important symbols/configuration: Defines “work based on the Library” vs “work that uses the Library”, and distribution obligations for static/shared linking.
- Dependencies: Legal metadata only; no code/runtime dependency.
- Integration role: Establishes licensing conditions for GDK sources and downstream distributors.
- Risks: Packaging/compliance risk if binary distribution ignores Section 6 relinking/source requirements.
- Study notes: Focus on Sections 2, 5, 6, and 10 for practical obligations in app+library distribution.

### `sources/desktop/gtk/gdk/filetransferportal.c`
- Purpose: Implements Unix-only file transfer portal bridge for clipboard/DnD serialization via `org.freedesktop.portal.FileTransfer`.
- Important symbols/configuration: `file_transfer_proxy` singleton; async chain `StartTransfer` → chunked `AddFiles` (16 FDs/message) → `RetrieveFiles`; MIME types `application/vnd.portal.filetransfer` and legacy `application/vnd.portal.files`.
- Dependencies: GIO/GDBus, `GUnixFDList`, GLib async (`GTask`), GDK content serializer/deserializer APIs, Unix `open/fcntl`.
- Integration role: Registers content serializers/deserializers for `G_TYPE_FILE` and `GDK_TYPE_FILE_LIST` when portal is available.
- Risks: Drops non-path `GFile`s; portal absence hard-fails with `G_IO_ERROR_NOT_SUPPORTED`; depends on session bus FD passing limits.
- Study notes: Trace task-data keys (`"key"`, `"files"`) and lifetime management in async callbacks.

### `sources/desktop/gtk/gdk/filetransferportalprivate.h`
- Purpose: Private declarations for file transfer portal registration and async API.
- Important symbols/configuration: `file_transfer_portal_register[_files|_retrieve_files]` and corresponding `_finish` functions.
- Dependencies: `<gio/gio.h>` async types and `GError`.
- Integration role: Internal contract consumed by GDK portal/content-transfer code.
- Risks: Private ABI only; signature drift can silently break internal call sites.
- Study notes: Mirrors GLib async pattern (`start`/`finish`) exactly.

### `sources/desktop/gtk/gdk/gdk-keysyms-update.py`
- Purpose: Generator script for `gdkkeysyms.h` from xorgproto headers.
- Important symbols/configuration: `KEYSYMDEF_URL`, `XF86KEYSYM_URL`, `get_and_filter_header()`, `_EVDEVK()` numeric normalization, duplicate/misspelling workaround mapping.
- Dependencies: Python `requests`, regex, filesystem write in exclusive mode.
- Integration role: Build-time maintenance tool, not runtime library code.
- Risks: Pulls from moving `master` URLs; no `raise_for_status()`; 5s timeout may be flaky offline/CI.
- Study notes: Deterministic output format uses `GDK_KEY_` prefix and normalized hex constants.

### `sources/desktop/gtk/gdk/gdk.c`
- Purpose: Core GDK initialization/runtime utilities: debug parsing, feature toggles, resource registration, portal policy, text-direction helpers.
- Important symbols/configuration: `gdk_initialized`, `gdk_debug_keys`, `gdk_feature_keys`, `stash_and_unset_environment()`, `gdk_display_should_use_portal()`, `gdk_parse_debug_var()`.
- Dependencies: GLib/GIO, DBus session bus, FriBidi, internal GDK subsystems (content serializers, display, resources).
- Integration role: Early process setup and global behavior switchboard for many subsystems.
- Risks: Portal checks use synchronous DBus calls (latency/error surface); environment mutation timing sensitive; feature/debug env parsing can change behavior globally.
- Study notes: Portal decision precedence is explicit: debug flags → explicit disables → sandbox check → environment availability/version.

### `sources/desktop/gtk/gdk/gdk.h`
- Purpose: Public umbrella header for GDK.
- Important symbols/configuration: Sets `__GDK_H_INSIDE__` during includes; pulls nearly all public modules.
- Dependencies: Entire public GDK header graph.
- Integration role: Single include entrypoint (`<gdk/gdk.h>`) enforced by include guards in child headers.
- Risks: Large include surface increases compile impact; ordering/regression risk when adding/removing headers.
- Study notes: Good map of public API domains (clipboard, content, rendering, textures, surfaces, Vulkan, etc.).

### `sources/desktop/gtk/gdk/gdkapplaunchcontext.c`
- Purpose: `GdkAppLaunchContext` implementation layered on `GAppLaunchContext`.
- Important symbols/configuration: Property `display`; fields `workspace`, `timestamp`, `icon`, `icon_name`; vfunc hooks for display/startup notify/launch failed.
- Dependencies: GObject, GIO app launch context, `GdkDisplay`.
- Integration role: Supplies graphical launch metadata (display/workspace/focus-steal timestamp/icon hints).
- Risks: `get_startup_notify_id` currently returns `NULL` and `launch_failed` is empty in this base implementation.
- Study notes: Backend-specific behavior is expected elsewhere; this file mainly stores and exposes launch hints.

### `sources/desktop/gtk/gdk/gdkapplaunchcontext.h`
- Purpose: Public API for `GdkAppLaunchContext`.
- Important symbols/configuration: Type macros, getters/setters for display/desktop/timestamp/icon/icon-name.
- Dependencies: `gdktypes.h` and `GIcon`/GType ecosystem.
- Integration role: Application-facing surface for launch-context customization.
- Risks: Desktop/workspace semantics are backend-specific (not universally effective).
- Study notes: Include guard enforces inclusion through `<gdk/gdk.h>`.

### `sources/desktop/gtk/gdk/gdkapplaunchcontextprivate.h`
- Purpose: Private struct/class definitions for `GdkAppLaunchContext`.
- Important symbols/configuration: `_GdkAppLaunchContext` layout and class-cast macros.
- Dependencies: Public launch context header and `gdktypes.h`.
- Integration role: Internal ABI used by implementation and backend internals.
- Risks: Direct struct access ties callers to private layout.
- Study notes: Confirms stored launch metadata fields used by setters in `.c`.

### `sources/desktop/gtk/gdk/gdkarrayimpl.c`
- Purpose: Header-style macro template implementing a reusable dynamic array utility.
- Important symbols/configuration: Configuration macros (`GDK_ARRAY_*`), prealloc/null-terminated/by-value/free-func modes; ops like `init`, `reserve`, `splice`, `append`, `steal`.
- Dependencies: GLib memory/assert/error helpers.
- Integration role: Internal generic container used by multiple GDK components via macro specialization.
- Risks: Misconfigured macro set can cause subtle ABI/ownership bugs; oversize reserve triggers `g_error()` abort.
- Study notes: `splice` is the core primitive; many behaviors derive from it.

### `sources/desktop/gtk/gdk/gdkcairo.c`
- Purpose: Public Cairo helper functions and region extraction from surfaces.
- Important symbols/configuration: `gdk_cairo_set_source_rgba`, `gdk_cairo_rectangle`, `gdk_cairo_region`, deprecated `gdk_cairo_set_source_pixbuf`, `gdk_cairo_region_create_from_surface`.
- Dependencies: Cairo, GdkPixbuf (deprecated path), `GdkTexture`.
- Integration role: Bridges GDK types and Cairo drawing idioms.
- Risks: Region-from-surface path can be expensive (`A1` scanline walk); deprecated pixbuf path still present for compatibility.
- Study notes: `_gdk_cairo_surface_extents` accounts for device offsets before region operations.

### `sources/desktop/gtk/gdk/gdkcairo.h`
- Purpose: Public declarations for Cairo integration helpers.
- Important symbols/configuration: API availability/deprecation markers (`4.6`, `4.20`).
- Dependencies: GDK types, Cairo/PangoCairo, deprecated pixbuf header.
- Integration role: Stable API facade for callers doing Cairo interop.
- Risks: Consumers relying on deprecated APIs need migration planning.
- Study notes: `gdk_cairo_draw_from_gl` remains declared but deprecated in favor of texture/node workflows.

### `sources/desktop/gtk/gdk/gdkcairocontext.c`
- Purpose: Abstract `GdkCairoContext` draw-context wrapper and Cairo context creation helper.
- Important symbols/configuration: `gdk_cairo_context_cairo_create()` validates in-frame state, clips to render region, applies surface scale.
- Dependencies: `GdkDrawContext`, Cairo, `GdkSurface`.
- Integration role: Backend-specific cairo context creation hook exposed through common API.
- Risks: Returns `NULL` if called outside frame lifecycle; API deprecated in 4.18.
- Study notes: Actual Cairo object creation is delegated to class vfunc `cairo_create`.

### `sources/desktop/gtk/gdk/gdkcairocontext.h`
- Purpose: Public type/API header for `GdkCairoContext`.
- Important symbols/configuration: type macros and deprecated `gdk_cairo_context_cairo_create`.
- Dependencies: `gdktypes.h`, Cairo type usage.
- Integration role: Public typing around Cairo draw contexts.
- Risks: Deprecated entrypoint encourages migration to render-node flow.
- Study notes: Autoptr cleanup macro provided.

### `sources/desktop/gtk/gdk/gdkcairocontextprivate.h`
- Purpose: Private class/instance definitions for Cairo context subclasses.
- Important symbols/configuration: `GdkCairoContextClass` with `cairo_create` vfunc.
- Dependencies: `gdkdrawcontextprivate.h`, Cairo.
- Integration role: Backend implementations plug their context creation here.
- Risks: Private API; misuse can break draw lifecycle invariants.
- Study notes: Minimal struct indicates behavior is almost entirely virtual.

### `sources/desktop/gtk/gdk/gdkcairoprivate.h`
- Purpose: Internal inline utilities for Cairo format mapping, color-state-aware source setup, region math, and offscreen surface handling.
- Important symbols/configuration: `gdk_cairo_format_for_depth`, color-stop helpers with `GdkColorState`, `gdk_cairo_surface_convert_color_state`, `gdk_cairo_create_similar_surface`.
- Dependencies: Cairo, Graphene, GDK color/memory format internals.
- Integration role: Shared low-level helpers for rendering backends and effects.
- Risks: Numeric transforms/scale math are precision-sensitive; relies on Cairo map/unmap correctness (note includes upstream Cairo workaround comment).
- Study notes: Useful reference for pixel-grid snapping and region affine transforms.

### `sources/desktop/gtk/gdk/gdkcicpparams.c`
- Purpose: `GdkCicpParams` GObject builder/holder for CICP tuple values used to create color states.
- Important symbols/configuration: Properties `color-primaries`, `transfer-function`, `matrix-coefficients`, `range`; defaults to “unspecified” (`2`) plus narrow range.
- Dependencies: GObject property system, `gdkcolorstateprivate` conversion entrypoints.
- Integration role: Public API object for constructing/inspecting CICP-backed `GdkColorState`.
- Risks: Setters accept broad uint range; unsupported tuples fail later in `build_color_state`.
- Study notes: Explicit-notify properties make it suitable for bindings/UI editors.

### `sources/desktop/gtk/gdk/gdkcicpparams.h`
- Purpose: Public declarations for `GdkCicpParams` and `GdkCicpRange`.
- Important symbols/configuration: `GDK_DECLARE_INTERNAL_TYPE`, per-field getters/setters, `gdk_cicp_params_build_color_state`.
- Dependencies: GDK public types and `GError`.
- Integration role: API contract for color-state construction via standardized CICP codes.
- Risks: `GDK_DECLARE_INTERNAL_TYPE` suggests nuanced visibility/ABI expectations.
- Study notes: Enumerates range semantics (narrow vs full) clearly for callers.

### `sources/desktop/gtk/gdk/gdkcicpparamsprivate.h`
- Purpose: Private CICP tuple struct/helpers and internal constructors.
- Important symbols/configuration: `GdkCicp` struct; `gdk_cicp_equal`, `gdk_cicp_normalize`, `gdk_cicp_equivalent`.
- Dependencies: `gdkcicpparams.h`.
- Integration role: Shared logic for comparing/normalizing tuples in color-state internals.
- Risks: Equivalence normalization encodes specific assumptions (e.g., 6→5 mappings) that must stay aligned with standards support.
- Study notes: Distinguishes exact equality vs functional equivalence.

### `sources/desktop/gtk/gdk/gdkclipboard.c`
- Purpose: Core `GdkClipboard` implementation with local/remote ownership, async read/write/store, format negotiation, and value conversion.
- Important symbols/configuration: Private state (`display`, `formats`, `content`, `local`), class vfuncs (`claim`, `read`, `store`), signal `changed`, helpers for `read_value_async`, `set_*`.
- Dependencies: GObject/GIO async (`GTask`, streams), `GdkContentProvider`, serializer/deserializer pipeline, `gdk_pipe_io_stream`.
- Integration role: Central clipboard abstraction used by display backends and app-facing APIs.
- Risks: Async flow has many conversion branches; format negotiation failures produce runtime `G_IO_ERROR_NOT_SUPPORTED`; local/remote state may change mid-operation.
- Study notes: Key design is “prefer direct local value; fall back to mime stream + deserialize”.

### `sources/desktop/gtk/gdk/gdkclipboard.h`
- Purpose: Public clipboard API declarations.
- Important symbols/configuration: Async read/store APIs, typed convenience readers (`text`, `texture`), content setters.
- Dependencies: GDK types, GIO async primitives.
- Integration role: App-facing clipboard contract.
- Risks: Async-only patterns require robust callback/cancellation/error handling by callers.
- Study notes: `get_content()` may be `NULL` even when clipboard exists (empty or remote-owned).

### `sources/desktop/gtk/gdk/gdkclipboardprivate.h`
- Purpose: Private clipboard class ABI and internal helpers.
- Important symbols/configuration: `GdkClipboardClass` vfunc table, internal `gdk_clipboard_new`, `claim_remote`, internal write helpers.
- Dependencies: Public clipboard header plus content format/provider internals.
- Integration role: Backend extension point for platform clipboard implementations.
- Risks: Vfunc contract is critical; backend mismatch can break transfers.
- Study notes: Separates external API from backend transport responsibilities.

### `sources/desktop/gtk/gdk/gdkcolor.c`
- Purpose: Out-of-line wrappers/utilities for internal `GdkColor` struct lifecycle, conversion, predicates, and string formatting.
- Important symbols/configuration: init/copy/finish wrappers, `gdk_color_is_srgb`, `gdk_color_from_rgba`, `gdk_color_print`.
- Dependencies: `gdkcolorimpl.h` inline core, `GdkColorState`, `GdkRGBA`.
- Integration role: Maintains callable symbols/docs while core mechanics live in inlines.
- Risks: Equality compares raw floats; strict equality may be fragile after conversions.
- Study notes: Alpha semantics are standardized in value slot 3 across color states.

### `sources/desktop/gtk/gdk/gdkcolordefs.h`
- Purpose: Shared low-level color math constants/functions (transfer functions and conversion matrices).
- Important symbols/configuration: OETF/EOTF implementations (sRGB, gamma, PQ, HLG, BT.709), XYZ/RGB matrices, YUV matrices, OKLab/LMS matrices.
- Dependencies: `glib.h`, `math.h`; intentionally no other includes.
- Integration role: Numeric backbone reused by color-state implementation and tests.
- Risks: Precision/sign handling and matrix correctness are critical; small errors propagate visibly in rendering.
- Study notes: Header explicitly designed as shareable “math core” with minimal coupling.

### `sources/desktop/gtk/gdk/gdkcolorimpl.h`
- Purpose: Inline implementation of core `GdkColor` operations behind macro aliases.
- Important symbols/configuration: `_gdk_color_init`, `_gdk_color_convert`, `_gdk_color_to_float`, opacity/clear thresholds.
- Dependencies: `gdkcolorprivate.h`, `gdkcolorstateprivate.h`.
- Integration role: Performance-sensitive internals used broadly without function-call overhead.
- Risks: Macro aliasing can obscure call sites/debugging; ownership correctness (`color_state_ref/unref`) is mandatory.
- Study notes: Conversion fast-path avoids transform when source/target color states are equal.

### `sources/desktop/gtk/gdk/gdkcolorprivate.h`
- Purpose: Private `GdkColor` type definition and function declarations.
- Important symbols/configuration: Struct with `GdkColorState*` + unioned component naming (`r/g/b/a`, `red/green/blue/alpha`, `values[4]`), layout assertions.
- Dependencies: GDK color-state and RGBA headers.
- Integration role: Internal canonical color representation across rendering/color modules.
- Risks: Relies on union/layout assumptions (guarded with static asserts; special-cased for MSVC).
- Study notes: Includes `gdkcolorimpl.h` to bind declarations to inline implementations.

### `sources/desktop/gtk/gdk/gdkcolorstate.c`
- Purpose: Main `GdkColorState` implementation: predefined states, CICP-derived dynamic states, conversion graph, equality/equivalence, and metadata.
- Important symbols/configuration: Boxed type lifecycle, default states (`srgb`, `srgb-linear`, `rec2100-pq`, `rec2100-linear`), builtin states (`oklab`, `oklch`), transform macros, `gdk_color_state_new_for_cicp`.
- Dependencies: `gdkcolordefs.h` math core, `gdkcicpparamsprivate.h`, GLib i18n/errors.
- Integration role: Central color-management engine used by color, texture, and rendering paths.
- Risks: Complex conversion pipeline (transfer funcs + matrices + YUV/range mapping) is high-risk for subtle correctness regressions; clipping/narrow-range transforms can be lossy.
- Study notes: Understand vfunc model (`get_convert_to/from`) and fallback through default color states to reason about conversion coverage.

