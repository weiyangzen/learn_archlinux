# Research: sources/desktop/gtk/gtk/a11y/gtkatspitextbufferprivate.h

Source group: `group-010566-a329a0ef2d20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gtk/a11y/gtkatspipango.c`
- **Purpose:** Implements AT-SPI text boundary slicing on top of `PangoLayout` (`before/at/after` for char, word, sentence, line boundaries).
- **Important symbols:** `gtk_pango_move_chars/words/sentences()`, `gtk_pango_is_inside_word/sentence()`, line helpers `pango_layout_get_line_before/at/after()`, and exported `gtk_pango_get_text_before/at/after()`.
- **Dependencies:** Pango log attrs (`PangoLogAttr`), UTF-8 offset conversions (`g_utf8_*`), `AtspiTextBoundaryType` from AT-SPI private types.
- **Integration role:** Called by editable AT-SPI text handlers to answer legacy boundary APIs (`GetTextBefore/At/AfterOffset`).
- **Risks:** Heavy reliance on caller-provided offset validity; out-of-range offsets can index `attrs[offset]`. Line computations mix byte indices and UTF-8 offsets correctly but are easy to regress.
- **Study notes:** Compare behavior with ATK/AT-SPI boundary semantics, especially word/sentence edges and wrapped-line behavior.

### `sources/desktop/gtk/gtk/a11y/gtkatspipangoprivate.h`
- **Purpose:** Private declarations for Pango/AT-SPI text slicing helpers.
- **Important symbols:** Prototypes for `gtk_pango_get_text_before/at/after()`.
- **Dependencies:** `pangocairo.h`, `gtkatspiprivate.h` (AT-SPI enums), `gtkpangoprivate.h`.
- **Integration role:** Internal contract between `gtkatspipango.c` and AT-SPI text interface implementations.
- **Risks:** Small API surface; correctness depends on consistent offset conventions (character offsets, not bytes).
- **Study notes:** Track all callers to ensure they pass normalized offsets.

### `sources/desktop/gtk/gtk/a11y/gtkatspiprivate.h`
- **Purpose:** Defines GTK-local AT-SPI enums/types (roles, states, relations, text boundary/granularity, coordinates, etc.).
- **Important symbols:** `AtspiRole`, `AtspiStateType`, `AtspiTextBoundaryType`, `AtspiTextGranularity`, `AtspiCoordType`, and forward decls for AT-SPI core objects.
- **Dependencies:** GLib only (`glib.h`).
- **Integration role:** Central type vocabulary shared by all AT-SPI backend files.
- **Risks:** Enum drift from upstream AT-SPI spec can break DBus interoperability expectations.
- **Study notes:** Validate enum order/values against AT-SPI protocol headers during upgrades.

### `sources/desktop/gtk/gtk/a11y/gtkatspiroot.c`
- **Purpose:** Implements AT-SPI application root object and bus registration lifecycle.
- **Important symbols/config:** `GtkAtSpiRoot` state (bus address/connection/base path/cache/event listeners), `ATSPI_ROOT_PATH`, `ATSPI_CACHE_PATH`, root DBus vtables (`root_application_vtable`, `root_accessible_vtable`), registration flow (`root_register()` → `Embed` → `on_registration_reply()`).
- **Dependencies:** GObject/GIO DBus APIs, GTK toplevel/window model, AT-SPI generated interface metadata, sandbox/Flatpak checks.
- **Integration role:** Entry point of GTK’s exported accessibility tree; owns cache, queues contexts before registration, emits `ChildrenChanged`, tracks event listeners to gate chattiness.
- **Risks:** Multiple loops unref a toplevel object before later property access in same iteration pattern; also `GetChildAtIndex` may `return` without replying on miss. Both are robustness hazards.
- **Study notes:** Map this against AT-SPI registry protocol (`org.a11y.atspi.Socket.Embed`, listener registration signals) and review object-lifetime handling carefully.

### `sources/desktop/gtk/gtk/a11y/gtkatspirootprivate.h`
- **Purpose:** Private interface for root object creation, registration, cache access, child-change notifications.
- **Important symbols:** `GtkAtSpiRoot`, `GtkAtSpiRootRegisterFunc`, `gtk_at_spi_root_queue_register()`, `gtk_at_spi_root_has_event_listeners()`.
- **Dependencies:** `gio/gio.h`, AT context/private AT-SPI type headers.
- **Integration role:** Used by context/cache code to register/unregister accessible contexts through the root.
- **Risks:** Callback-based registration ordering is subtle; consumers must tolerate deferred registration.
- **Study notes:** Trace call graph around `queue_register` to understand startup ordering.

### `sources/desktop/gtk/gtk/a11y/gtkatspiselection.c`
- **Purpose:** Implements AT-SPI Selection interface for several GTK widgets (`ListBox`, `ListView/GridView`, `FlowBox`, `ComboBox`, `StackSwitcher`, notebook tab list).
- **Important symbols:** Per-widget DBus vtables, dispatcher `gtk_atspi_get_selection_vtable()`, signal wiring helpers `gtk_atspi_connect_selection_signals()` / `disconnect`.
- **Dependencies:** Many widget internals (`gtklistbase`, `gtklistitembase`, selection models/bitsets), GIO DBus.
- **Integration role:** Bridges AT-SPI selection methods/properties to native widget selection models and emits change notifications via connected signals.
- **Risks:** `GtkComboBox` path has likely logic bugs (`IsChildSelected` assignment misuse; index handling inconsistent; `NSelectedChildren` treats index `0` as false). Some implementations intentionally expose partial semantics.
- **Study notes:** Test per-widget behavior against AT-SPI spec, especially index meaning (visible children vs model positions).

### `sources/desktop/gtk/gtk/a11y/gtkatspiselectionprivate.h`
- **Purpose:** Private declarations for selection vtable lookup and signal lifecycle helpers.
- **Important symbols:** `gtk_atspi_get_selection_vtable()`, `GtkAtspiSelectionCallback`, connect/disconnect APIs.
- **Dependencies:** `gio/gio.h`, public `gtkaccessible.h`.
- **Integration role:** Consumed by AT-SPI context layer when deciding whether to expose Selection interface.
- **Risks:** Callback signature is intentionally minimal (`gpointer data` only); callers must carry all context.
- **Study notes:** Ensure every connect path has matching disconnect path to avoid stale callbacks.

### `sources/desktop/gtk/gtk/a11y/gtkatspisocket.c`
- **Purpose:** Implements `GtkAtSpiSocket` for embedding remote accessible trees (AT-SPI socket bridge).
- **Important symbols:** `GtkAtSpiSocket` GObject + `GInitable` + `GtkAccessible`; props `bus-name`, `object-path`, `accessible-role`; `gtk_at_spi_socket_embed()`; async callback `socket_embedded_cb()`.
- **Dependencies:** GIO DBus, GTK AT context creation, AT-SPI backend availability.
- **Integration role:** Lets apps attach remote accessibility subtree by DBus ref; exposed as public API since GTK 4.14.
- **Risks:** Works only with AT-SPI backend; embed state is async and failure leaves socket hidden. Caller must provide valid bus/object path side channel.
- **Study notes:** Verify handshake expectations with remote `org.a11y.atspi.Socket.Embedded`.

### `sources/desktop/gtk/gtk/a11y/gtkatspisocket.h`
- **Purpose:** Public header for AT-SPI socket API.
- **Important symbols:** `GtkAtSpiSocket` type, constructor `gtk_at_spi_socket_new()`, getters for bus name/object path.
- **Dependencies:** Guarded include through `<gtk/a11y/gtkatspi.h>`, requires GTK compilation/public API macros.
- **Integration role:** Public surface for application code using remote a11y embedding.
- **Risks:** API availability gated to `GDK_AVAILABLE_IN_4_14`; consumers need version checks.
- **Study notes:** Confirm how it is documented in GTK a11y guide for subprocess/remote integration.

### `sources/desktop/gtk/gtk/a11y/gtkatspisocketprivate.h`
- **Purpose:** Private helpers for socket internals.
- **Important symbols:** `gtk_at_spi_socket_to_ref()`, `gtk_at_spi_socket_embed()`.
- **Dependencies:** GIO, `gtkaccessible.h`, public socket header.
- **Integration role:** Used by internal context/export code to turn socket into `(bus,path)` ref and trigger embedding.
- **Risks:** Thin wrapper; lifecycle correctness depends on caller timing.
- **Study notes:** Track where embed is triggered relative to context realization.

### `sources/desktop/gtk/gtk/a11y/gtkatspitext.c`
- **Purpose:** Implements AT-SPI Text interface for two paths: `GtkAccessibleText` and `GtkEditable`.
- **Important symbols:** Granularity mapper `atspi_granularity_to_gtk()`, vtables `accessible_text_vtable` and `editable_vtable`, dispatcher `gtk_atspi_get_text_vtable()`, text signal bridge (`TextChanged`, connect/disconnect).
- **Dependencies:** GTK accessible-text/editable APIs, Pango helpers (`gtkatspipango`/`gtkpangoprivate`), coordinate translation utils, GIO DBus.
- **Integration role:** Main DBus method/property handler for text querying, caret/selection control, attributes, and text change notifications.
- **Risks:** Several unsupported methods return DBus errors by design; potential bug spots include nullable `GBytes` handling and mixed legacy/new API behavior differences.
- **Study notes:** Validate parity between AccessibleText and Editable branches; they intentionally diverge in supported features.

### `sources/desktop/gtk/gtk/a11y/gtkatspitextbuffer.c`
- **Purpose:** Text-boundary helpers for `GtkTextView`/`GtkTextBuffer` using iter APIs and display-line navigation.
- **Important symbols:** `gtk_text_view_get_text_before/at/after()` and `gtk_text_view_get_string_at()`.
- **Dependencies:** `GtkTextIter`, `GtkTextView` private display-line methods, AT-SPI boundary/granularity enums.
- **Integration role:** Backend utility for text widgets where buffer/iter semantics are required instead of raw Pango layout slicing.
- **Risks:** Boundary behavior near start/end and wrapped lines is subtle; incorrect assumptions can desync offsets returned to AT clients.
- **Study notes:** Compare with `gtkatspipango.c` semantics; they solve similar APIs via different substrate (iter vs layout attrs).

### `sources/desktop/gtk/gtk/a11y/gtkatspitextbufferprivate.h`
- **Purpose:** Private declarations for `GtkTextView` AT-SPI boundary/granularity helper functions.
- **Important symbols:** Prototypes for `get_text_before/at/after` and `get_string_at`.
- **Dependencies:** `gtkatspiprivate.h`, public `gtktextview.h`.
- **Integration role:** Internal bridge consumed by text interface implementations.
- **Risks:** Offset type is `int`; very large buffers could stress assumptions.
- **Study notes:** Keep conventions aligned with AT-SPI offsets used elsewhere.

### `sources/desktop/gtk/gtk/a11y/gtkatspitextprivate.h`
- **Purpose:** Private interface for text vtable lookup and text/selection change callback plumbing.
- **Important symbols:** `gtk_atspi_get_text_vtable()`, callback typedefs, connect/disconnect functions.
- **Dependencies:** `gio/gio.h`, `gtkaccessible.h`.
- **Integration role:** Entry points used by AT-SPI context object to attach text interface and event hooks.
- **Risks:** Event callback contracts are stringly typed (`kind` strings like `"insert"`), so typo/compat risks exist.
- **Study notes:** Audit all emitters/consumers for `kind` vocabulary consistency.

### `sources/desktop/gtk/gtk/a11y/gtkatspiutils.c`
- **Purpose:** Shared AT-SPI utilities: role mapping, null refs, children-changed emission, coordinate translation.
- **Important symbols:** `gtk_atspi_role_for_context()`, `gtk_at_spi_null_ref()`, `gtk_at_spi_emit_children_changed()`, coordinate translators to/from accessible space.
- **Dependencies:** GTK role enums, `GtkAccessible` geometry APIs, scrolled-window type checks, GIO signal emission.
- **Integration role:** Common helper layer used across root/component/text implementations.
- **Risks:** Coordinate translation loops currently unref parent objects before subsequent use in-loop pattern, which is a lifetime hazard; also screen coordinate path returns `(0,0)` sentinel behavior.
- **Study notes:** High-priority file for correctness review because mapping/geometry bugs propagate to many interfaces.

### `sources/desktop/gtk/gtk/a11y/gtkatspiutilsprivate.h`
- **Purpose:** Private header exposing shared utility function signatures.
- **Important symbols:** Role mapping, null ref, children-changed, coordinate translation prototypes.
- **Dependencies:** `gtkatspiprivate.h`, `gtkatcontextprivate.h`.
- **Integration role:** Cross-module contract for AT-SPI backend internals.
- **Risks:** None beyond ensuring signatures stay in sync with implementation.
- **Study notes:** Useful anchor for quickly finding shared ATSPI helper entry points.

### `sources/desktop/gtk/gtk/a11y/gtkatspivalue.c`
- **Purpose:** Implements AT-SPI Value interface for range-like accessibles.
- **Important symbols:** `handle_value_get_property()`, `handle_value_set_property()`, `value_vtable`, `gtk_atspi_get_value_vtable()`.
- **Dependencies:** `GtkAccessibleRange`, AT-context property API, DBus variant marshaling.
- **Integration role:** Exposes min/max/current/text value properties and allows setting `CurrentValue`.
- **Risks:** Unknown/missing properties mostly fall back to `0.0` rather than hard errors, which can mask incomplete widget metadata.
- **Study notes:** Check property mapping against ARIA/value semantics; `MinimumIncrement` is hard-coded due no direct ARIA counterpart.

### `sources/desktop/gtk/gtk/a11y/gtkatspivalueprivate.h`
- **Purpose:** Private declaration for Value interface vtable dispatcher.
- **Important symbols:** `gtk_atspi_get_value_vtable()`.
- **Dependencies:** `gio/gio.h`, `gtkaccessible.h`.
- **Integration role:** Called by AT-SPI context to conditionally expose Value interface.
- **Risks:** Minimal; behavior entirely in `.c` implementation.
- **Study notes:** Keep interface exposure logic aligned with widget capability checks.

### `sources/desktop/gtk/gtk/a11y/meson.build`
- **Purpose:** Build manifest for GTK accessibility backend sources.
- **Important symbols/config:** `gtk_a11y_backends` selection (`atspi` on Unix, optional `accesskit`), source file lists, installed public header list (`gtkatspisocket.h` + umbrella `gtkatspi.h`).
- **Dependencies:** Meson options/env (`os_unix`, `accesskit_dep`).
- **Integration role:** Controls which backend code is compiled and what a11y public headers are installed.
- **Risks:** Backend gating differences across platforms can hide regressions in non-default backend paths.
- **Study notes:** Use this file to scope backend-specific test matrices and packaging expectations.

