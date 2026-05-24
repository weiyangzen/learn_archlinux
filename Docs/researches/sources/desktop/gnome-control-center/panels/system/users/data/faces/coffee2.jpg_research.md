# Research: sources/desktop/gnome-control-center/panels/system/users/data/faces/coffee2.jpg

Source group: `group-010133-513f95a11951`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `cat.jpg` — [`sources/desktop/gnome-control-center/panels/system/users/data/faces/cat.jpg`](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/system/users/data/faces/cat.jpg)

- **Purpose**: Stock avatar image asset for GNOME Control Center’s Users panel avatar picker.
- **Important symbols/config**:
  - Included in `image_data` list in [`meson.build`](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/system/users/meson.build:33).
  - Installed to `join_paths(control_center_datadir, 'pixmaps', 'faces')` in [`meson.build`](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/system/users/meson.build:51).
  - Runtime lookup fallback path built from `g_get_system_data_dirs()/pixmaps/faces` in [`cc-avatar-chooser.c`](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/system/users/cc-avatar-chooser.c:248).
- **Dependencies**: Meson install step, GLib filesystem enumeration, GTK/Adwaita avatar chooser flow (`GListStore`, `GtkFlowBox`, `AdwAvatar`).
- **Integration role**: Enumerated from faces dir, shown as a selectable avatar tile; on activation, loaded as texture and persisted via `set_user_icon_data(..., IMAGE_SOURCE_VALUE_FACE)` in [`cc-avatar-chooser.c`](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/system/users/cc-avatar-chooser.c:190).
- **Risks**:
  - Asset-path coupling: if not installed under `pixmaps/faces`, it disappears from picker.
  - Corrupt/unreadable file degrades to `"image-missing"` icon (not crash path) in [`cc-avatar-chooser.c`](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/system/users/cc-avatar-chooser.c:214).
  - EXIF metadata is embedded (minor privacy/reproducibility consideration for shipped assets).
- **Study notes**:
  - Binary: JPEG, progressive, 512x512, JFIF 1.01, EXIF software `GIMP 2.10.8`, datetime `2019:02:06 09:53:11`.
  - Size: `84,614` bytes.

---

### `coffee2.jpg` — [`sources/desktop/gnome-control-center/panels/system/users/data/faces/coffee2.jpg`](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/system/users/data/faces/coffee2.jpg)

- **Purpose**: Stock avatar candidate in Users panel.
- **Important symbols/config**:
  - Declared in [`meson.build`](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/system/users/meson.build:38).
  - Installed into panel data `pixmaps/faces` directory via [`meson.build`](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/system/users/meson.build:53).
- **Dependencies**: Same avatar chooser pipeline (`add_faces_from_dirs` enumeration, `create_face_widget` texture load).
- **Integration role**: Becomes one `GFile` entry in `self->faces`; displayed and selectable in stock avatar grid.
- **Risks**:
  - Same install/runtime path dependency.
  - Any decode failure yields fallback icon instead of selectable image.
- **Study notes**:
  - Binary: JPEG, progressive, 512x512, EXIF software `GIMP 2.10.8`, datetime `2019:02:04 18:45:05`.
  - Size: `59,609` bytes.

---

### `flower2.jpg` — [`sources/desktop/gnome-control-center/panels/system/users/data/faces/flower2.jpg`](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/system/users/data/faces/flower2.jpg)

- **Purpose**: Stock avatar asset used by avatar chooser.
- **Important symbols/config**:
  - Declared in [`meson.build`](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/system/users/meson.build:39).
  - Loaded at runtime from enumerated faces dirs (`org.gnome.desktop.interface` `avatar-directories`, else system dirs) in [`cc-avatar-chooser.c`](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/system/users/cc-avatar-chooser.c:228) and [`cc-avatar-chooser.c`](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/system/users/cc-avatar-chooser.c:342).
- **Dependencies**: GSettings for optional custom dirs; GLib file APIs; GTK flowbox model binding.
- **Integration role**: Participates in stock avatar list; accessible label derived from file display name stem in [`cc-avatar-chooser.c`](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/system/users/cc-avatar-chooser.c:309).
- **Risks**:
  - Filename influences a11y label text shown to assistive tech.
  - Visual consistency/perf depends on all assets sharing sane dimensions/encoding.
- **Study notes**:
  - Binary: JPEG, progressive, 512x512, EXIF software `GIMP 2.10.8`, datetime `2019:02:04 18:44:28`.
  - Size: `37,545` bytes.

---

### `gamepad.jpg` — [`sources/desktop/gnome-control-center/panels/system/users/data/faces/gamepad.jpg`](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/system/users/data/faces/gamepad.jpg)

- **Purpose**: Stock avatar image for user icon selection.
- **Important symbols/config**:
  - Declared in [`meson.build`](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/system/users/meson.build:40).
  - Selected avatar path is converted to `GdkTexture` and stored as user icon source `IMAGE_SOURCE_VALUE_FACE` in [`cc-avatar-chooser.c`](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/system/users/cc-avatar-chooser.c:183).
- **Dependencies**: `gdk_texture_new_from_filename`, AccountsService user update helpers (`set_user_icon_data`).
- **Integration role**: One of shipped defaults that avoids requiring users to import/crop custom photos.
- **Risks**:
  - If image is missing at install/runtime, chooser quality degrades (fewer defaults).
  - Progressive JPEG decode support is assumed in target stack (normally safe in GNOME runtime).
- **Study notes**:
  - Binary: JPEG, progressive, 512x512, EXIF software `GIMP 2.10.8`, datetime `2019:02:04 18:43:57`.
  - Size: `48,885` bytes.

