# Research: sources/desktop/mutter/mdk/data/org.gnome.mutter.devkit.gschema.xml.in

Source group: `group-011575-6a24f5f88787`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/mdk/data/meson.build`

### Purpose
Build-time generation and installation of a GSettings schema XML for Mutter devkit data.

### Important symbols/configuration
- `gschema_config = configuration_data()`: creates a Meson key/value map for template substitution.
- `gschema_config.set('GETTEXT_DOMAIN', meson.project_name())`: injects project name into schema template as gettext domain.
- `configure_file(...)`:
  - `input`: `org.gnome.mutter.devkit.gschema.xml.in`
  - `output`: `org.gnome.mutter.devkit.gschema.xml`
  - `configuration`: applies `@GETTEXT_DOMAIN@` replacement
  - `install_dir: schemadir`, `install: true`: installs generated schema into schema directory.
- `message('gschema')`: build log marker only.

### Dependencies
- Meson build system primitives (`configuration_data`, `configure_file`, `meson.project_name()`).
- External variable `schemadir` must be defined in parent build context.
- Consumes template file in same directory.

### Integration role
This file links source template metadata to runtime GSettings deployment by generating the final schema file and ensuring it is installed.

### Risks
- If `schemadir` is unset/misconfigured, schema installation can fail or go to wrong location.
- Using `meson.project_name()` for gettext domain assumes translation domain matches project name.
- Build succeeds even if schema semantic correctness is wrong; validation likely occurs elsewhere.

### Study notes
- Track where `schemadir` is defined and whether schema compilation (`glib-compile-schemas`) is handled in parent build.
- Confirm project gettext domain conventions across the repo.

---

## FILE: `sources/desktop/mutter/mdk/data/org.gnome.mutter.devkit.gschema.xml.in`

### Purpose
Template for the `org.gnome.mutter.devkit` GSettings schema defining devkit launcher configuration.

### Important symbols/configuration
- `<schema id="org.gnome.mutter.devkit" path="/org/gnome/mutter/" gettext-domain="@GETTEXT_DOMAIN@">`
  - Schema ID: `org.gnome.mutter.devkit`
  - Settings path: `/org/gnome/mutter/`
  - `gettext-domain` filled at build time.
- Key:
  - `name="launchers"`
  - `type="a(sss)"` (array of 3-string tuples)
  - Default: `[('desktop', 'org.gnome.Ptyxis', 'new-window')]`
  - Summary/description indicate these entries drive devkit launcher UI.

### Dependencies
- Build-time substitution of `@GETTEXT_DOMAIN@` from Meson config.
- Runtime GLib/GSettings schema loader.
- Implicit dependency on launcher target/app/action strings being valid in consuming code.

### Integration role
Provides configurable launcher definitions likely consumed by the devkit application to populate launch actions.

### Risks
- Tuple schema (`a(sss)`) is strict; malformed values from users/tools can cause parsing/usage issues.
- Default references `org.gnome.Ptyxis` and `new-window`; behavior depends on that app/action existing.
- Schema path is broad (`/org/gnome/mutter/`); key namespace discipline matters to avoid collisions/confusion.

### Study notes
- Find consumer code reading `org.gnome.mutter.devkit::launchers` to confirm expected tuple semantics (`label/app-id/action` or similar).
- Verify whether migration/compat handling exists if launcher tuple structure changes.

