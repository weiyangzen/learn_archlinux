# Research: sources/desktop/gtk/gtk/gtkimcontextwaylandprivate.h

Source group: `group-010535-605b97cad80d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/gtkimcontextwayland.c`
- **Purpose:** Wayland-specific `GtkIMContext` implementation using `zwp_text_input_v3`; handles IM focus, surrounding text sync, preedit/commit flow, OSK activation, and styling of preedit segments.
- **Important symbols/config:** `GtkIMContextWaylandGlobal` (per-display protocol state), `GtkIMContextWayland` (per-context state), `TEXT_INPUT_SUPPORTED_PROTOCOL_VERSION=2`, serial tracking (`serial`, `done_serial`), pending vs current preedit/commit buffers.
- **Dependencies:** GDK Wayland APIs, unstable text-input-v3 protocol client header, GTK IM internals, CSS node/style internals, Pango attrs, Cairo rects.
- **Integration role:** Registered as IM module extension `"wayland"`; cooperates with `gtkimmodule.c` backend selection and with widget focus/cursor/surrounding callbacks to keep compositor IM state consistent.
- **Risks:** Complex async state machine (enter/leave/focus_in/out + `done` serials) is fragile; UTF-8 byte/char conversions in delete-surrounding are error-prone; preedit hint segmentation logic is intricate and easy to regress; protocol-version-gated features can silently diverge across compositors.
- **Study notes:** Trace event lifecycle around `text_input_done()` + `notify_im_change()` first; then preedit styling path (`text_input_preedit_hint` -> CSS node lookup -> Pango attrs). Verify suspicious branches carefully (e.g., style-change callback early return and preedit hint array indexing).

## `sources/desktop/gtk/gtk/gtkimcontextwaylandprivate.h`
- **Purpose:** Private declaration surface for Wayland IM context type and raw text protocol accessor.
- **Important symbols/config:** `gtk_im_context_wayland_get_type()`, `gtk_im_context_wayland_get_text_protocol(GdkDisplay*)`.
- **Dependencies:** GLib object system, GDK display, Wayland proxy types.
- **Integration role:** Lets other GTK internals detect/use underlying Wayland text-input proxy without exposing this publicly.
- **Risks:** Returns raw `wl_proxy*`; misuse/lifetime assumptions outside owner code can break ABI expectations.
- **Study notes:** Follow callers of `gtk_im_context_wayland_get_text_protocol()` to understand who depends on compositor protocol direct access.

## `sources/desktop/gtk/gtk/gtkimmodule.c`
- **Purpose:** Core IM module loader/selector; creates contexts by ID, chooses default IM backend per display/env/settings, registers extension point, scans loadable IM modules.
- **Important symbols/config:** `GTK_IM_MODULE_EXTENSION_POINT_NAME`, built-in IDs (`simple`, `none`, `wayland`, etc.), `_gtk_im_module_get_default_context_id()`, `gtk_im_modules_init()`.
- **Dependencies:** GIO extension point/module APIs, GTK settings, backend-specific GDK checks (`WAYLAND/X11/WIN32/...`), optional backend-private IM headers.
- **Integration role:** Central policy layer between platform/backend capabilities and actual `GtkIMContext` instantiation.
- **Risks:** Backend matching depends on runtime registry queries; env/settings misconfiguration falls through with warnings; absence of any IM module is fatal (`g_error`).
- **Study notes:** Read in order: `match_backend` -> `lookup_immodule` -> default selection; then module scanning path for dynamic providers.

## `sources/desktop/gtk/gtk/gtkimmodule.h`
- **Purpose:** Public macro definition for IM module extension point name.
- **Important symbols/config:** `#define GTK_IM_MODULE_EXTENSION_POINT_NAME "gtk-im-module"`.
- **Dependencies:** GTK public headers.
- **Integration role:** Shared constant connecting providers and loader code.
- **Risks:** Constant mismatch would break discovery/registration globally.
- **Study notes:** Very small API surface; mostly semantic anchor for extension system.

## `sources/desktop/gtk/gtk/gtkimmoduleprivate.h`
- **Purpose:** Private prototypes for IM module lifecycle and default-context selection.
- **Important symbols/config:** `gtk_im_modules_init`, `gtk_im_module_ensure_extension_point`, `_gtk_im_module_create`, `_gtk_im_module_get_default_context_id`.
- **Dependencies:** GDK, `GtkIMContext`, immodule public macro header.
- **Integration role:** Internal contract consumed by `GtkIMMulticontext` and GTK startup paths.
- **Risks:** Internal callers must respect init ordering (`ensure_extension_point` before lookups).
- **Study notes:** Pair with `gtkimmodule.c`; header is strictly orchestration entry points.

## `sources/desktop/gtk/gtk/gtkimmulticontext.c`
- **Purpose:** `GtkIMMulticontext` proxy that delegates to a selected concrete IM context and allows runtime switching.
- **Important symbols/config:** private state (`delegate`, `context_id`, `context_id_aux`, focus/cursor/use_preedit flags), `gtk_im_multicontext_set_delegate()`, `get_effective_context_id()`, signal forwarding callbacks.
- **Dependencies:** `gtkimmoduleprivate.h` (for create/default selection), GTK settings (`gtk-im-module` notify), core `GtkIMContext` signals and properties.
- **Integration role:** Text widgets typically use this wrapper so user/system settings can swap backend IM engines transparently.
- **Risks:** Delegate replacement must preserve transient state (focus, cursor, surrounding, purpose/hints); signal disconnect/reconnect ordering errors can cause dropped IM events.
- **Study notes:** Focus on delegate lifecycle and propagation: create, bind signals, propagate properties, teardown/reset on settings/context-id changes.

## `sources/desktop/gtk/gtk/gtkimmulticontext.h`
- **Purpose:** Public API/type declarations for `GtkIMMulticontext`.
- **Important symbols/config:** type macros, `gtk_im_multicontext_new`, `get_context_id`, `set_context_id`.
- **Dependencies:** public `GtkIMContext` API.
- **Integration role:** Exposes switchable IM context abstraction to GTK users.
- **Risks:** Legacy macro-style type API plus mutable context ID can be misused if callers assume immutable delegate.
- **Study notes:** API is small; behavior details live in `.c` delegate management.

## `sources/desktop/gtk/gtk/gtkinscription.c`
- **Purpose:** Lightweight text-display widget (`GtkInscription`) optimized for fixed/allocated areas rather than size-to-content behavior like `GtkLabel`.
- **Important symbols/config:** defaults (`DEFAULT_MIN_CHARS/LINES`, align defaults), properties (`text`, `attributes`, `markup`, `overflow`, wrap/alignment/min/nat sizing), `GtkAccessibleText` interface implementation.
- **Dependencies:** Pango layout/attrs/metrics, GTK CSS/style snapshotting, accessibility internals, widget measure/allocate/snapshot hooks.
- **Integration role:** Used where fast, constrained text rendering is needed (e.g., list/cell contexts) with explicit overflow semantics.
- **Risks:** Size calculation intentionally approximate (char/line metrics); markup parse failure path warns and exits; attribute lifetime/cleanup paths should be audited carefully.
- **Study notes:** Understand three core paths: measure (fast/no height-for-width), allocate (overflow mode behavior), snapshot/accessibility mapping from layout coordinates.

## `sources/desktop/gtk/gtk/gtkinscription.h`
- **Purpose:** Public API for `GtkInscription`.
- **Important symbols/config:** `GtkInscriptionOverflow` enum, constructor, text/attrs/markup API, overflow/wrap and sizing/alignment getters/setters.
- **Dependencies:** `GtkWidget`, Pango types.
- **Integration role:** Consumer-facing contract for fixed-area text rendering widget introduced in GTK 4.8.
- **Risks:** API consumers may assume `GtkLabel`-like sizing behavior; this widget intentionally differs.
- **Study notes:** Review with `.c` to understand semantics of `min/nat` properties and overflow handling.

## `sources/desktop/gtk/gtk/gtkinscriptionprivate.h`
- **Purpose:** Internal helper declarations for inscription layout access/location.
- **Important symbols/config:** `gtk_inscription_get_layout`, `gtk_inscription_get_layout_location`.
- **Dependencies:** public inscription type and Pango layout.
- **Integration role:** Enables internal modules (notably accessibility) to query exact layout geometry.
- **Risks:** Internal callers depend on stable layout coordinate convention.
- **Study notes:** Cross-check with accessible text extents/offset code in `.c`.

## `sources/desktop/gtk/gtk/gtkistringprivate.h`
- **Purpose:** Inline small-string utility (`IString`) with small-buffer optimization (inline 24-byte storage, heap fallback).
- **Important symbols/config:** fields `n_bytes`, `n_chars`, `u.buf/u.str`; ops `set/clear/append/prepend`, space/unicode predicates.
- **Dependencies:** GLib UTF-8 helpers and allocation APIs, C string/memory ops.
- **Integration role:** Internal performance helper for frequent short UTF-8 string manipulations while tracking byte and char lengths.
- **Risks:** Caller must maintain invariants (`n_bytes/n_chars` correctness); functions like `istring_ends_with_space` assume non-empty string; prepend/append transitions inline<->heap are sensitive.
- **Study notes:** Treat as low-level utility: audit every caller for empty-string guards and correct length bookkeeping.

## `sources/desktop/gtk/gtk/gtkjoinedmenu.c`
- **Purpose:** `GMenuModel` implementation that presents multiple menu models as one concatenated mutable model.
- **Important symbols/config:** `GtkJoinedMenu` with `GArray<Menu>`, offset calculators (`get_offset_at_index/model`), forwarding of item attribute/link access, change propagation via `"items-changed"`.
- **Dependencies:** GIO `GMenuModel` virtual methods/signals, GLib arrays/object/signal lifecycle helpers.
- **Integration role:** Composition utility for menu assembly where sections come from independent models but need unified presentation and mutation notifications.
- **Risks:** Offset math must remain exact during insert/remove and upstream change events; assumes submodels remain valid while joined; mutability semantics are delegated.
- **Study notes:** Verify event propagation path (`gtk_joined_menu_on_items_changed`) and cleanup (`clear_menu`) for signal disconnection correctness.

## `sources/desktop/gtk/gtk/gtkjoinedmenuprivate.h`
- **Purpose:** Private API for creating/manipulating `GtkJoinedMenu`.
- **Important symbols/config:** constructor, append/prepend/remove-by-model/remove-by-index, `get_n_joined`.
- **Dependencies:** GIO `GMenuModel`.
- **Integration role:** Internal interface used by GTK menu-building code to compose models dynamically.
- **Risks:** Index-based removal requires caller synchronization with current joined order.
- **Study notes:** Pair with `.c` for behavior; header is straightforward.

## `sources/desktop/gtk/gtk/gtkkineticscrolling.c`
- **Purpose:** Physics engine for kinetic scrolling with two phases: deceleration in bounds and critically damped spring overshoot recovery.
- **Important symbols/config:** `GtkKineticScrollingPhase`, coefficients `c1/c2`, friction params (`decel_friction`, `overshoot_friction`), bounds (`lower/upper`), `overshoot_width`.
- **Dependencies:** GLib time/constants, math (`exp`, `fabs`, `round`).
- **Integration role:** Reusable internal primitive for smooth inertial scrolling behavior in GTK scrollers/gestures.
- **Risks:** Parameter tuning strongly affects UX; thresholds (`fabs(velocity)<0.1`, `fabs(pos)<0.1`) are heuristic; dynamic bound updates during overshoot can produce edge behavior.
- **Study notes:** Model is explicit ODE solution; read comments + `tick()` transitions to understand phase switching and clamp/re-init logic.

## `sources/desktop/gtk/gtk/gtkkineticscrollingprivate.h`
- **Purpose:** Private API/type declarations for kinetic scrolling engine.
- **Important symbols/config:** `GtkKineticScrollingChange` flags, constructor/update/tick/stop/free functions.
- **Dependencies:** GLib types.
- **Integration role:** Internal contract used by higher-level scrolling widgets/controllers.
- **Risks:** Callers must provide monotonic frame times and sensible friction/bounds values.
- **Study notes:** Use alongside `.c` to map API usage to phase machine behavior.

