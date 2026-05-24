# Research: sources/multimedia/wireplumber/src/config/wireplumber.conf

Source group: `group-026371-825465006a7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/wireplumber/src/config/meson.build`

- **Purpose**: Installs WirePlumber’s base config and example override snippets; registers the main config for i18n extraction/packaging flow.
- **Important symbols/config**:
  - `install_data('wireplumber.conf', install_dir : wireplumber_data_dir)`: installs canonical runtime config.
  - `install_subdir('wireplumber.conf.d', ...)`: installs active drop-in config directory.
  - `install_subdir('wireplumber.conf.d.examples', ..., strip_directory : true)`: installs examples under docs path without nesting source directory name.
  - `i18n_conf += files('wireplumber.conf')`: includes config in translation-related input set.
- **Dependencies**: Meson install macros, pre-defined dirs (`wireplumber_data_dir`, `wireplumber_doc_dir`), i18n build variable.
- **Integration role**: Packaging/deployment bridge from source config assets into runtime + documentation locations.
- **Risks**:
  - Path variable changes can silently move runtime config/doc locations.
  - `strip_directory : true` changes output layout; downstream docs/scripts may assume different tree.
- **Study notes**: Cross-check install destinations against distro package manifests and default lookup paths used by WirePlumber at runtime.

---

### `sources/multimedia/wireplumber/src/config/wireplumber.conf`

- **Purpose**: Primary WirePlumber policy/config graph defining module loading, feature profiles, component dependency DAG, rule-based ordering, and typed runtime settings schema.

- **Important symbols/config**:
  - `context.spa-libs`: regex-to-library mapping for SPA factory resolution (`alsa`, `bluez5`, `v4l2`, `libcamera`, `audioconvert`, `support`).
  - `context.modules`: minimal early PipeWire modules (`rt`, `protocol-native`, `metadata`) loaded before broker connection.
  - `wireplumber.profiles`: feature sets with inheritance (`main`, `main-systemwide`, `main-embedded`, `video-only`, plus split-instance profiles and mixins).
  - `wireplumber.components`: large component graph using:
    - `provides` feature names,
    - hard deps via `requires`,
    - soft deps via `wants`,
    - ordering via `before`/`after`,
    - `type = virtual` aggregation nodes for policy composition.
  - `wireplumber.components.rules`: global merges for Lua scripts and hook/monitor ordering constraints.
  - `wireplumber.settings.schema`: typed settings contract (`bool/int/float/string`, defaults, min/max) covering Bluetooth, device routes/profiles, linking, monitor, node/stream behavior.

- **Dependencies**:
  - PipeWire modules (`libpipewire-module-*`) and SPA backends.
  - WirePlumber modules (`libwireplumber-module-*`), Lua script runtime, script files under `monitors/`, `client/`, `device/`, `node/`, `linking/`, etc.
  - System services: D-Bus (session/system), logind, portal permission store, ModemManager, MPRIS.
  - Hardware/domain stacks: ALSA, BlueZ(+MIDI), V4L2, libcamera.

- **Integration role**:
  - Acts as the default orchestration layer that turns low-level PipeWire primitives into session policy behavior (access control, profile/route/default-node selection, linking policy, hardware monitors).
  - Profiles gate which feature groups must exist for different deployment modes (desktop, systemwide, embedded, video-only, multi-instance).

- **Risks**:
  - Dependency graph fragility: wrong `requires`/`before`/`after` can block component activation or cause late/early hook execution.
  - Feature gating mistakes in profiles can disable core behavior (e.g., systemwide mixin intentionally disables portal/logind-related features).
  - Runtime variability from optional dependencies (`wants`) can produce environment-specific behavior differences.
  - Settings schema defaults directly impact UX/policy (autoswitch, ducking, stream movement, restore behavior); incorrect defaults can surprise users.
  - Monitor/policy behavior depends on external services availability (DBus/logind/ModemManager); partial environments may degrade silently.

- **Study notes**:
  - Read this as a **feature graph**: start from profile-required features, then map to `provides` and their `requires/wants`.
  - Separate hard policy chain (`policy.standard` requires) from optional enrichments (`wants`).
  - Pay attention to rule-level merges in `wireplumber.components.rules`; they globally alter ordering beyond local component entries.
  - For behavior debugging, correlate active profile + available services + settings overrides in `wireplumber.conf.d`.

