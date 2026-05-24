# Research: sources/desktop/gnome-control-center/panels/system/users/data/faces/tomatoes.jpg

Source group: `group-010135-e46439304f4c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-control-center/panels/system/users/data/faces/surfer.jpg`

**Purpose**
- Stock avatar candidate image for GNOME Control Center’s Users panel avatar chooser.

**Important symbols/configuration**
- Included in panel asset install list: `meson.build` `image_data` entry (`surfer.jpg`) and installed under `.../pixmaps/faces` ([meson.build:33-56](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/system/users/meson.build:33)).
- Runtime discovery path includes `g_get_system_data_dirs()/pixmaps/faces` fallback ([cc-avatar-chooser.c:248-263](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/system/users/cc-avatar-chooser.c:248)).
- Selecting this image sets user icon with source tag `IMAGE_SOURCE_VALUE_FACE` (`"gnome-face"`) ([cc-avatar-chooser.c:173-191](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/system/users/cc-avatar-chooser.c:173), [user-utils.h:35-38](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/system/users/user-utils.h:35)).

**Binary/format notes**
- JPEG (JFIF 1.01), progressive, 8-bit, 3-channel, `512x512`, density `72x72`.
- EXIF shows `Software=GIMP 2.10.8`, `DateTime=2019:02:06 09:55:05`.
- Size/hash: `101022 bytes`, `md5 f7c19659ff2e35f4f0fdf0460927fd31`.

**Dependencies**
- Build: Meson `install_data`.
- Runtime: GLib/GIO file enumeration + GDK texture load (`gdk_texture_new_from_filename`).

**Integration role**
- Appears as one tile in stock avatar flowbox; accessibility label is derived from filename stem (“surfer”) when enumerated.

**Risks**
- If omitted from install list, it silently disappears from chooser.
- Non-square/re-encoded replacements may degrade visual consistency (UI assumes 512 avatar pipeline).

**Study notes**
- For this class of assets, verify both Meson inclusion and runtime `pixmaps/faces` enumeration behavior before concluding “unused”.


## FILE: `sources/desktop/gnome-control-center/panels/system/users/data/faces/tomatoes.jpg`

**Purpose**
- Stock avatar candidate image for GNOME Control Center Users panel.

**Important symbols/configuration**
- Explicitly listed in `image_data` and installed to `.../pixmaps/faces` ([meson.build:33-56](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/system/users/meson.build:33)).
- Loaded through the same avatar chooser pipeline and applied via `set_user_icon_data(..., "gnome-face")` ([cc-avatar-chooser.c:173-191](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/system/users/cc-avatar-chooser.c:173)).

**Binary/format notes**
- JPEG (JFIF 1.01), progressive, 8-bit, 3-channel, `512x512`, density `72x72`.
- EXIF shows `Software=GIMP 2.10.8`, `DateTime=2019:02:04 18:42:42`.
- Size/hash: `103768 bytes`, `md5 8e34d269ca526cf66d3c3a7d20088016`.

**Dependencies**
- Same as other stock face images: Meson install + runtime directory enumeration + GDK texture decoding.

**Integration role**
- Stock avatar option; filename stem contributes accessible label (“tomatoes”) for chooser entries.

**Risks**
- Replacing with unsupported/corrupt image causes tile fallback (`image-missing`) and activation warning path.
- Large size increases panel data footprint cumulatively across face set.

**Study notes**
- These face images are data assets, not gresource-embedded; deployment correctness depends on filesystem install layout, not compiled UI resources.

