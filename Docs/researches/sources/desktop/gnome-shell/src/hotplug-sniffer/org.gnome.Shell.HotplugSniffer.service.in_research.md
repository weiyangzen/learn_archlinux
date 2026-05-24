# Research: sources/desktop/gnome-shell/src/hotplug-sniffer/org.gnome.Shell.HotplugSniffer.service.in

Source group: `group-010305-0d93cdaf5045`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-shell/src/hotplug-sniffer/hotplug-mimetypes.h`
- **Purpose:** Defines static MIME allowlists for `documents`, `video`, and `audio` classification.
- **Important symbols/config:** `docs_mimetypes[]`, `video_mimetypes[]`, `audio_mimetypes[]`, each `NULL`-terminated; marked `G_GNUC_UNUSED`.
- **Dependencies:** GLib type aliases (`gchar`), consumed by `shell-mime-sniffer.c`.
- **Integration role:** Provides category membership data used to map file content types into `x-content/*` outputs.
- **Risks:** Hardcoded lists can drift from modern MIME ecosystem; classification quality depends on list completeness.
- **Study notes:** Image types are not listed here (they come dynamically from GdkPixbuf formats), unlike audio/video/docs.

### `sources/desktop/gnome-shell/src/hotplug-sniffer/hotplug-sniffer.c`
- **Purpose:** D-Bus service process exposing `SniffURI(uri) -> as content_types` over `org.gnome.Shell.HotplugSniffer`.
- **Important symbols/config:** `BUS_NAME`, `AUTOQUIT_TIMEOUT=5`, inline introspection XML, env toggles `HOTPLUG_SNIFFER_DEBUG` and `HOTPLUG_SNIFFER_PERSIST`.
- **Dependencies:** GLib main loop, GDBus APIs, GIO `GFile`, and `ShellMimeSniffer` async API.
- **Integration role:** Entry daemon started via D-Bus activation; delegates MIME-content inference to `ShellMimeSniffer` and returns D-Bus result.
- **Risks:** Unknown method path is guarded by `g_assert_not_reached()` (debug-style fail behavior); service lifetime depends on timer logic and env overrides.
- **Study notes:** Autoquit is disabled during active sniff and re-enabled on callback, preventing mid-request exit.

### `sources/desktop/gnome-shell/src/hotplug-sniffer/meson.build`
- **Purpose:** Build/install definition for hotplug sniffer binary and D-Bus service file.
- **Important symbols/config:** `hotplug_sources`, executable name `gnome-shell-hotplug-sniffer`, deps `[gio_dep, gdk_pixbuf_dep]`, install to `libexecdir`; `configure_file()` for service template.
- **Dependencies:** Meson project variables `gio_dep`, `gdk_pixbuf_dep`, `service_data`, `servicedir`.
- **Integration role:** Connects source set to produced runtime artifacts (binary + service descriptor).
- **Risks:** Misconfigured `libexecdir/servicedir` would break D-Bus activation despite successful build.
- **Study notes:** Header file is included in sources list (harmless, improves IDE/project visibility).

### `sources/desktop/gnome-shell/src/hotplug-sniffer/org.gnome.Shell.HotplugSniffer.service.in`
- **Purpose:** D-Bus activation descriptor template.
- **Important symbols/config:** `Name=org.gnome.Shell.HotplugSniffer`, `Exec=@libexecdir@/gnome-shell-hotplug-sniffer`.
- **Dependencies:** `@libexecdir@` substitution from Meson `configure_file`.
- **Integration role:** Enables on-demand launch when clients request the bus name.
- **Risks:** Exec path mismatch causes runtime activation failure.
- **Study notes:** Minimal descriptor; no extra activation policy fields present.

### `sources/desktop/gnome-shell/src/hotplug-sniffer/shell-mime-sniffer.c`
- **Purpose:** Async directory crawler/classifier that infers high-level media/document content categories.
- **Important symbols/config:**  
  - Time/scan policy: `WATCHDOG_TIMEOUT=1500ms`, `DIRECTORY_LOAD_ITEMS_PER_CALLBACK=100`, `HIGH_SCORE_RATIO=0.10`.  
  - Core structs: `ShellMimeSniffer`, `DeepCountState`, `SniffedResult`.  
  - Output categories: `x-content/video`, `x-content/audio`, `x-content/pictures`, `x-content/documents`.
- **Dependencies:** GObject/GIO async primitives (`GTask`, `GFileEnumerator`, `GCancellable`), GdkPixbuf MIME format discovery, static MIME tables from `hotplug-mimetypes.h`.
- **Integration role:** Backend engine invoked by D-Bus frontend; returns ranked category list (`char**`) for one directory URI.
- **Risks:**  
  - Watchdog cancellation returns partial classification rather than explicit timeout error.  
  - `g_file_query_info_finish` result (`info`) is not unreffed in shown flow (possible leak).  
  - API seems single-use per instance (`assert` on `watchdog_id==0` and `task==NULL`), relying on object disposal between requests.
- **Study notes:** Traversal is breadth-like via queued subdirs and async batching; only recognized MIME types increment totals, so unknown files are excluded from denominator.

### `sources/desktop/gnome-shell/src/hotplug-sniffer/shell-mime-sniffer.h`
- **Purpose:** Public interface for `ShellMimeSniffer` GObject.
- **Important symbols/config:** `SHELL_TYPE_MIME_SNIFFER`, `G_DECLARE_FINAL_TYPE`, constructor `shell_mime_sniffer_new`, async pair `sniff_async`/`sniff_finish`.
- **Dependencies:** `glib-object.h`, `gio/gio.h`.
- **Integration role:** Contract used by `hotplug-sniffer.c` to run sniff requests asynchronously.
- **Risks:** Header does not document lifecycle/reuse constraints; callers must infer behavior from implementation.
- **Study notes:** Standard GLib async style API; `sniff_finish` returns `gchar**` and propagates `GError`.

