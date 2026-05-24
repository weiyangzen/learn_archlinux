# Research: sources/desktop/gtk/demos/widget-factory/widget-factory.gresource.xml

Source group: `group-010404-e50cb0427f46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/demos/widget-factory/widget-factory.c`

**Purpose**
- Main GTK Widget Factory demo app entrypoint and controller logic.
- Exercises a large cross-section of GTK widgets/interactions for theme, accessibility, action, and behavior testing.

**Important symbols/configuration**
- App/window action wiring:
  - `app_entries[]` in `main()` for application-wide actions (`about`, `quit`, `open`, toggles/radios).
  - `win_entries[]` in `activate()` for window-scoped actions (`dark`, `theme`, `search`, `print`, etc.).
- Global state:
  - `page_stack`, `current_page`, `pulse_time`, `pulse_entry_mode`, `actions` (formatting action group).
- Custom GTypes:
  - `MyTextView` (`G_DEFINE_TYPE`) overrides `snapshot_layer` to draw adjustable-opacity background texture.
  - `GTestPermission` (`GPermission` subclass) simulates lock/unlock permission behavior.
- Resource-driven UI/bootstrap:
  - Loads CSS and UI from resources (`widget-factory.css`, `widget-factory.ui`).
  - Exposes symbolic icon paintables via `builder_add_symbolic()`.
- Async operations:
  - File dialog callback (`file_chooser_response`), background image loading (`background_loaded_cb`), threaded texture loading (`load_texture_in_thread`).

**Dependencies**
- GTK4/GDK/GSK/Cairo/Pango, GLib/GIO/GObject/GModule.
- GResource assets and builder IDs must match `.ui` + `.gresource.xml`.
- Optional host filesystem dependency: `/usr/share/backgrounds/gnome` for dynamic background choices.

**Integration role**
- Central coordinator tying together declarative UI (`widget-factory.ui`) and runtime behavior.
- Registers callbacks into `GtkBuilderCScope`, connects signals, binds properties/actions, and sets accelerators.
- Demonstrates theme/contrast switching, accessibility invalid/error states, context menus, drag/drop, media playback, print flow, and lock-button permission interactions.

**Risks / sharp edges**
- Heavy use of `g_object_get_data()` string keys: weak compile-time safety; runtime breakage if UI IDs/keys drift.
- Shared static mutable state (`current_page`, `actions`, pulse globals) can cause coupling and surprises if expanded to multi-window/multi-view use.
- Uses deprecated APIs in guarded blocks (`G_GNUC_BEGIN_IGNORE_DEPRECATIONS`), increasing future maintenance cost.
- Hardcoded external path (`/usr/share/backgrounds/gnome`) is environment-specific.
- Async/lifecycle complexity: callbacks can outlive UI expectations if object ownership assumptions change.

**Study notes**
- Good reference for GTK action architecture (`GActionMap`, stateful actions, accelerators).
- Useful pattern examples: custom widget subclassing, `GTask` threading, `GtkBuilderCScope` callback registration, `GtkPopoverMenu` contextual menus, and accessibility state/relation updates.
- Most behavior is intentionally demo-oriented (breadth over strict architecture purity).

---

## `sources/desktop/gtk/demos/widget-factory/widget-factory.css`

**Purpose**
- Minimal app-specific style overrides used by the widget factory demo.

**Important symbols/configuration**
- `.small-button`: removes padding and outline width.
- `.toolbar`: forces symbolic icon style via `-gtk-icon-style: symbolic`.

**Dependencies**
- Applied at runtime by `gtk_css_provider_load_from_resource()` in `activate()`.
- Requires matching widget CSS classes set from UI/C code.

**Integration role**
- Lightweight visual normalization to better showcase widget/theme behavior in the demo.

**Risks**
- Very small footprint; low risk.
- Relies on class naming consistency with UI definitions.

**Study notes**
- Demonstrates resource-loaded CSS injection at `GTK_STYLE_PROVIDER_PRIORITY_APPLICATION`.

---

## `sources/desktop/gtk/demos/widget-factory/widget-factory.gresource.xml`

**Purpose**
- Declares bundled runtime resources for the demo (UI XML, CSS, icons, media, images).

**Important symbols/configuration**
- Multiple `<gresource prefix="...">` blocks:
  - `/org/gtk/WidgetFactory4`: `widget-factory.ui`, `widget-factory.css`, icons, images, video.
  - `/org/gtk/WidgetFactory4/gtk`: `help-overlay.ui`.
- `preprocess="xml-stripblanks"` for UI XML files.
- Alias mapping:
  - `data/scalable/apps/org.gtk.WidgetFactory4.svg` aliased to `icons/scalable/apps/org.gtk.WidgetFactory4.svg`.

**Dependencies**
- C code expects exact resource paths (e.g. `/org/gtk/WidgetFactory4/widget-factory.ui`, image/video/icon paths).
- GTK icon/paintable loading and threaded texture loading depend on these entries being present and correct.

**Integration role**
- Resource contract between build system and runtime loader; enables fully self-contained demo assets (except optional external backgrounds directory).

**Risks**
- Any path/alias drift breaks runtime loads silently or via warnings.
- Resource bloat can increase binary/resource size.
- Duplicate-prefix blocks require careful maintenance to avoid accidental omissions.

**Study notes**
- Good example of organizing mixed assets (UI/CSS/SVG/GPA/JPG/WEBM) under consistent resource namespaces for GTK apps.

