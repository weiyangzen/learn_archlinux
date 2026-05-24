# Research: sources/desktop/glib/gio/tests/gdbus-object-manager-example/gdbus-example-objectmanager.xml

Source group: `group-009807-6c26ce8276d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/gio/tests/gdbus-object-manager-example/gdbus-example-objectmanager.xml`

**Purpose**
- Defines D-Bus introspection data for the object-manager example used by `gdbus-codegen`.
- Demonstrates interface docs/annotations (`@since`, `@short_description`) and multi-interface object modeling.

**Important symbols / configuration**
- Interface `org.gtk.GDBus.Example.ObjectManager.Animal`.
- Properties: `Mood` (`s`, read), `Foo` (`s`, read), `Bar` (`s`, read, `@since 2.36`).
- Method: `Poke(make_sad: b, make_happy: b)` to influence mood.
- Signal: `Jumped(height: d)`.
- Interface `org.gtk.GDBus.Example.ObjectManager.Cat` as marker-like (empty), documented as co-implemented with `Animal`.
- Annotation behavior is explicitly exercised:
  - Interface-level `@since: 2.30`.
  - Member-level override (`Bar` at 2.36).
  - Member without `@since` (`Foo`) intended to inherit interface version.

**Dependencies**
- Consumed by `gdbus-codegen` during Meson build to generate C bindings/stubs and docs (DocBook/RST/XML outputs).
- Semantics align with GLib/GIO D-Bus object manager test codegen expectations.

**Integration role**
- Source-of-truth schema for generated artifacts in this test module.
- Used to validate both API surface generation and documentation/version annotation propagation.

**Risks**
- Interface/name changes break generated filenames and downstream build references.
- Annotation inconsistencies can cause doc/version macro mismatches.
- Empty `Cat` interface is intentional; accidental additions may change marker-interface test intent.

**Study notes**
- Good minimal example of combining behaviorful and marker interfaces on one object path.
- Useful for understanding how `gdbus-codegen` maps D-Bus signatures (`s`, `b`, `d`) into generated C APIs.


### `sources/desktop/glib/gio/tests/gdbus-object-manager-example/meson.build`

**Purpose**
- Build recipe for generating and compiling the object-manager example library plus generated docs/artifacts for tests.

**Important symbols / configuration**
- `custom_target('gdbus-example-objectmanager-visibility')` generates visibility macro header.
- `custom_target('objectmanager-gen')` runs `gdbus_codegen` with:
  - `--interface-prefix org.gtk.GDBus.Example.ObjectManager.`
  - `--c-namespace Example`
  - `--c-generate-object-manager`
  - `--generate-c-code objectmanager-gen`
  - `--generate-docbook objectmanager-gen`
  - symbol decorator/header options for exported API annotations.
- `custom_target('objectmanager-rst-gen')` separately generates RST docs.
- `extra_c_args` toggles `-DGDBUS_OBJECT_MANAGER_EXAMPLE_STATIC_COMPILATION` when `glib_build_static_only`.
- Library `libgdbus_example_objectmanager` built from generated C + visibility header with compile define `GDBUS_OBJECT_MANAGER_EXAMPLE_COMPILATION`.
- `declare_dependency` exposes generated header/doc source, link target, `libgio_dep`, and compile args.

**Dependencies**
- Build tools/vars: `python`, `gdbus_codegen`, `gen_visibility_macros`, `gdbus_codegen_built_files`, `gdbus_codegen_built_targets`.
- Link deps: `libglib_dep`, `libgmodule_dep`, `libgobject_dep`, `libgio_dep`.
- Install behavior gated by `installed_tests_enabled`.

**Integration role**
- Bridges XML introspection input to consumable generated C API and test-installable shared library.
- Ensures generated docs (DocBook + RST) are part of build outputs, supporting documentation pipeline checks.

**Risks**
- Tight coupling to generated output names/indexes (`generated[0]`, `rst_gen[0]`) can be brittle if codegen output ordering changes.
- Incorrect interface prefix/namespace options can silently generate mismatched symbols/files.
- Static-only compile flag must stay aligned with visibility/export macros to avoid linkage/export issues.

**Study notes**
- This file is a compact example of Meson-driven codegen + library assembly workflow in GLib tests.
- Shows a common GLib pattern: generated API + symbol decorator header + `declare_dependency` for downstream test targets.

