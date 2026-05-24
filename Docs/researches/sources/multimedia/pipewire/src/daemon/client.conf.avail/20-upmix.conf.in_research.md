# Research: sources/multimedia/pipewire/src/daemon/client.conf.avail/20-upmix.conf.in

Source group: `group-025610-7a8d96ea76f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/pipewire/src/daemon/client.conf.avail/20-upmix.conf.in`

**Purpose**
- Defines an optional client-side PipeWire config snippet enabling channel upmix behavior for streams.

**Important symbols / configuration**
- `stream.properties = { ... }`: property block applied to stream behavior.
- `channelmix.upmix = true`: turns upmixing on.
- `channelmix.upmix-method = psd`: selects upmix algorithm (`psd`; comment notes alternatives `none`, `simple`).
- `channelmix.lfe-cutoff = 150`: low-frequency cutoff for LFE handling.
- `channelmix.fc-cutoff = 12000`: front/center cutoff value.
- `channelmix.rear-delay = 12.0`: delay applied to rear channels.

**Dependencies**
- Consumed by PipeWire client config parser/property system (`channelmix.*` keys must be recognized by runtime).
- Installed/generated through Meson flow in sibling `meson.build`.

**Integration role**
- Lives under `client.conf.avail`, so it is an available preset/snippet rather than core mandatory config (inferred from directory naming).
- Intended to tune spatial rendering/upmix defaults for clients that include/enable this file.

**Risks / gotchas**
- Aggressive defaults can color audio output (e.g., artificial surround or tonal shifts).
- Cutoff/delay values are hardware/content dependent; may degrade results for some speaker layouts.
- Mis-typed keys would silently fail or be ignored depending on parser/runtime behavior.

**Study notes**
- Compare with PipeWire docs/source for exact semantics of `psd`, LFE/FC cutoff units, and `rear-delay` units.
- Verify effective behavior with stereo-to-surround playback tests and per-device profiles.

---

### FILE: `sources/multimedia/pipewire/src/daemon/client.conf.avail/meson.build`

**Purpose**
- Build/install script for optional client config snippets in `client.conf.avail`, currently including `20-upmix.conf`.

**Important symbols / configuration**
- `conf_files = [ '20-upmix.conf' ]`: manifest of generated config outputs.
- `configure_file(input: '@0@.in'.format(c), output: c, configuration: conf_config, install_dir: pipewire_confdatadir / 'client.conf.avail')`:
  - Generates final config from `.in` template.
  - Installs into PipeWire config data dir under `client.conf.avail`.
- `test('validate-json-client-@c@', spa_json_dump_exe, args: res)`:
  - Adds validation test for each generated file using `spa_json_dump_exe`.

**Dependencies**
- Meson build system primitives (`foreach`, `configure_file`, `test`).
- `conf_config` substitution context defined elsewhere.
- `pipewire_confdatadir` path variable defined elsewhere.
- `spa_json_dump_exe` test utility target/executable defined elsewhere.

**Integration role**
- Keeps optional client config snippets declarative and scalable: add filename once to `conf_files`, get generation + install + validation automatically.
- Acts as the packaging boundary for user-facing available presets.

**Risks / gotchas**
- New config snippets must be listed in `conf_files` or they won’t ship.
- Validation depends on `spa_json_dump_exe`; missing/broken tool can fail CI/build tests.
- Template substitutions from `conf_config` can alter output unexpectedly if shared variables change.

**Study notes**
- Trace definitions of `conf_config`, `pipewire_confdatadir`, and `spa_json_dump_exe` in parent `meson.build` files.
- Check whether validation enforces strict syntax only or also semantic key checks.

