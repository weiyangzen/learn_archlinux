# Research: sources/desktop/gtk/gtk/gtkpasswordentryprivate.h

Source group: `group-010544-13b43ab169bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/gtk/gtkpasswordentry.c`
- **Purpose:** Implements `GtkPasswordEntry` as a composite `GtkWidget` wrapping an internal `GtkText` delegate configured for secret input (`visibility=FALSE`, password input purpose, secure buffer).
- **Important symbols/config:** `GtkPasswordEntry` fields (`entry`, caps-lock `icon`, optional `peek_icon`, `keyboard`, `extra_menu`); properties `placeholder-text`, `activates-default`, `show-peek-icon`, `extra-menu`; signal `activate`.
- **Dependencies:** GTK internals (`GtkEditable` delegation, `GtkText`, CSS node/style APIs, accessibility APIs), GDK keyboard caps-lock state, `GtkJoinedMenu`, `GtkPasswordEntryBuffer`.
- **Integration role:** Bridges public password-entry API to editable/text behavior, exposes accessibility updates (placeholder/read-only), builds context menu with built-in “Show Text” action (`misc.toggle-visibility`), and handles icon-based reveal/hide UX.
- **Risks/edge cases:** `measure()` queries icon sizes but does not add them to reported min/natural size, while `size_allocate()` subtracts icon widths; can cause tight allocations/clipping in constrained layouts. `gtk_password_entry_set_extra_menu()` only stores `entry->extra_menu` after it was already non-`NULL`, so first non-`NULL` assignment may not be retained in object state/property as expected.
- **Study notes:** Focus on editable delegation pattern (`gtk_editable_init_delegate`, delegate property passthrough), lifecycle (`realize` caps-lock signal hookup, `dispose` delegate teardown), and synchronization between visibility state, peek icon asset/tooltip, and caps-lock indicator visibility.

### FILE: `sources/desktop/gtk/gtk/gtkpasswordentry.h`
- **Purpose:** Public API surface for `GtkPasswordEntry`.
- **Important symbols/config:** Type macros, forward declarations, constructor, `show-peek-icon` getter/setter, `extra-menu` getter/setter, autoptr cleanup macro.
- **Dependencies:** Includes `<gtk/gtkentry.h>` and relies on GTK/GDK availability annotations.
- **Integration role:** Declares stable API consumed by apps and bindings; implementation details remain private in `.c`/private header.
- **Risks/edge cases:** Header comment has a minor author-name typo; functionally harmless.
- **Study notes:** Compare with `.c` to verify property/method behavioral consistency and ABI annotations (`GDK_AVAILABLE_IN_ALL`).

### FILE: `sources/desktop/gtk/gtk/gtkpasswordentrybuffer.c`
- **Purpose:** Implements `GtkPasswordEntryBuffer`, a `GtkEntryBuffer` subclass using secure memory allocation for secret text.
- **Important symbols/config:** Internal fields (`text`, `text_size`, `text_bytes`, `text_chars`); `MIN_SIZE=16`; overrides `get_text`, `get_length`, `insert_text`, `delete_text`, `deleted_text`; constructor `gtk_password_entry_buffer_new()`.
- **Dependencies:** `gtksecurememoryprivate.h` (`gtk_secure_realloc`, `gtk_secure_free`), UTF-8 helpers, `GtkEntryBuffer` virtual methods/signals.
- **Integration role:** Used by `GtkPasswordEntry` to reduce secret leakage risk (locking/secure allocation + wiping on free path).
- **Risks/edge cases:** Correctness depends on UTF-8 boundary handling in truncation path near `GTK_ENTRY_BUFFER_MAX_SIZE`; async/thread safety is not present (expected for GTK main-thread use). Security depends on guarantees of secure-memory backend and platform support.
- **Study notes:** Review insert/delete flow carefully: emits inserted/deleted signals via base APIs, and `deleted_text` does actual byte compaction + property notifications.

### FILE: `sources/desktop/gtk/gtk/gtkpasswordentrybuffer.h`
- **Purpose:** Public declaration for secure password buffer type.
- **Important symbols/config:** `GTK_TYPE_PASSWORD_ENTRY_BUFFER`, `G_DECLARE_FINAL_TYPE`, `gtk_password_entry_buffer_new()`, availability since 4.4.
- **Dependencies:** `<gtk/gtkentrybuffer.h>`.
- **Integration role:** Lets other GTK internals/apps explicitly instantiate secure entry buffers.
- **Risks/edge cases:** None evident in header; behavior risk is in backend secure-memory implementation.
- **Study notes:** Pairs directly with `.c`; no extra API beyond construction.

### FILE: `sources/desktop/gtk/gtk/gtkpasswordentryprivate.h`
- **Purpose:** Private/internal helpers for password entry implementation.
- **Important symbols/config:** `gtk_password_entry_get_text_widget()` and `gtk_password_entry_toggle_peek()`.
- **Dependencies:** Internal `gtktextprivate.h` and public password-entry header.
- **Integration role:** Enables other GTK internal modules to access delegate `GtkText` and trigger visibility toggle without exposing internals publicly.
- **Risks/edge cases:** Private API stability is not guaranteed; callers must stay in-tree.
- **Study notes:** Use this when tracing cross-file calls to text widget internals and action handlers.

### FILE: `sources/desktop/gtk/gtk/gtkpathbar.c`
- **Purpose:** Implements internal `GtkPathBar` breadcrumb widget for filesystem navigation with clickable directory segments.
- **Important symbols/config:** `GtkPathBar` state (`buttons_box`, `scrolled_window`, root/home/desktop `GFile`, icon caches, `button_list`, `fake_root`, cancellable tracking); `ButtonData`; signal `path-clicked(file, child_file, child_is_hidden)`.
- **Dependencies:** GTK widgets/controllers (`GtkBox`, `GtkScrolledWindow`, `GtkToggleButton`, drag source), Gio async file/mount APIs (`GFile`, `GMount`, `GCancellable`), accessibility updates.
- **Integration role:** Builds/updates breadcrumb buttons from a `GFile` path asynchronously, emits navigation signal on click, supports up/down traversal helpers, and drag-export of selected file.
- **Risks/edge cases:** Heavy async/cancellable bookkeeping; any missing `drop_node_for_cancellable`/unref path can leak or assert. Hidden/fake-root visibility logic is subtle and can regress breadcrumb display if list ordering assumptions change. This excerpt appears partial, so full lifecycle and error-path coverage may involve code outside the provided chunk.
- **Study notes:** Key flow is `_gtk_path_bar_set_file()` -> async mount/info callbacks -> `make_directory_button()` -> `gtk_path_bar_set_file_finish()`. Cancellable list management pattern is central to robustness.

### FILE: `sources/desktop/gtk/gtk/gtkpathbarprivate.h`
- **Purpose:** Private header exposing internal pathbar type and control functions.
- **Important symbols/config:** Type macros, `_gtk_path_bar_set_file()`, `_gtk_path_bar_up()`, `_gtk_path_bar_down()`.
- **Dependencies:** `gtkwidget.h`, `GFile` usage through function signatures.
- **Integration role:** Used by other GTK internals (e.g., file chooser components) to drive breadcrumb state/navigation.
- **Risks/edge cases:** Private API only; no compatibility guarantees outside GTK internals.
- **Study notes:** Function set reflects navigation-centric contract rather than generic container operations.

### FILE: `sources/desktop/gtk/gtk/gtkpicture.c`
- **Purpose:** Implements `GtkPicture`, a `GtkWidget` that displays a `GdkPaintable`/file resource with configurable fit, sizing, and accessibility text.
- **Important symbols/config:** Properties `paintable`, `file`, `alternative-text`, deprecated `keep-aspect-ratio`, `can-shrink`, `content-fit`, `isolate-contents`; snapshot and measure logic; paintable invalidation handlers.
- **Dependencies:** GDK paintable/texture APIs, GTK snapshot/CSS/style internals, symbolic paintable rendering path, accessibility property updates.
- **Integration role:** High-level image display widget used by apps; supports constructors for paintable/file/filename/resource/pixbuf and tracks dynamic paintable updates.
- **Risks/edge cases:** `gtk_picture_set_file()` warns about untrusted data (image parsing attack surface) and recommends external loaders like libglycin. Layout correctness depends on intrinsic size/aspect ratio of paintables; unusual paintables with zero/invalid intrinsic data rely on fallback paths.
- **Study notes:** Distinguish redraw vs resize triggers (`invalidate-contents` vs `invalidate-size`, and content-fit transitions). `isolate-contents` affects compositing behavior and should be considered in rendering/debugging.

### FILE: `sources/desktop/gtk/gtk/gtkpicture.h`
- **Purpose:** Public API for `GtkPicture`.
- **Important symbols/config:** Type declaration plus constructors/setters/getters for paintable/file/resource/pixbuf, sizing/fit controls, `isolate-contents` (since 4.22), and alt text.
- **Dependencies:** `gio/gio.h`, `gtkwidget.h`, GTK/GDK version/deprecation annotations.
- **Integration role:** Stable interface for apps and bindings to display images with modern fit semantics (`GtkContentFit`).
- **Risks/edge cases:** Deprecated pixbuf and keep-aspect-ratio APIs remain for compatibility; callers should prefer paintable/content-fit paths to avoid future churn.
- **Study notes:** Header clearly encodes migration direction: pixbuf -> paintable, keep-aspect-ratio -> content-fit.

