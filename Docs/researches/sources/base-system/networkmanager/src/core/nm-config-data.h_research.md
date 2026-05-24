# Research: sources/base-system/networkmanager/src/core/nm-config-data.h

Source group: `group-003936-0303648a9434`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [nm-config-data.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/core/nm-config-data.c)
- Purpose: Implements `NMConfigData`, an immutable snapshot of merged NetworkManager configuration (user + internal), plus lookup helpers for device/connection defaults and global DNS objects.
- Important symbols/configuration: `NMConfigDataPrivate`; `MatchSectionInfo` precomputed indices for `[connection*]`/`[device*]`; `_merge_keyfiles()` semantics for internal override keys (`.set`, `.was`, atomic section marker); connectivity fields; `no_auto_default`, `ignore_carrier`, `assume_ipv6ll_only`; `NMGlobalDnsConfig`/`NMGlobalDnsDomain` parsing and D-Bus conversion.
- Dependencies: GLib/GObject (`GKeyFile`, `GHashTable`, `GVariant`), match-spec utilities (`nm_match_spec_*`), device APIs (`NMDevice`), config parser helpers from `nm-config.c`.
- Integration role: Central read API used by daemon/runtime logic (`nm_config_get_data()` users) to resolve effective values, detect changes (`nm_config_data_diff`), emit warnings, and expose normalized global DNS state over D-Bus.
- Risks: Subtle precedence/ordering bugs in match-section processing (`stop-match`, reversed section priority); invalid internal markers can hide user keys unexpectedly; defaulting behavior differs between “missing” and “invalid” in several numeric/boolean paths; global DNS requires `*` default domain or config is dropped.
- Study notes: Track the lifecycle `constructed()` → precompute infos → getter-only usage; understand `_match_section_infos_lookup()` and how `has_match` affects callers; compare `nm_global_dns_config_cmp()` vs `global_dns_equal()` usage contexts.

### [nm-config-data.h](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/core/nm-config-data.h)
- Purpose: Public/private interface contract for `NMConfigData` and global DNS config types.
- Important symbols/configuration: `NMAuthPolkitMode`; `NMConfigGetValueFlags`; `NMConfigChangeFlags` split into cause bits vs change-result bits; `NMDnsResolveMode`; API for device config/default lookup and global DNS serialization.
- Dependencies: Depends on platform base types and forward declarations (`NMDevice`, `NMPlatformLink`, DHCP manager helpers).
- Integration role: Defines what other core modules can query from immutable config snapshots and what flags are emitted on reload/config-change signals.
- Risks: Bitflag misuse between CAUSE and RESULT domains can cause wrong reload behavior; consumers must honor ownership/nullable return conventions (`char**`, `GSList`, borrowed pointers).
- Study notes: Keep an eye on macros `NM_CON_DEFAULT*` and linker section `connection_defaults`; these are critical for validating allowed connection-default keys.

### [nm-config.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/core/nm-config.c)
- Purpose: Owns live config manager `NMConfig`: load/merge files, apply CLI overrides, maintain internal override file, expose runtime state, reload, and emit `config-changed`.
- Important symbols/configuration: `NMConfigCmdLineOptions`; `read_entire_config()` load order (`system conf.d` → `run conf.d` → base file → user conf.d → CLI); `read_config()` key validation and `+/-` list/spec merge behavior; internal persistence protocol (`intern_config_read/write`, `.set/.was`, atomic sections); `_set_config_data()` diff/signal path; state file and per-device run-state APIs.
- Dependencies: `NMConfigData`; GLib initable/signals; keyfile helpers; DHCP/device/platform utilities; logging and nm-utils string/spec utilities.
- Integration role: This is the orchestrator between disk/CLI inputs and in-memory immutable snapshots consumed by the rest of daemon; also persists daemon-driven policy changes (managed state, global DNS internal config, connectivity enable).
- Risks: Precedence mistakes can silently alter effective config; internal file reconciliation can drop overrides when `.was` mismatches; mixed handling of raw/string keyfile values can create parsing edge cases; reload path intentionally ignores disk unless specific cause bits are present.
- Study notes: Follow the three distinct data planes: user config, internal config, runtime state; verify how `nm_config_set_values()` enforces atomic markers and optional persistence; map `NM_CONFIG_CHANGE_*` flow from reload cause to emitted signal payload.

### [nm-config.h](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/core/nm-config.h)
- Purpose: Declares `NMConfig` API surface, constants, runtime state types, and device state persistence interface.
- Important symbols/configuration: defaults (`NM_CONFIG_DEFAULT_CONNECTIVITY_*`), `NMConfigConfigureAndQuitType`, `NMConfigState`, device-state structs/enums (`NMConfigDeviceStateData`, managed type), reload/state/config mutator APIs.
- Dependencies: Includes `nm-config-data.h` and base config headers; exposes types used by many core components.
- Integration role: Contract for daemon startup (`nm_config_setup/new`), dynamic updates (`nm_config_set_values`, reload), and state persistence (`nm_config_state_set`, `nm_config_device_state_*`).
- Risks: API exposes mutable operations with persistence toggles (`allow_write`, `force_rewrite`) that are easy to misuse; varargs state setter requires strict sentinel discipline.
- Study notes: Pair each public mutator with its `nm-config.c` implementation path to understand side effects (disk write, signal emission, diff flags).

