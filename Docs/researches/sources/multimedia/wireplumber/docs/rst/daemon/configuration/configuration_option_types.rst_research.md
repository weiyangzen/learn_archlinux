# Research: sources/multimedia/wireplumber/docs/rst/daemon/configuration/configuration_option_types.rst

Source group: `group-026347-b323e096b4a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/wireplumber/docs/rst/daemon/configuration/access.rst`
- **Purpose:** Defines WirePlumber client access policy model: how PipeWire clients are matched and assigned default/object permissions.
- **Important symbols/config:** `access.rules`, `matches`, `actions.update-props`, `default_permissions`, `permission_manager_name`, `access.permission-managers`, `core_permissions`, `set-permissions`; permission flags `r/w/x/m/l`, plus `all = rwxm`.
- **Dependencies:** Relies on client properties exposed by PipeWire; advanced path uses `WpPermissionManager` and Lua API `client:get_permission_manager()` with `Perm.*` bitmasks.
- **Integration role:** Security boundary in policy flow; gates what clients can enumerate/modify/execute/metadata/link.
- **Risks:** Over-broad defaults (`all`) weaken isolation; misunderstanding precedence (`default_permissions` overrides `permission_manager_name`) can silently bypass manager rules; too-restrictive core permissions can break basic client interaction.
- **Study notes:** Use permission managers for per-object logic, plain `default_permissions` for coarse defaults; script-side introspection supports trust checks before privileged actions.

## `sources/multimedia/wireplumber/docs/rst/daemon/configuration/alsa.rst`
- **Purpose:** Documents ALSA monitor behavior and all static tuning points for ALSA-backed devices/nodes.
- **Important symbols/config:** `monitor.alsa` feature toggle; `monitor.alsa.properties`; `monitor.alsa.rules`; key properties include `api.alsa.use-acp`, `api.alsa.use-ucm`, `device.profile`, `priority.*`, `session.suspend-timeout-seconds`, `audio.*`, buffer controls (`api.alsa.period-size/headroom/period-num/disable-batch`), latency controls (`latency.internal.*`, `ProcessLatency`), passthrough (`iec958.codecs`).
- **Dependencies:** SPA plugin `api.alsa.enum.udev`, UDev discovery, ACP/UCM stacks, PipeWire node/device model, runtime tools like `pw-cli`.
- **Integration role:** Primary hardware ingestion/configuration path for ALSA audio cards and nodes; strongly influences routing defaults, latency, CPU cost, and UX behavior.
- **Risks:** Bad priority tuning can select wrong defaults (notably high sink `priority.session`); disabling suspend can keep devices busy; aggressive buffer/period changes can increase XRUN risk or CPU load; wrong channel maps/formats cause compatibility issues.
- **Study notes:** Separate device vs node rules cleanly; treat batch-device tuning as latency/CPU tradeoff; runtime `ProcessLatency` helps calibration workflows.

## `sources/multimedia/wireplumber/docs/rst/daemon/configuration/bluetooth.rst`
- **Purpose:** Covers Bluetooth audio/MIDI monitor configuration, including logind seat gating and codec/profile behavior.
- **Important symbols/config:** `monitor.bluez`, `monitor.bluez-midi`, `monitor.bluez.seat-monitoring`; `monitor.bluez.properties` (`bluez5.roles`, `bluez5.codecs`, `bluez5.hfphsp-backend`, codec toggles, hw volume, Opus Pro params); rules in `monitor.bluez.rules`; MIDI server/rules via `monitor.bluez-midi.servers` and `monitor.bluez-midi.rules`.
- **Dependencies:** BlueZ D-Bus service, optional logind integration (`support.logind`), optional ModemManager path for native HFP/HSP modem forwarding.
- **Integration role:** Controls Bluetooth endpoint discovery, profile selection, auto-connect policy, and media-node behavior for both audio and BLE MIDI.
- **Risks:** Forcing codecs/features beyond quirk DB may break specific headsets; seat-monitoring disable can cause multi-user contention; enabling conflicting AG roles can fail on some hardware; too many MIDI server instances can confuse clients.
- **Study notes:** Keep defaults unless hardware-specific need is proven; use node rule `bluez5.media-source-role=input` only when phone-as-input behavior is desired.

## `sources/multimedia/wireplumber/docs/rst/daemon/configuration/components_and_profiles.rst`
- **Purpose:** Defines the core component/feature/profile dependency model.
- **Important symbols/config:** `wireplumber.components` entries (`name`, `type`, `arguments`, `provides`, `requires`, `wants`); component types (`script/lua`, `module`, `pw-module`, `virtual`, `built-in`); `wireplumber.profiles` feature states (`required|optional|disabled`); runtime checks `Core.test_feature` / `wp_core_test_feature`.
- **Dependencies:** Feature graph resolution across components; profile selection drives load plan.
- **Integration role:** Architectural backbone for conditional loading and modular policy composition.
- **Risks:** Mislabeling required/optional/disabled can cause startup failures or missing functionality; disabling a required transitive feature breaks profile activation.
- **Study notes:** “Optional by default” is crucial: nothing is pulled in unless required by profile or dependency chain.

## `sources/multimedia/wireplumber/docs/rst/daemon/configuration/conf_file.rst`
- **Purpose:** Specifies configuration entrypoint, SPA-JSON syntax, fragment merge semantics, and recognized top-level sections.
- **Important symbols/config:** default `wireplumber.conf`, CLI `--config-file/-c`; SPA-JSON permissive separators/comments; fragment directory `<config>.d`; merge rules (objects merge recursively, arrays concatenate); sections like `wireplumber.components`, `wireplumber.profiles`, `wireplumber.settings`, and PipeWire-facing `context.*`.
- **Dependencies:** Configuration search locations ordering; libpipewire parsing for `context.*`.
- **Integration role:** Canonical loader contract and parse/merge behavior for all later configuration docs.
- **Risks:** SPA-JSON permissiveness can hide formatting mistakes; array concatenation can unintentionally duplicate modules/rules; wrong placement of protocol modules (`context.modules` vs components) can affect connection startup.
- **Study notes:** WirePlumber 0.5+ no longer supports Lua configuration files; fragments are the intended customization path.

## `sources/multimedia/wireplumber/docs/rst/daemon/configuration/configuration_option_types.rst`
- **Purpose:** Distinguishes runtime-dynamic settings from static config sections and component arguments.
- **Important symbols/config:** `wireplumber.settings`, `wireplumber.settings.schema`; metadata objects `sm-settings`, `schema-sm-settings`, `persistent-sm-settings`; `wpctl settings` with `--save/--reset/--delete`; static monitor sections; component `arguments`.
- **Dependencies:** `metadata.sm-settings` component (`libwireplumber-module-settings`) and settings API consumers.
- **Integration role:** Explains lifecycle/persistence model behind user-facing tuning mechanisms.
- **Risks:** Runtime edits without `--save` are ephemeral; saved persistent values override config-file values; some settings only impact newly created objects.
- **Study notes:** Prefer top-level static sections over component arguments when user override/extensibility is needed.

## `sources/multimedia/wireplumber/docs/rst/daemon/configuration/features.rst`
- **Purpose:** Quick reference of commonly toggled features and their dependency relations.
- **Important symbols/config:** Hardware groups (`hardware.audio`, `hardware.bluetooth`, `hardware.video-capture`), monitors (`monitor.alsa`, `monitor.bluez`, etc.), support features (`support.dbus`, `support.reserve-device`, `support.logind`), policies (`policy.standard`, `policy.role-based`).
- **Dependencies:** Explicit `requires`/`wants` links (e.g., `monitor.bluez.seat-monitoring -> support.logind`, `support.reserve-device -> support.dbus`).
- **Integration role:** Acts as profile authoring map for enabling/disabling major subsystems.
- **Risks:** Disabling foundational support features can silently drop dependent optional functionality; `policy.role-based` without `policy.standard` is invalid.
- **Study notes:** Useful for minimal/headless profiles where disabling DBus-related paths avoids repeated failed attempts.

## `sources/multimedia/wireplumber/docs/rst/daemon/configuration/meson.build`
- **Purpose:** Registers configuration `.rst` docs into Sphinx build inputs.
- **Important symbols/config:** `sphinx_files += files(...)` list; includes all configuration-topic documents in this directory.
- **Dependencies:** Meson doc build pipeline and corresponding TOC inclusion (comment notes both must be updated).
- **Integration role:** Build-time glue ensuring docs are compiled/published.
- **Risks:** New docs not added here (or TOC) become orphaned or absent from built documentation.
- **Study notes:** Treat this file as mandatory touchpoint when adding/removing config docs.

## `sources/multimedia/wireplumber/docs/rst/daemon/configuration/migration.rst`
- **Purpose:** Manual migration guide from WirePlumber 0.4 Lua-config model to 0.5+ SPA-JSON model.
- **Important symbols/config:** Deprecated `config/lua` components (`main.lua`, `policy.lua`, `bluetooth.lua`); new fragment path `~/.config/wireplumber/wireplumber.conf.d/*.conf`; rule/property/feature/settings conversion examples; script loading via new `wireplumber.components` + profile `required`; custom scripts moved under XDG data (`~/.local/share/wireplumber/scripts/`).
- **Dependencies:** References feature/settings/static-rule docs for new equivalents.
- **Integration role:** Upgrade-critical compatibility bridge for existing user/system configs.
- **Risks:** Leaving old config causes startup failure; direct property names from 0.4 may now map to feature toggles/settings with different semantics.
- **Study notes:** Migration pattern is mostly “Lua table mutation -> static section/rule/setting/profile entry”.

## `sources/multimedia/wireplumber/docs/rst/daemon/configuration/modifying_configuration.rst`
- **Purpose:** Practical guide for safe customization via fragments instead of editing shipped defaults.
- **Important symbols/config:** `~/.config/wireplumber/wireplumber.conf.d`, numeric filename ordering; profile feature overrides; settings via file or `wpctl`; static object/array mutation semantics; `override.` prefix for replacing whole arrays/objects; rule syntax with `matches`/`actions`, regex `~`, negation `!`.
- **Dependencies:** Builds directly on fragment merge behavior and feature/settings models.
- **Integration role:** Main operator workflow documentation for incremental local policy changes.
- **Risks:** Default array append semantics can create accidental duplicates/conflicts; removing a single array element is impossible without full override; `--reset` does not remove persisted saved values (`--delete` needed).
- **Study notes:** Prefer minimal, ordered fragments; escalate to `override.` only when full replacement is intentional.

## `sources/multimedia/wireplumber/docs/rst/daemon/configuration/settings.rst`
- **Purpose:** Reference list of well-known dynamic settings controlling restore/routing/linking/node behavior.
- **Important symbols/config:** Device restore settings (`device.restore-profile/routes`, default route volumes), linking (`linking.allow-moving-streams`, `linking.follow-default-target`, `linking.pause-playback`), node features (`node.features.audio.*`), stream persistence/defaults (`node.stream.*`), filter behavior (`node.filter.forward-format`), default target memory (`node.restore-default-targets`).
- **Dependencies:** Runtime metadata mechanisms and app interoperability (e.g., pavucontrol/PulseAudio-style behavior around `target.object`).
- **Integration role:** Fine-grained runtime policy tuning layer used by standard policy components.
- **Risks:** `node.features.audio.no-dsp=true` can break JACK/patchbay compatibility; conflicting restore/follow options can surprise users; saved runtime values may mask config edits.
- **Study notes:** Distinguish global setting keys from similarly named per-device properties (e.g., per-device default route volumes).

