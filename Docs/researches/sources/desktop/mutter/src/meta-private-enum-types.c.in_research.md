# Research: sources/desktop/mutter/src/meta-private-enum-types.c.in

Source group: `group-011620-215a62335d24`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/src/meson.build`

**Purpose**
Defines the core Mutter build graph in Meson: dependency selection, feature gating, source aggregation, code generation (DBus/Wayland/enums), library/executable targets, introspection, pkg-config metadata, and optional subdirs (`frames`, `tests`, plugins).

**Important symbols/configuration**
- Build path vars: `mutter_includesubdir`, `mutter_includedir`, `mutter_includes`.
- Dependency sets:
  - `mutter_pkg_deps` (public pkg-config requires).
  - `mutter_pkg_private_deps` (private/feature dependencies).
  - `mutter_lib_deps` (link-time/system deps, e.g. `dl_dep` for EGLStream case).
  - folded into `mutter_deps`.
- Compile flags: `mutter_c_args` with `COGL_ENABLE_MUTTER_API`, `SN_API_NOT_YET_FROZEN`, `GETTEXT_PACKAGE`, optional `WITH_VERBOSE_MODE`.
- Feature toggles via `have_*` flags: `have_xwayland`, `have_native_backend`, `have_remote_desktop`, `have_egl`, `have_gles2`, `have_wayland_eglstream`, `have_introspection`, `have_tests`, etc.
- Source manifests:
  - Base core/compositor/backends/wayland sources.
  - Conditional source blocks per feature.
- Generated artifacts:
  - `gnome.mkenums` -> `meta-private-enum-types.[ch]`.
  - `gnome.gdbus_codegen` from `dbus_interfaces`.
  - Wayland protocol code via `wl_mod.find_protocol` + `wl_mod.scan_xml`.
  - Native backend mode header via `custom_target('meta-default-modes')`.
- Targets:
  - `libmutter` shared library.
  - `mutter` executable linking `libmutter_dep`.
  - Optional GIR via `gnome.generate_gir`.
  - `pkg.generate` exports `libmutter-<api>` metadata.

**Dependencies**
- Heavy GNOME/GLib stack (`glib`, `gio-unix`, `gsettings-desktop-schemas`, cairo).
- Display/input stack varies by feature: Wayland server/protocols, X11/Xwayland libs, libdrm/gbm/libinput, EGL/GL/GLES.
- Optional subsystems: PipeWire/EIS (remote desktop), gudev/logind, introspection, sysprof, devkit.

**Integration role**
This is the central orchestration layer for `src/`: it determines which platform/runtime capabilities are compiled, generates ABI-facing glue code, and shapes both runtime behavior and exposed developer interfaces (pkg-config + GIR).

**Risks / maintenance notes**
- High combinatorial complexity from many `have_*` branches; easy to introduce untested feature interactions.
- Dependency duplication appears in lists (e.g., `libeis_dep` appears in base private deps and remote desktop block; `xkbcommon_dep` appears in base and native backend block). Usually harmless but can obscure intent.
- Source list hygiene risk in large manifests (possible accidental duplicates like repeated `meta-thread-private.h` entry).
- Wayland protocol version/state pins must track upstream protocol churn; mismatch can break generated interfaces.
- D-Bus XML/interface name or prefix drift can silently alter generated API surface.

**Study notes**
- Trace this file together with top-level Meson options to map each `have_*` gate to concrete config switches.
- For feature work, check all three layers: deps block, sources block, and generated interface/protocol blocks.
- For ABI/API work, focus on `pkg.generate`, GIR generation, and enum/DBus codegen inputs.

---

### `sources/desktop/mutter/src/meta-private-enum-types.c.in`

**Purpose**
Template used by `gnome.mkenums` to generate C implementations of private enum/flags `GType` registration functions.

**Important symbols/configuration**
- Template tokens: `@filename@`, `@enum_name@`, `@Type@`, `@type@`, `@EnumName@`, `@VALUENAME@`, `@valuenick@`.
- Per-enum function pattern:
  - `static size_t g_enum_type_id = 0;`
  - thread-safe one-time init via `g_once_init_enter/leave`.
  - registers values with `g_@type@_register_static(...)`.

**Dependencies**
- `config.h`, generated `meta-private-enum-types.h`.
- GLib/GObject type system (`GType`, `GEnumValue`/`GFlagsValue`, once-init APIs).
- Included enum header (`@filename@`) must provide referenced constants.

**Integration role**
Bridges compile-time enum definitions in private headers to runtime `GType` metadata, enabling introspection/signals/properties and type-safe GLib usage across Mutter internals.

**Risks**
- If enum headers change without regenerating, runtime type metadata can go stale.
- Large private enum exposure may unintentionally widen introspection/internal coupling.
- Uses `size_t` storage for type ID guard; consistent with GLib once-init pattern but worth keeping aligned with upstream conventions.

**Study notes**
- Compare generated output against enum headers listed in `mutter_private_enum_sources` to see exactly which enums become runtime types.
- Good place to verify naming conventions (`META_TYPE_*`) and whether private types leak into public-facing paths.

---

### `sources/desktop/mutter/src/meta-private-enum-types.h.in`

**Purpose**
Header template for generated declarations/macros corresponding to private enum/flags `GType` getters.

**Important symbols/configuration**
- Includes `<glib-object.h>`, wraps declarations in `G_BEGIN_DECLS`/`G_END_DECLS`.
- Per-enum declarations generated from template section:
  - `GType @enum_name@_get_type (void) G_GNUC_CONST;`
  - `#define META_TYPE_@ENUMSHORT@ (@enum_name@_get_type())`
- Comment blocks tag source origin (`@basename@`).

**Dependencies**
- Consumed by code generated from `.c.in` and any internal code needing private enum type macros.
- Produced by Meson `gnome.mkenums` step configured in `meson.build`.

**Integration role**
Provides the compile-time interface for runtime enum type registration generated in the paired `.c` template output.

**Risks**
- Macro namespace (`META_TYPE_*`) collisions or ambiguity if enum short names are not curated.
- Generated header drift if build system changes `mutter_private_enum_sources` but downstream includes assume prior symbols.

**Study notes**
- Keep this file mentally paired with `.c.in`; behavior is driven more by the `mkenums` source list than template logic.
- For debugging missing type macros, inspect `mutter_private_enum_sources` first, then regenerated header content.

