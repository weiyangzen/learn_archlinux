# Research: sources/desktop/gtk/demos/gtk-demo/component_filter.ui

Source group: `group-010373-818fcb968355`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/demos/gtk-demo/alienplanet.glsl`
- **Purpose:** Full-screen raymarch shader rendering a stylized alien landscape with procedural terrain, sky gradients, suns, dust, and a distant planet.
- **Important symbols/config:** Marching controls (`MAX_ITER`, `TOLERANCE`, `MIN/MAX_DISTANCE`), fractal terrain (`noize1/2`, `height` overloads with LOD), shading pipeline (`march`, `normal`, `skyColor`, `getColor`), camera in `getSample1`.
- **Dependencies/integration:** Expects Shadertoy-style uniforms (`iTime`, `iResolution`) and `mainImage` entrypoint used by GTK shader demo plumbing.
- **Risks/study notes:** Performance-sensitive due repeated height queries and raymarch loop; precision/tuning constants strongly affect artifacts; good study target for SDF-ish terrain + atmospheric composition patterns.

### FILE: `sources/desktop/gtk/demos/gtk-demo/animated.gpa`
- **Purpose:** Grappa/GTK animation SVG asset showing layered circular strokes with fade and segment animation.
- **Important symbols/config:** `gpa:*` metadata (`version`, `keywords`, `state`), per-element animation fields (`gpa:animation-type`, `direction`, `duration`) and transition fields (`fade`, `transition-duration`).
- **Dependencies/integration:** Requires GTK Grappa parser/renderer (`xmlns:gpa='https://www.gtk.org/grappa'`), likely consumed as animated icon/demo asset.
- **Risks/study notes:** Behavior depends on runtime support for GPA attributes; useful minimal example of declarative per-path animation in SVG.

### FILE: `sources/desktop/gtk/demos/gtk-demo/apple-red.png`
- **Purpose:** Binary PNG image asset (appears icon-sized; header indicates 48x48 RGBA).
- **Important symbols/config:** No source-level symbols; image metadata/content only.
- **Dependencies/integration:** Consumed by UI/resource bundles where referenced by name/path.
- **Risks/study notes:** Not human-reviewable in text form; verify visually and via resource manifest when tracing usage.

### FILE: `sources/desktop/gtk/demos/gtk-demo/application.c`
- **Purpose:** Standalone `GtkApplication` demo implementing app/window subclasses, actions, menus, file-open flow, and template-backed UI.
- **Important symbols/config:** `DemoApplication`, `DemoApplicationWindow`; action tables `app_entries` and `win_entries`; async file open (`GtkFileDialog` + callback); template binding to `/application_demo/application.ui`; menubar from `/application_demo/menus.ui`.
- **Dependencies/integration:** Tight coupling with `application.ui`; uses `GSettings` schema `org.gtk.Demo4.Application`; participates in session restore (`restore_window`); companion launcher in `application_demo.c`.
- **Risks/study notes:** Manual object-data message stack is simple but easy to misuse; action state handling is spread across activate/state handlers; check small allocation lifetimes in about/version formatting if refactoring.

### FILE: `sources/desktop/gtk/demos/gtk-demo/application.ui`
- **Purpose:** GtkBuilder template for `DemoApplicationWindow` with toolbar row, infobar, text editor area, status label, and tool menu model.
- **Important symbols/config:** Template class name must match C type; IDs bound in C (`menubutton`, `infobar`, `message`, `status`, `buffer`, `toolmenu`); buffer signals (`changed`, `mark-set`) wired to C callbacks.
- **Dependencies/integration:** Loaded via `gtk_widget_class_set_template_from_resource` in `application.c`; action names map to `app.*`/`win.*` actions there.
- **Risks/study notes:** Callback/ID mismatches break at runtime; static layout/default size is intentionally minimal for demo.

### FILE: `sources/desktop/gtk/demos/gtk-demo/application_demo.c`
- **Purpose:** Wrapper demo entry that launches the separate `gtk4-demo-application` process and monitors its D-Bus name.
- **Important symbols/config:** `g_bus_watch_name` on `org.gtk.Demo4.App`; `name_seen`/`placeholder` lifecycle; `g_spawn_command_line_async` launch; D-Bus `org.gtk.Actions.Activate("quit")` call for toggled close behavior.
- **Dependencies/integration:** Integrates with `application.c` executable and its app ID/object path; used from main gtk-demo process as a child-demo bridge.
- **Risks/study notes:** External process dependency and bus availability can fail silently except warning; placeholder lifecycle is bus-state driven.

### FILE: `sources/desktop/gtk/demos/gtk-demo/aspect_frame.c`
- **Purpose:** Demonstrates `GtkAspectFrame` behavior with adjustable ratio and natural-aspect image framing.
- **Important symbols/config:** Slider bound directly to aspect-frame `"ratio"` via `g_object_bind_property`; two aspect frames (user-controlled label, natural-ratio picture); CSS class `aspect-frame-demo`.
- **Dependencies/integration:** Loads `/aspect_frame/aspect_frame.css` and `/aspect_frame/ducky.png`; toggled singleton window pattern used across demos.
- **Risks/study notes:** Uses global display provider insertion (scope wider than widget); useful reference for property binding and aspect-frame semantics.

### FILE: `sources/desktop/gtk/demos/gtk-demo/aspect_frame.css`
- **Purpose:** Visual debugging styles for aspect frame demo.
- **Important symbols/config:** Selectors `.aspect-frame-demo aspectframe` and child selector add red/blue dotted borders.
- **Dependencies/integration:** Applied in `aspect_frame.c` through a `GtkCssProvider`.
- **Risks/study notes:** CSS node names must match GTK internals; intended for demo clarity, not production styling.

### FILE: `sources/desktop/gtk/demos/gtk-demo/assistant.c`
- **Purpose:** Multi-step wizard demo using deprecated `GtkAssistant`.
- **Important symbols/config:** Page creation helpers (`create_page1..4`), completion gating via `on_entry_changed`, simulated apply-progress loop via `g_timeout_add`, commit on page index 3.
- **Dependencies/integration:** Self-contained UI in code; uses global `progress_bar`; guarded with `G_GNUC_BEGIN_IGNORE_DEPRECATIONS`.
- **Risks/study notes:** Global widget pointer is fragile if multiple instances were allowed; demo intentionally uses deprecated API for legacy coverage.

### FILE: `sources/desktop/gtk/demos/gtk-demo/background.jpg`
- **Purpose:** Binary JPEG background asset (header indicates 300x300).
- **Important symbols/config:** No code symbols; contains image data and JFIF metadata.
- **Dependencies/integration:** Likely used by blend/CSS visual demos through resource references.
- **Risks/study notes:** Text dump is not inspectable; verify usage via resource/CSS references when tracing.

### FILE: `sources/desktop/gtk/demos/gtk-demo/bbb.png`
- **Purpose:** Binary PNG asset (header indicates 48x48 RGBA; includes embedded profile/metadata).
- **Important symbols/config:** Image-only content.
- **Dependencies/integration:** Used by demos/resources where referenced by filename or resource path.
- **Risks/study notes:** Requires visual inspection for semantic meaning.

### FILE: `sources/desktop/gtk/demos/gtk-demo/blendmodes.ui`
- **Purpose:** Builder UI for CSS blend-mode demo with mode list + stack of visual examples.
- **Important symbols/config:** Main IDs (`window`, `scrolledwindow`, `stack`); three `GtkStackPage`s (`Ducky`, `Blends`, `CMYK`) with style classes (`duck`, `gradient`, `blend0/1/2`, `red/blue/cyan/...`).
- **Dependencies/integration:** Designed to be paired with external C logic and CSS provider that fills blend-mode options and class styling.
- **Risks/study notes:** Heavy reliance on CSS classes; without matching stylesheet/logic, UI is structurally present but visually incomplete.

### FILE: `sources/desktop/gtk/demos/gtk-demo/blends.png`
- **Purpose:** Binary PNG asset used in blend-mode visuals.
- **Important symbols/config:** Image-only; no executable symbols.
- **Dependencies/integration:** Referenced by blend mode demo resources/CSS.
- **Risks/study notes:** Inspect visually to validate expected blending example.

### FILE: `sources/desktop/gtk/demos/gtk-demo/brick.png`
- **Purpose:** Binary PNG texture/illustration asset.
- **Important symbols/config:** Image data with metadata (`Inkscape` marker present).
- **Dependencies/integration:** Used by visual demos (likely blend/filter backgrounds).
- **Risks/study notes:** Functional meaning depends on external reference path usage.

### FILE: `sources/desktop/gtk/demos/gtk-demo/brick2.png`
- **Purpose:** Additional binary PNG texture/illustration asset (larger dimensions than `brick.png`).
- **Important symbols/config:** Image-only content.
- **Dependencies/integration:** Companion texture in same visual demo family.
- **Risks/study notes:** Track via resource manifests/CSS to distinguish where `brick` vs `brick2` is applied.

### FILE: `sources/desktop/gtk/demos/gtk-demo/builder.c`
- **Purpose:** Demonstrates loading classic UI from GtkBuilder XML, wiring actions, shortcuts, and status feedback.
- **Important symbols/config:** `win_entries` action table; timeout-backed status message API (`status_message`, `pop_message`); global shortcuts mapped to `win.*` actions via `GtkShortcutController`.
- **Dependencies/integration:** Loads `/builder/demo.ui`; expects objects `window1`, `aboutdialog1`, `statusbar1`; uses action group inserted on window.
- **Risks/study notes:** Global shortcut scope can surprise in larger apps; status timeout stored in object data requires careful cleanup (handled with `remove_timeout`).

### FILE: `sources/desktop/gtk/demos/gtk-demo/clipboard.c`
- **Purpose:** Clipboard + drag-and-drop demo for text, image, color, file, and folder data.
- **Important symbols/config:** Copy/paste dispatch by stack page names; async reads via `gdk_clipboard_read_value_async`; DnD via `GtkDropTarget` and `GtkDragSource` (`drag_prepare`, `on_drop`); dynamic button sensitivity logic.
- **Dependencies/integration:** Paired tightly with `clipboard.ui`; uses builder C-scope callbacks and object data (`copy-button`, `file`); includes `demoimage.h`.
- **Risks/study notes:** String-based page routing is brittle if UI names change; file-path display uses local-path assumptions (`g_file_peek_path` may be `NULL` for non-native URIs).

### FILE: `sources/desktop/gtk/demos/gtk-demo/clipboard.ui`
- **Purpose:** Declarative UI for clipboard demo with source chooser/stack, copy-paste controls, drop target, and destination stack.
- **Important symbols/config:** Source modes (`Text/Color/Image/File/Folder`) bound to `source_stack.visible-child-name`; many accessibility labels/relations; drag source and drop target signals wired to C callbacks.
- **Dependencies/integration:** Requires callback set from `clipboard.c`; IDs (`source_stack`, `dest_stack`, `copy_button`, `paste_button`) are directly consumed there.
- **Risks/study notes:** Strong coupling to exact visible-child names and widget tree shape (C logic traverses children).

### FILE: `sources/desktop/gtk/demos/gtk-demo/cmy.jpg`
- **Purpose:** Binary JPEG asset (CMY/CMYK-themed image, based on embedded comment).
- **Important symbols/config:** Image-only data; comment mentions Wikimedia source.
- **Dependencies/integration:** Likely used in blend/separation visual demos.
- **Risks/study notes:** Validate license/source attribution via upstream resource docs if redistributing.

### FILE: `sources/desktop/gtk/demos/gtk-demo/cogs.glsl`
- **Purpose:** Procedural shader rendering hex-tiled animated cogwheel patterns.
- **Important symbols/config:** Hex tiling (`hextile`), polar repetition (`modPolar`), gear SDF builder (`cogwheel`, `ccell1/2`), distance field dispatch (`df`), post-processing/vignette in `postProcess`.
- **Dependencies/integration:** Uses `iTime`/`iResolution` uniforms and `mainImage` entrypoint.
- **Risks/study notes:** Animation smoothness depends on AA (`aa`) and resolution; many magic constants tune visual balance; good comparative study against `alienplanet.glsl` for reusable utility functions (`rot`, hash, SDF composition).

### FILE: `sources/desktop/gtk/demos/gtk-demo/combobox.c`
- **Purpose:** Demonstrates combo box patterns: icon/text rows, separators, tree models, editable combo with validation, and string IDs.
- **Important symbols/config:** Model builders (`create_icon_store`, `create_capital_store`); row sensitivity callbacks; separator callback; custom `MaskEntry` type with regex validation and attribute coloring.
- **Dependencies/integration:** Uses deprecated combo APIs (`GtkComboBox`, cell renderers) intentionally; standalone demo window.
- **Risks/study notes:** Strongly legacy-style GTK model/view API; Unicode literal `2½` encoded explicitly; `MaskEntry` is useful example of editable-interface override.

### FILE: `sources/desktop/gtk/demos/gtk-demo/completion`
- **Purpose:** Bash completion script for `gtk4-demo`.
- **Important symbols/config:** Completes option flags globally; special handling for `--run` by shelling out to `gtk4-demo --list`.
- **Dependencies/integration:** Registered via `complete -F _gtk4_demo gtk4-demo`; depends on command availability at completion time.
- **Risks/study notes:** Runtime subprocess in completion can be slow/fail silently; no quoting hardening for unusual demo names.

### FILE: `sources/desktop/gtk/demos/gtk-demo/component_filter.c`
- **Purpose:** Custom `GtkWidget` implementing component-transfer filter controls and preview graph for image-filter demo.
- **Important symbols/config:** `FilterKind` enum; read-only `transfer` property (`GSK_TYPE_COMPONENT_TRANSFER`); `update_component_transfer()` switch creates transfer funcs (`identity/levels/linear/gamma/discrete/table`) and syncs `MiniGraph`.
- **Dependencies/integration:** Template-driven (`/image_filter/component_filter.ui`), depends on `MiniGraph` type and GSK component transfer APIs.
- **Risks/study notes:** Returns internal transfer pointer (lifetime changes on every update); discrete/table share same UI page and fixed max size 6; ensure callers treat transfer as borrowed.

### FILE: `sources/desktop/gtk/demos/gtk-demo/component_filter.h`
- **Purpose:** Public API for `ComponentFilter` widget type.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE`; constructor `component_filter_new`; getter `component_filter_get_component_transfer`.
- **Dependencies/integration:** Included by image-filter demo code to instantiate/control filter widget.
- **Risks/study notes:** Getter exposes internal mutable state; ownership semantics should be documented at call sites.

### FILE: `sources/desktop/gtk/demos/gtk-demo/component_filter.ui`
- **Purpose:** GtkBuilder template for `ComponentFilter` control panel + mini graph.
- **Important symbols/config:** Dropdown `kind` with six filter modes; `GtkStack` pages (`identity`, `levels`, `linear`, `gamma`, `discrete`); spin buttons for parameters and discrete table values.
- **Dependencies/integration:** Callback `update_component_transfer` on `notify::selected` and each parameter value; IDs must match bindings in `component_filter.c`.
- **Risks/study notes:** Layout has intentionally hidden spin buttons toggled by C; row numbering in grid is non-contiguous in places but functionally acceptable.

### FILE: `sources/desktop/gtk/demos/gtk-demo/constraints.c`
- **Purpose:** Demonstrates `GtkConstraintLayout` via a custom `SimpleGrid` widget with three buttons and a guide.
- **Important symbols/config:** `SimpleGrid` type; `build_constraints()` sets explicit relations, strengths, and guide min/nat/max sizes; window factory `do_constraints`.
- **Dependencies/integration:** Uses GTK constraint solver and guide objects; self-contained demo without external UI files.
- **Risks/study notes:** Verbose manual constraint construction is error-prone; good reference for mapping layout diagrams to concrete constraint API calls.

