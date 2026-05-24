# Research: sources/desktop/gtk/gtk/gtkwidgetprivate.h

Source group: `group-010563-76d9d7ae73cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/gtkwidgetprivate.h`

**Purpose**
- Internal contract for `GtkWidget`: private state layout, internal helpers, and non-public APIs used across GTK core.
- Defines how widgets track lifecycle, layout/render state, hierarchy, event controllers, CSS/accessibility context, and focus/tooltips.

**Important symbols/configuration**
- `struct _GtkWidgetPrivate`: dense bitfield-driven state (`realized`, `mapped`, `visible`, `sensitive`, expand/allocate/draw flags, alignment, overflow, etc.).
- `GtkWidgetSurfaceTransformData` + callback API:
  - `gtk_widget_add_surface_transform_changed_callback()`
  - `gtk_widget_remove_surface_transform_changed_callback()`
- Internal lifecycle/layout hooks: `gtk_widget_root/unroot`, `gtk_widget_render`, `gtk_widget_snapshot`, resize/allocate helpers.
- Event/focus internals: `gtk_widget_event`, `gtk_widget_run_controllers`, focus movement helpers, crossing synthesis.
- Accessibility hooks: `gtk_widget_realize_at_context`, `gtk_widget_set_accessible_role`.
- Inline fast-path getters (`_gtk_widget_get_parent`, `_gtk_widget_get_root`, `_gtk_widget_get_state_flags`, etc.).

**Dependencies**
- Pulls in many GTK internals (`gtkactionmuxerprivate.h`, `gtkrootprivate.h`, `gtksizerequestcacheprivate.h`, `gtkeventcontrollerprivate.h`, etc.).
- Rendering/math dependencies via GSK and Graphene (`GskRenderNode`, `graphene_matrix_t`).

**Integration role**
- Serves as the shared internal “backplane” between widget subclasses, layout/rendering paths, event dispatch, CSS state, and accessibility.

**Risks**
- High coupling: many subsystems depend on this layout/API; mistakes can cause broad regressions.
- Bitfield/state-flag interactions are subtle (visibility/realize/map/focus/allocate ordering).
- Callback/cache lifecycle (`surface_transform_data`, controller lists) is error-prone for leaks or stale pointers.

**Study notes**
- Trace state transitions first: `visible`/`mapped`/`realized` + resize/allocate flags.
- Then map event path: `gtk_widget_event` → controller phases → crossing/focus propagation.
- Compare inline getters with corresponding mutators to understand invariants.

---

## `sources/desktop/gtk/gtk/gtkwin32.c`

**Purpose**
- Win32-specific GTK runtime helpers:
  - Load system DLLs under GTK’s embedded manifest context.
  - Compute install-relative `lib`, `share`, `etc`, locale/data prefix paths.

**Important symbols/configuration**
- `this_module()` from `__ImageBase` to identify current GTK module handle.
- `EMPIRIC_MANIFEST_RESOURCE_INDEX` fallback (`2`) if manifest resource lookup fails.
- `_gtk_load_dll_with_libgtk3_manifest(const wchar_t *dll_name)`:
  - Enumerates manifest resources, creates/activates `ACTCTX`, loads DLL, deactivates/releases context.
  - Explicitly documents one-time leak of loaded module handle (intended with one-time init).
- `_gtk_get_libdir/_localedir/_datadir/_sysconfdir/_data_prefix`:
  - Derive from `g_win32_get_package_installation_directory_of_module()`.

**Dependencies**
- Win32 APIs (`CreateActCtx`, `ActivateActCtx`, `LoadLibrary`, resource enumeration).
- GLib Win32 helpers for paths/locale conversion.

**Integration role**
- Bridges GTK portability layer with Windows loader/manifest behavior and installation layout discovery.

**Risks**
- Manifest fallback index is heuristic; packaging/resource layout changes could break assumptions.
- DLL handle leak is intentional but must stay constrained to one-time call sites.
- Locale path conversion uses non-UTF-8-aware boundary (`bindtextdomain` expectations), so encoding handling is sensitive.

**Study notes**
- Verify where `_gtk_load_dll_with_libgtk3_manifest()` is called (`g_once_init_enter` style expected).
- Check packaging/toolchain expectations around embedded manifest resource ordering.

---

## `sources/desktop/gtk/gtk/gtkwindow.c`

**Purpose**
- Core implementation of `GtkWindow` as a toplevel widget/root/native:
  - Properties/signals/actions
  - Realize/map/unmap/unrealize lifecycle
  - Focus, keyboard, pointer/grab handling
  - Size negotiation and decoration/CSD behavior
  - Window-manager interactions (maximize/fullscreen/minimize/present/startup-id)

**Important symbols/configuration**
- `GtkWindowPrivate`: central mutable state (child/titlebar/focus/default widgets, display/surface/renderer, modality/decorations, fullscreen/maximized/tiled, startup IDs, cursor/focus tracking).
- GObject/class setup:
  - Rich property table (`title`, `modal`, `display`, `gravity`, `maximized`, `fullscreened`, etc.).
  - Signals: `activate-focus`, `activate-default`, `enable-debugging`, `close-request`, `force-close`.
  - Actions: `default.activate`, `window.minimize`, `window.toggle-maximized`, `window.close`.
- Interface integration:
  - `GtkAccessible`, `GtkBuildable`, `GtkNative`, `GtkRoot`, `GtkShortcutManager`.
- Size/layout path:
  - `gtk_window_measure`, `gtk_window_compute_default_size`, `toplevel_compute_size`, `gtk_window_update_csd_size`.
- Event/input path:
  - Controllers for resize cursor, key visibility behavior, legacy focus events, menubar accel.
  - Pointer focus/grab bookkeeping (`GtkPointerFocus` list).
- Decoration/backends:
  - CSD decision via backend + `GTK_CSD` env.
  - Backend-specific sections for X11/Wayland/Win32/Mac/Broadway.

**Dependencies**
- Broad internal GTK/GDK/GSK stack: CSS engine, snapshot/rendering, icon theme, shortcuts, accessibility, tooltip, inspector/debugger.
- Backend-specific GDK headers and behavior gates (`#ifdef GDK_WINDOWING_*`).

**Integration role**
- Central orchestration point between widget tree and platform toplevel surface.
- Exposes high-level API while coordinating async/compositor-managed state with internal GTK focus/style/accessibility models.

**Risks**
- Very high complexity and statefulness; many reentrancy guards (`in_emit_close_request`, `in_emit_force_close`) indicate fragile call sequences.
- Async WM/compositor state vs requested state can diverge; property notifications must remain consistent.
- CSD/shadow/edge-constraint math and hit-testing are easy regression points across backends/scales.
- Focus/pointer crossing synthesis is intricate; ordering bugs can break keyboard nav, grabs, and controller reset behavior.

**Study notes**
- Read in passes:
  1. Type/class init (properties/signals/actions/interfaces),
  2. Lifecycle (`show/map/realize` and reverse),
  3. Size computation path,
  4. Focus/pointer/grab mechanics,
  5. Backend conditionals and CSD policy.
- Track “requested vs actual” state fields (`is_set_*` vs `state`/notify) to understand async behavior.

