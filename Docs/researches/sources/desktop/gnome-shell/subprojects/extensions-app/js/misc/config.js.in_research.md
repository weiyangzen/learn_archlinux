# Research: sources/desktop/gnome-shell/subprojects/extensions-app/js/misc/config.js.in

Source group: `group-010331-76b9980f5969`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-shell/subprojects/extensions-app/js/misc/config.js.in`

**Purpose**
- Template source for a generated JS config module used by the extensions app runtime.
- Defines a single exported constant whose value is injected at build time.

**Important symbols / configuration**
- `PROFILE`: exported constant placeholder set to `@PROFILE@` in template form.
- `@PROFILE@` is a Meson substitution token, not valid final runtime data until generated.

**Dependencies**
- Build-time dependency on Meson `configure_file` substitution.
- Runtime consumers depend on the generated `config.js` module exporting `PROFILE`.

**Integration role**
- Acts as the canonical source of build-profile metadata inside JS code.
- Bridges Meson option space (`profile`) into application JS module space.

**Risks**
- If generation step is skipped/misconfigured, placeholder could leak into shipped JS.
- Any consumer assuming specific profile values may break if build option values change.

**Study notes**
- Locate imports of this generated module to map behavior gated by `PROFILE`.
- Verify expected `profile` values from top-level Meson options for this project.

---

### `sources/desktop/gnome-shell/subprojects/extensions-app/js/misc/meson.build`

**Purpose**
- Generates `config.js` from `config.js.in` during build configuration.

**Important symbols / configuration**
- `configure_file(...)`: Meson primitive for template substitution.
- `input: 'config.js.in'`: template source.
- `output: '@BASENAME@'`: keeps output filename as template basename (`config.js`).
- `configuration: { 'PROFILE': get_option('profile') }`: injects build option into template token.

**Dependencies**
- Depends on Meson option `profile` being defined upstream.
- Depends on `config.js.in` placeholder naming matching key `'PROFILE'`.

**Integration role**
- Build-system handoff point that materializes runtime config module for JS code.
- Ensures profile selection is centralized in build options rather than hardcoded JS.

**Risks**
- Missing/renamed Meson option `profile` would fail generation or produce wrong output.
- Token/key mismatch (`@PROFILE@` vs `'PROFILE'`) would leave unresolved template markers.
- `@BASENAME@` behavior must remain understood by maintainers; unfamiliarity can cause output-path confusion.

**Study notes**
- Confirm where `get_option('profile')` is declared and allowed values.
- Check install/dist rules to ensure generated `config.js` is packaged with app sources.

