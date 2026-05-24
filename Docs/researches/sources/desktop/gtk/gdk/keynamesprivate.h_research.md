# Research: sources/desktop/gtk/gdk/keynamesprivate.h

Source group: `group-010462-8d1fe0249a8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gdk/keynamesprivate.h`

**Purpose**
- Auto-generated keyval/name mapping table for GDK keyboard handling (`gen-keyname-table.pl` from `keynames.txt`, dated 2024-08-30).
- Provides compact data for keyval-to-name and name-to-keyval conversion logic.

**Important symbols/config**
- `static const char keynames[]`: one contiguous NUL-separated string pool of key names.
- `typedef struct { guint keyval; guint offset; } gdk_key;`: mapping entry type.
- `gdk_keys_by_keyval[]`: sorted by numeric keyval; `offset` indexes into `keynames`.
- `gdk_keys_by_name[]`: sorted by key name (via offsets into same pool), enabling reverse lookup.
- Duplicate keyvals exist intentionally (aliases/synonyms, legacy names, script variants).
- `#if 0` `NC_("keyboard label", ...)` block: translator guidance/examples for keyboard label localization; not compiled, but useful for i18n extraction context.

**Dependencies**
- Uses GLib integer type (`guint`) and GDK key symbol conventions.
- Data-generation dependency on `gen-keyname-table.pl` + `keynames.txt` (outside this file).

**Integration role**
- Core lookup data for GDK key naming APIs and keyboard label display paths.
- Bridges legacy/XKB/X11-style key symbol names with GDK’s public key APIs.

**Risks**
- Manual edits will be overwritten (explicitly “Do not edit”).
- Any mismatch between `offset` values and `keynames` content would corrupt lookups.
- Alias-heavy entries can create ambiguity if callers assume one-to-one keyval/name mapping.
- Large static tables increase binary/data size; lookup correctness depends on sort invariants.

**Study notes**
- Treat this as generated artifact; inspect generator + source list for real semantic changes.
- When debugging lookup issues, check whether failure is in data generation, sort order, or lookup algorithm in consumer code (likely `gdkkeys.c`).


## `sources/desktop/gtk/gdk/meson.build`

**Purpose**
- Main GDK build orchestration file for GTK4: source/header sets, code generation, backend selection, dependencies, and static library assembly.

**Important symbols/config**
- Source/header manifests: `gdk_public_sources`, `gdk_public_headers`, `gdk_private_h_sources`.
- Generated artifacts:
  - `gdk.gresource.xml` via `gen-gdk-gresources-xml.py`.
  - `gdkresources` via `gnome.compile_resources(...)`.
  - enum types via `gnome.mkenums_simple('gdkenumtypes', ...)`.
  - marshalers via `gnome.genmarshal('gdkmarshalers', ...)`.
  - `gdkconfig.h` from `gdkconfig.h.meson` and feature flags.
- Feature defines in `gdkconfig_cdata`:
  - Windowing: `GDK_WINDOWING_X11/ANDROID/WAYLAND/WIN32/BROADWAY/MACOS`
  - Rendering: `GDK_RENDERING_CAIRO`, `GDK_RENDERING_GL`, `GDK_RENDERING_VULKAN`
- Backend loop over `['android','broadway','wayland','win32','x11','macos']` dynamically pulls per-backend deps/libs and enforces at least one backend (`error('No backends enabled')`).
- Final build target:
  - `libgdk = static_library('gdk', ...)`
  - `link_whole: gdk_backends` to include backend static libs.
  - `libgdk_dep = declare_dependency(...)` for internal/public dependency export.

**Dependencies**
- Core deps include: `glib`, `gobject`, `cairo`, `pango`, `graphene`, `epoxy`, `fontconfig`, `vulkan`, `libdrm`, image loaders (`png/tiff/jpeg`), plus platform GIO and optional sysprof capture.
- Conditional shm lib probing (`shm_open`, possibly `-lrt`) for wayland/broadway paths.

**Integration role**
- Central “wiring layer” between GDK core code, generated code/resources, and platform backend implementations.
- Produces compile-time feature contract (`gdkconfig.h`) consumed across GDK/GTK code.

**Risks**
- Backend misconfiguration can silently alter feature surface or hard-fail with “No backends enabled”.
- Generated header/resource drift can break builds if scripts/tooling versions diverge.
- Dependency sprawl increases portability/CI matrix complexity.
- `get_variable()` backend plumbing is fragile (noted Meson workaround for wayland headers).

**Study notes**
- For platform issues, start at backend enable flags and `gdkconfig.h` output.
- For symbol/type generation issues, inspect `gnome.mkenums_simple` and `gnome.genmarshal` outputs.
- For runtime resource/key failures, confirm `gdkresources` generation and inclusion in `gdk_sources`.

