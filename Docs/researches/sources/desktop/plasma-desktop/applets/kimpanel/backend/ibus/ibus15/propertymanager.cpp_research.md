# Research: sources/desktop/plasma-desktop/applets/kimpanel/backend/ibus/ibus15/propertymanager.cpp

Source group: `group-011749-2b8a15ae4210`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/applets/kimpanel/backend/ibus/ibus15/app.cpp`
- **Purpose:** Qt/X11 application shell for the IBus 1.5 backend; owns bus lifecycle, panel object lifecycle, trigger-key grabbing, and keyboard-navigation flow.
- **Important symbols/config:** `USED_MASK` (Shift/Ctrl/Alt/Super), `XcbEventFilter`, `App::init/nameAcquired/nameLost`, `grabKey/ungrabKey`, `grabXKeyboard/ungrabXKeyboard`, `accept`, large `initIconMap()` GTK→KDE icon alias map.
- **Dependencies:** Qt (`QGuiApplication`, DBus watcher), XCB/X11 (`QX11Info`, key symbols, key grabs), GLib/GDBus signals, IBus bus/panel APIs.
- **Integration role:** Connects raw X11 key events to panel engine switching (`ibus_panel_impanel_navigate/move_next`), subscribes to DBus name events for `IBUS_SERVICE_PANEL`, and creates/attaches `IBusPanelImpanel`.
- **Risks:** X11-only path (not Wayland), subtle key-release logic around modifier mapping, repeated manual ref/unref ownership edges, possible config oddity in `getPrimaryModifier` (duplicate `GDK_LOCK_MASK` entry).

## `sources/desktop/plasma-desktop/applets/kimpanel/backend/ibus/ibus15/app.h`
- **Purpose:** Public interface/state for the app runtime and native event filter.
- **Important symbols/config:** `App::TriggerKey` (`QPair<uint,uint>`), `nativeEvent`, keyboard grab controls, trigger key setters, panel/name callbacks.
- **Dependencies:** IBus, XCB, Qt GUI/native event APIs, `panel.h`.
- **Integration role:** Contract consumed by `main.cpp` and `panel.cpp` (`ibus_panel_impanel_set_app`).
- **Risks:** Shared mutable state (`m_triggersList`, `m_keyboardGrabbed`, `m_doGrab`) is central to behavior correctness.

## `sources/desktop/plasma-desktop/applets/kimpanel/backend/ibus/ibus15/enginemanager.cpp`
- **Purpose:** Manages available engines, ordering, per-input-context engine memory, and next/prev navigation.
- **Important symbols/config:** `THRESHOLD=256` context cache bound; `setEngines`, `setUseGlobalEngine`, `navigate`, `moveToFirst`, `setOrder`, `engineOrder`.
- **Dependencies:** IBus engine descriptors, Qt containers (`QMap`, `QQueue`, `QStringList`), GLib string compare.
- **Integration role:** Core selection backend used by panel logic during focus changes, trigger navigation, and persisted engine ordering.
- **Risks:** `m_useGlobalEngine` is not initialized in ctor (undefined behavior until explicitly set); in-place list reordering may surprise callers holding positional assumptions.

## `sources/desktop/plasma-desktop/applets/kimpanel/backend/ibus/ibus15/enginemanager.h`
- **Purpose:** Declares engine ordering/context-mapping API.
- **Important symbols/config:** accessors `engines()/length()/useGlobalEngine()`, ordering methods, context methods.
- **Dependencies:** Qt core types + IBus.
- **Integration role:** Interface used by panel for engine policy and persistence.
- **Risks:** Ownership expectations of `IBusEngineDesc**` are implicit, not documented in header.

## `sources/desktop/plasma-desktop/applets/kimpanel/backend/ibus/ibus15/gdkkeynames_p.c`
- **Purpose:** Minimal key-name resolver (`name -> keysym`).
- **Important symbols/config:** `_gdk_keyval_from_name`, `_gdk_keys_name_compare`, `bsearch` over generated tables.
- **Dependencies:** `keyname-table.h`, `gdkkeysyms_p.h`, GLib C runtime.
- **Integration role:** Used by accelerator parser to convert textual key names from settings/hotkeys.
- **Risks:** Correctness depends entirely on sorted/generated table integrity.

## `sources/desktop/plasma-desktop/applets/kimpanel/backend/ibus/ibus15/gdkkeynames_p.h`
- **Purpose:** C API declaration for `_gdk_keyval_from_name`.
- **Important symbols/config:** `G_BEGIN_DECLS` C linkage wrapper.
- **Dependencies:** GLib headers.
- **Integration role:** Bridge header for `gtkaccelparse_p.c`.
- **Risks:** Internal/private API naming indicates vendored compatibility layer, not stable upstream ABI.

## `sources/desktop/plasma-desktop/applets/kimpanel/backend/ibus/ibus15/gdkkeysyms_p.h`
- **Purpose:** Vendored/generated keysym constant definitions (`GDK_KEY_*`).
- **Important symbols/config:** Massive macro set (X11 keysym namespace).
- **Dependencies:** None beyond preprocessor consumers.
- **Integration role:** Shared constant source for key parsing/resolution helpers.
- **Risks:** Snapshot drift from upstream GTK/X11 key definitions over time.

## `sources/desktop/plasma-desktop/applets/kimpanel/backend/ibus/ibus15/gtkaccelparse_p.c`
- **Purpose:** Parses GTK-style accelerator strings (e.g. `<Super>space`) into keyval + modifier mask.
- **Important symbols/config:** `_gtk_accelerator_parse`, token recognizers (`is_alt/is_ctrl/is_modx/...`), `GDK_*_MASK` handling.
- **Dependencies:** GLib, `gdkkeynames_p`, `gdkkeysyms_p`, local modifier enum.
- **Integration role:** Converts IBus `triggers` setting into `App` trigger key list.
- **Risks:** `<Meta>` intentionally ignored (commented out), `<Super>/<Hyper>` both mapped to `MOD4`, keycode forms (`0x..`) always treated as error, unknown tags are skipped permissively.

## `sources/desktop/plasma-desktop/applets/kimpanel/backend/ibus/ibus15/gtkaccelparse_p.h`
- **Purpose:** Declares local `GdkModifierType` bitmask and parse function.
- **Important symbols/config:** full modifier enum with `GDK_RELEASE_MASK` and aggregate `GDK_MODIFIER_MASK`.
- **Dependencies:** GLib.
- **Integration role:** Shared contract for accelerator parser and app trigger logic.
- **Risks:** Must stay bit-compatible with expected GDK semantics in parser/callers.

## `sources/desktop/plasma-desktop/applets/kimpanel/backend/ibus/ibus15/keyname-table.h`
- **Purpose:** Auto-generated static keyname datasets used for binary search lookups.
- **Important symbols/config:** `keynames` string blob, `gdk_key` struct, `gdk_keys_by_keyval`, `gdk_keys_by_name`.
- **Dependencies:** Included directly by `gdkkeynames_p.c`.
- **Integration role:** Data backbone for accelerator key-name resolution.
- **Risks:** Large static footprint; generated in 2006 snapshot, so update process/tooling knowledge is important if key coverage bugs appear.

## `sources/desktop/plasma-desktop/applets/kimpanel/backend/ibus/ibus15/main.cpp`
- **Purpose:** Process entrypoint.
- **Important symbols/config:** `ibus_init()`, `QT_IM_MODULE=compose`, `Qt::AA_DisableSessionManager`, `App app`.
- **Dependencies:** Qt core/gui and IBus init.
- **Integration role:** Boots the backend app loop and avoids recursive IM-module interference.
- **Risks:** Global env override can affect behavior of Qt input stack beyond this component.

## `sources/desktop/plasma-desktop/applets/kimpanel/backend/ibus/ibus15/panel.cpp`
- **Purpose:** Main IBus panel service implementation and KDE impanel DBus bridge.
- **Important symbols/config:** `IBusPanelImpanel` GObject type, DBus introspection XML (`org.kde.kimpanel.inputmethod`), settings schemas (`org.freedesktop.ibus.*`), engine/property serialization helpers, focus/state/update callbacks.
- **Dependencies:** IBus panel APIs, GObject/GDBus/GSettings, Qt core types, `App`, `EngineManager`, `PropertyManager`, `XkbLayoutManager`, accelerator parser.
- **Integration role:** Central mediator between IBus daemon state and KDE panel UI signals/actions (properties, lookup table, preedit, candidate selection, engine switching, config launch).
- **Risks:** `contains()` is buggy (`for (; strlist; ++strlist)` should check `*strlist`), creating potential out-of-bounds reads; many manual memory/refcount paths are error-prone; hard `exit(1)` on name loss; fork/exec path assumes `ibus-setup` availability.

## `sources/desktop/plasma-desktop/applets/kimpanel/backend/ibus/ibus15/panel.h`
- **Purpose:** Public C ABI for `IBusPanelImpanel` type and helper operations.
- **Important symbols/config:** GObject cast/type macros, version-conditional constructor signature, navigation/accept APIs.
- **Dependencies:** IBus headers; forward declaration of `App`.
- **Integration role:** Boundary used by `app.cpp` to create and drive panel behavior.
- **Risks:** Macro-heavy C API, correctness tied to proper GLib type usage.

## `sources/desktop/plasma-desktop/applets/kimpanel/backend/ibus/ibus15/propertymanager.cpp`
- **Purpose:** Stores and searches current IBus property tree.
- **Important symbols/config:** `setProperties`, recursive `searchList`, `updateProperty`.
- **Dependencies:** IBus prop list/property APIs, Qt `QByteArray`.
- **Integration role:** Used by panel to resolve property activation requests from KDE impanel and keep state synced.
- **Risks:** Recursive traversal assumes acyclic menu tree; key matching relies on mixed C-string/`QByteArray` comparison semantics.

## `sources/desktop/plasma-desktop/applets/kimpanel/backend/ibus/ibus15/propertymanager.h`
- **Purpose:** Declares property tree management interface.
- **Important symbols/config:** `property()`, `properties()`, `updateProperty()`.
- **Dependencies:** IBus + Qt core.
- **Integration role:** Lightweight abstraction around `IBusPropList` ownership/search.
- **Risks:** Ownership/lifetime rules of returned raw `IBusProperty*` are implicit and must be respected by callers.

