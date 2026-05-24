# Research: sources/desktop/gtk/gtk/gtkapplicationwindowprivate.h

Source group: `group-010508-a415f676eb47`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gtk/gtkapplication.c`
- **Purpose:** Core `GtkApplication` implementation: startup/shutdown, window lifecycle, action/accelerator plumbing, menu/resource autoloading, inhibit API, and state save/restore/autosave.
- **Important symbols/config:** `GtkApplicationPrivate`; signals `window-added`, `window-removed`, `query-end`, `save-state`, `restore-state`, `restore-window`; properties like `menubar`, `active-window`, `support-save`, `autosave-interval`; restore state variant schema `(a{sv}a{sv}a(a{sv}a{sv}))`.
- **Dependencies:** GApplication/GIO, GtkBuilder, GMenuModel, GtkIconTheme, GtkActionMuxer, `GtkApplicationImpl` backend abstraction, `GtkApplicationAccels`.
- **Integration role:** Top-level app orchestration layer that coordinates cross-platform session behavior through `GtkApplicationImpl`, while exposing stable app/window/menu/action APIs.
- **Risks/study notes:** Save/restore timing is subtle (`before_emit`, `pending_window_state`, kept last-window state); many behaviors are gated on registration/primary-instance; deprecated props still present for ABI/API continuity; Android service hold path is special-cased pre-startup.

### `sources/desktop/gtk/gtk/gtkapplication.h`
- **Purpose:** Public API contract for `GtkApplication`.
- **Important symbols/config:** Type macros, `GtkApplicationClass` vfunc slots (`save_state`, `restore_state`, `restore_window`), inhibit flags enum, API for windows/menubar/accels/state save-forget.
- **Dependencies:** `GApplication`, `GtkWindow`, `GMenuModel`, `GVariant` types.
- **Integration role:** Defines app-facing extension and usage points consumed by toolkit users and subclasses.
- **Risks/study notes:** Public ABI padding/vfunc layout must remain stable; deprecated APIs (help overlay/state-related annotations) need careful migration tracking.

### `sources/desktop/gtk/gtk/gtkapplicationaccels.c`
- **Purpose:** Internal accelerator registry mapping detailed action names to shortcut trigger trees.
- **Important symbols/config:** `GtkApplicationAccels` with `GListStore< GtkShortcut >`; `set/get/list` APIs; recursive trigger handling for `GtkAlternativeTrigger`.
- **Dependencies:** `g_action_parse_detailed_name`, `GtkShortcut`, `GtkNamedAction`, `gtk_accelerator_parse/name`.
- **Integration role:** Backing store used by `GtkApplication` to expose accelerator APIs and notify windows when key bindings change.
- **Risks/study notes:** Invalid action/accel strings only log critical and skip updates; first matching shortcut only for per-action lookup; behavior depends on exact trigger equivalence and target variant matching.

### `sources/desktop/gtk/gtk/gtkapplicationaccelsprivate.h`
- **Purpose:** Private declarations for accelerator subsystem.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE(GtkApplicationAccels)` and CRUD/query prototypes plus `get_shortcuts()`.
- **Dependencies:** GIO and private window headers.
- **Integration role:** Internal interface boundary between `GtkApplication` and accelerator implementation.
- **Risks/study notes:** Private header coupling means refactors affect multiple internal modules; return ownership semantics (`char**`) must stay consistent.

### `sources/desktop/gtk/gtk/gtkapplicationimpl.c`
- **Purpose:** Backend dispatch layer for platform-specific `GtkApplicationImpl` subclasses.
- **Important symbols/config:** Virtual method forwarding wrappers; default no-op class init; `gtk_application_impl_new()` selecting type by `GdkDisplay` runtime type.
- **Dependencies:** Backend GDK display headers (X11/Wayland/macOS/Android/Win32), `gtkapplicationprivate.h`.
- **Integration role:** Decouples platform/session/inhibit/menu-export details from core `GtkApplication`.
- **Risks/study notes:** Default no-op vfuncs can mask missing backend implementations; display-type selection order is critical for correct backend binding.

### `sources/desktop/gtk/gtk/gtkapplicationprivate.h`
- **Purpose:** Internal API and type definitions for application internals and backend interfaces.
- **Important symbols/config:** `GtkApplicationImpl` and `GtkApplicationImplClass` vfunc surface (startup, window tracking, inhibit, save/restore, state persistence); DBus-specific struct.
- **Dependencies:** window/application internals, action muxer, accels, GDBus.
- **Integration role:** Central private contract shared by `gtkapplication.c` and backend implementations.
- **Risks/study notes:** Large vfunc surface increases compatibility burden; private DBus fields imply stateful lifecycle complexity.

### `sources/desktop/gtk/gtk/gtkapplicationwindow.c`
- **Purpose:** `GtkApplicationWindow` implementation: window-scoped actions, optional local menubar rendering, help overlay handling, and window save-state signal.
- **Important symbols/config:** Private struct (`actions`, `menubar`, `show_menubar`, `id`, `help_overlay`); `GActionGroup/GActionMap` implementations; `show-menubar` property; `save-state` signal.
- **Dependencies:** `GtkWindow`, `GtkApplication`, `GtkPopoverMenuBar`, settings (`gtk-shell-shows-menubar`), remote action group hooks.
- **Integration role:** Bridges app-level menus/actions to per-window UX and action dispatch.
- **Risks/study notes:** Realize/unrealize hooks tied to settings notifications can be lifecycle-sensitive; deprecated `GtkShortcutsWindow` path still active; custom measure/allocate logic must remain consistent with child/baseline behavior.

### `sources/desktop/gtk/gtk/gtkapplicationwindow.h`
- **Purpose:** Public API for `GtkApplicationWindow`.
- **Important symbols/config:** Type macros, constructor, menubar visibility API, window ID getter, deprecated help-overlay API.
- **Dependencies:** `GtkWindow`, deprecated shortcuts header.
- **Integration role:** Exposes application-window behavior to app developers while preserving action namespace conventions (`win.*`).
- **Risks/study notes:** Deprecated overlay API remains part of ABI; class padding preserves extension room.

### `sources/desktop/gtk/gtk/gtkapplicationwindowprivate.h`
- **Purpose:** Minimal private header for window state save helper.
- **Important symbols/config:** `gtk_application_window_save_state(GtkApplicationWindow*, GVariantDict*)`.
- **Dependencies:** `gtkapplicationwindow.h`.
- **Integration role:** Used by `GtkApplication` restore/save pipeline to collect app-defined per-window state.
- **Risks/study notes:** New (2025) private boundary suggests ongoing save/restore refactoring; verify call sites for lifecycle safety.

### `sources/desktop/gtk/gtk/gtkaspectframe.c`
- **Purpose:** Aspect-ratio-preserving single-child container widget implementation.
- **Important symbols/config:** Properties `xalign`, `yalign`, `ratio`, `obey-child`, `child`; ratio clamps (`MIN_RATIO`, `MAX_RATIO`); cached minimum-size/baseline computation with binary search for non-constant request modes.
- **Dependencies:** `GtkWidget` measurement/allocation APIs, `GtkBuildable`, internal widget/private helpers.
- **Integration role:** Specialized layout widget used where child aspect constraints must be enforced.
- **Risks/study notes:** Measurement math and baseline interpolation are nuanced and easy to regress; cached minima invalidation depends on resize callback; numeric rounding paths (`ceil/floor/+0.5`) may produce edge-case off-by-ones.

### `sources/desktop/gtk/gtk/gtkaspectframe.h`
- **Purpose:** Public API for `GtkAspectFrame`.
- **Important symbols/config:** Constructor and property setter/getter APIs for ratio/alignment/child.
- **Dependencies:** `GtkWidget`.
- **Integration role:** App-facing entrypoint for aspect-preserving layout.
- **Risks/study notes:** API encourages runtime property changes; behavior depends on child request mode and visibility.

### `sources/desktop/gtk/gtk/gtkatcontext.c`
- **Purpose:** Abstract accessibility technology context core; manages accessible states/properties/relations, backend selection, realization lifecycle, naming/description computation, and AT notifications.
- **Important symbols/config:** Properties (`accessible-role`, `accessible`, `display`, `realized`), signal `state-change`, backend table (`AT-SPI`, `AccessKit`, `Test`) controlled by `GTK_A11Y`; relation reverse-link maintenance; ARIA-like naming policy table.
- **Dependencies:** Accessible/private value/set helpers, widget tree APIs, backend-specific context creators, optional platform gates (`HAVE_ACCESSKIT`, X11/Wayland).
- **Integration role:** Central adapter between GTK accessibility model and platform AT backends.
- **Risks/study notes:** Name/description computation is complex and recursive (duplicate suppression, hidden checks, nested-button special case); incorrect relation reverse-updates can desync graph semantics; realization ordering with non-widget accessibles is subtle.

### `sources/desktop/gtk/gtk/gtkatcontext.h`
- **Purpose:** Public/internal-declared API surface for `GtkATContext`.
- **Important symbols/config:** Internal type declaration macro, getters, factory `gtk_at_context_create`.
- **Dependencies:** `GtkAccessible`, enums/types.
- **Integration role:** Minimal stable access path for creating/querying AT contexts.
- **Risks/study notes:** Constructor behavior depends heavily on env/platform backend availability, not visible from header alone.

### `sources/desktop/gtk/gtk/gtkatcontextprivate.h`
- **Purpose:** Private AT context internals: bitmask change enums, object/class layout, full mutator/query/event API.
- **Important symbols/config:** `GtkAccessible*Change` bitflag enums via shifts; class vfuncs for state/platform/bounds/child/text updates; parent/sibling linkage helpers.
- **Dependencies:** accessible private headers and text interfaces.
- **Integration role:** Internal contract for backend implementations and core accessibility plumbing.
- **Risks/study notes:** Bit-shift enums assume bounded enum ranges; wide private API surface makes backend consistency and binary compatibility inside GTK critical.

### `sources/desktop/gtk/gtk/gtkbinlayout.c`
- **Purpose:** Simple layout manager for bin-like widgets, stacking layoutable children and taking max requisitions.
- **Important symbols/config:** `measure` loops children and maxes min/natural/baseline; `allocate` gives full allocation to each layoutable child.
- **Dependencies:** `GtkLayoutManager`, widget sibling traversal internals.
- **Integration role:** Reusable default for single-child/overlay-like container patterns.
- **Risks/study notes:** Despite “single child” description, code handles multiple children by stacking; baseline aggregation uses max baseline, which may be surprising in mixed children.

### `sources/desktop/gtk/gtk/gtkbinlayout.h`
- **Purpose:** Public declaration for `GtkBinLayout`.
- **Important symbols/config:** final type declaration and `gtk_bin_layout_new()`.
- **Dependencies:** `GtkLayoutManager`.
- **Integration role:** Exposes lightweight layout manager for container/widget implementations.
- **Risks/study notes:** Very small API; semantics mostly defined by `.c` behavior.

### `sources/desktop/gtk/gtk/gtkbitmaskprivate.h`
- **Purpose:** Private inline API for `GtkBitmask`, delegating implementation to included impl header.
- **Important symbols/config:** Inline operations for create/copy/free, set/get, set algebra, range invert, compare/intersect, string/debug print.
- **Dependencies:** GLib and `gtkallocatedbitmaskprivate.h`.
- **Integration role:** Performance-oriented utility abstraction used by internal subsystems needing compact bit sets.
- **Risks/study notes:** Inline/private design trades readability for speed; callers must respect ownership (possible immediate/non-allocated representations).

### `sources/desktop/gtk/gtk/gtkbitmaskprivateimpl.h`
- **Purpose:** Actual inline implementations for `GtkBitmask` operations, optimized for direct-bit vs allocated representations.
- **Important symbols/config:** Fast-path direct-bit ops with `GTK_BITMASK_N_DIRECT_BITS`; fallback to allocated helpers for large indices/complex operations.
- **Dependencies:** `gtkallocatedbitmask` helper functions and representation macros.
- **Integration role:** Core low-level bitset mechanics shared across internals.
- **Risks/study notes:** Representation polymorphism is subtle (pointer-encoded direct bits vs heap object); boundary handling around `end > GTK_BITMASK_N_DIRECT_BITS` and equality semantics can be bug-prone if assumptions drift.

