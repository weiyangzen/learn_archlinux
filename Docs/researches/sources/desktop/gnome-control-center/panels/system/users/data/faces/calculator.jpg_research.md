# Research: sources/desktop/gnome-control-center/panels/system/users/data/faces/calculator.jpg

Source group: `group-010132-991fea920503`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gnome-control-center/panels/system/users/data/faces/book.jpg`

- **Purpose**
  - Stock avatar option for GNOME Control Center’s Users panel avatar chooser.

- **Important symbols/configuration**
  - Included explicitly in Meson `image_data` list (`panels/system/users/meson.build:35`).
  - Installed to `join_paths(control_center_datadir, 'pixmaps', 'faces')` (`meson.build:51-56`).
  - Runtime lookup comes from system data dirs + `/pixmaps/faces` (`cc-avatar-chooser.c:248-263`, `:344-346`).
  - Picker renders via `gdk_texture_new_from_filename()` (`cc-avatar-chooser.c:210-217`).

- **File-level technical facts**
  - JPEG, progressive, 512×512, 8-bit, 3 components.
  - JFIF 1.01 + EXIF present.
  - EXIF `Software=GIMP 2.10.8`, `DateTime=2019:02:04 18:42:08`.
  - Size: `107001` bytes.
  - SHA256: `5ab1ad4072e7877eb1546dd32e67cd5f0243152dda8a542cf6284b54f27d0612`.

- **Dependencies**
  - Build: Meson `install_data`.
  - Runtime: GLib/GIO file enumeration, GTK/libadwaita avatar widget, GDK texture loading.
  - Optional override path precedence from `org.gnome.desktop.interface avatar-directories` (`cc-avatar-chooser.c:228-245`).

- **Integration role**
  - One candidate in the face grid; if selected, gets persisted as user icon with source tag `IMAGE_SOURCE_VALUE_FACE` (`cc-avatar-chooser.c:188-191`).

- **Risks**
  - Filename-based a11y label becomes `"book"` (derived from display name), so renames alter spoken label (`cc-avatar-chooser.c:309-316`).
  - If image is missing/corrupt at runtime, chooser falls back to `image-missing` icon for that slot (`cc-avatar-chooser.c:214-216`).
  - Progressive JPEG decode path depends on loader availability; generally safe on GNOME stacks but still an external codec dependency.

- **Study notes**
  - This asset is **filesystem-installed**, not embedded as GResource.
  - Selection order depends on directory enumeration, not fixed manifest order in UI.

---

### FILE: `sources/desktop/gnome-control-center/panels/system/users/data/faces/calculator.jpg`

- **Purpose**
  - Stock avatar option for GNOME Control Center’s Users panel avatar chooser.

- **Important symbols/configuration**
  - Included in Meson `image_data` list (`panels/system/users/meson.build:36`).
  - Installed to `.../pixmaps/faces` with same pipeline as other default faces (`meson.build:51-56`).
  - Discovered by avatar chooser directory scan and loaded as texture (`cc-avatar-chooser.c:266-347`, `:210-217`).

- **File-level technical facts**
  - JPEG, progressive, 512×512, 8-bit, 3 components.
  - JFIF 1.01 + EXIF present.
  - EXIF `Software=GIMP 2.10.8`, `DateTime=2019:02:04 18:37:51`.
  - Size: `71432` bytes.
  - SHA256: `217bb42d2828751ac10bfc0896cc8deae2b608617fcf78b84bc34e0a4527d046`.

- **Dependencies**
  - Same as `book.jpg`: Meson install + GLib/GIO enumeration + GTK/GDK image load + libadwaita avatar rendering.
  - Also subject to GSettings override behavior for avatar directories (`cc-avatar-chooser.c:228-245`).

- **Integration role**
  - Acts as one selectable built-in face; on activation, chooser writes it as current user icon data (`cc-avatar-chooser.c:188-191`).

- **Risks**
  - A11y label derives from basename (`"calculator"`), so localization is not metadata-driven (`cc-avatar-chooser.c:309-316`).
  - Corruption/missing-file produces fallback icon in chooser cell.
  - Different byte size vs other faces may create minor package footprint variation but no functional difference.

- **Study notes**
  - Consistent 512×512 progressive format across defaults appears intentional for uniform avatar crop/display behavior.
  - Runtime picks configured custom avatar directories first; these bundled faces are fallback when none provided.

