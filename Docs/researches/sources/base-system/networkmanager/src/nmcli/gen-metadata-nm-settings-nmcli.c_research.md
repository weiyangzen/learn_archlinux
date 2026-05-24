# Research: sources/base-system/networkmanager/src/nmcli/gen-metadata-nm-settings-nmcli.c

Source group: `group-004148-432206efedd1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/nmcli/devices.c`

**Purpose**
- Implements most `nmcli device` subcommands (`status/show/set/connect/reapply/modify/disconnect/delete/monitor/wifi/lldp/checkpoint`) plus completion, display metadata, and async operation orchestration.
- Acts as the command-layer bridge between CLI UX and `libnm` device/connection APIs.

**Important symbols/configuration**
- Metadata tables drive output schemas:
  - `metagen_device_status`, `metagen_device_detail_general`, `metagen_device_detail_connections`, `metagen_device_detail_capabilities`, `metagen_device_detail_wired_properties`, `metagen_device_detail_wifi_properties`.
  - Section registry: `nmc_fields_dev_show_sections`.
  - Wi-Fi and LLDP field layouts: `nmc_fields_dev_wifi_list`, `nmc_fields_dev_lldp_list`.
- Command dispatch:
  - Top-level: `nmc_command_func_device()`.
  - Subcommand tables: `device_wifi_cmds`, `device_lldp_cmds`.
- Device/AP ordering and completion:
  - `nmc_get_devices_sorted()`, `compare_devices()`.
  - `sort_access_points()`, `compare_aps()`, `find_ap_on_device()`.
- Async state carriers:
  - `AddAndActivateInfo`, `DeviceCbInfo`, `ModifyInfo`, `DeviceSetCbInfo`, `ScanInfo`, `WifiListData`, `CheckpointCbInfo`.
- UX/config defaults:
  - Timeouts default per operation (`connect` 90s, `reapply/disconnect/delete` 10s, hotspot 60s).
  - `device show` and `device lldp` default multiline unless mode specified.
  - Wi-Fi list `--rescan auto` uses 30s freshness window.

**Dependencies**
- Heavy use of `libnm` (`NMClient`, `NMDevice*`, `NMAccessPoint`, `NMConnection`, `NMCheckpoint`).
- GLib/GObject async primitives and containers (`GPtrArray`, `GArray`, `GError`, signals, timeouts, cancellables).
- nmcli internal helpers from `common.h`, `connections.h`, `utils.h`, `nm-client-utils`, secret/polkit helpers.

**Integration role**
- Central CLI executor for device lifecycle actions and reporting.
- Reuses generic nmcli table printers/parsers (`nmc_print_table`, `parse_output_fields`, `print_*_config`) and plugs in device-specific fetch/format logic.
- Handles policy-sensitive flows: starts polkit/secret agent, performs checkpointed command execution.

**Risks**
- High callback/state complexity; easy to introduce lifecycle bugs (double-finish, dangling signal handlers, timeout races).
- Mixed sync/async behavior (`set autoconnect` sync vs `set managed` async) can surprise callers/tests.
- Wi-Fi scan logic has race/ratelimit handling; behavior can vary with daemon/device state.
- Security/UX edge: password display paths (`show-password`, hotspot generated keys) must stay tightly controlled by flags/options.
- String-format heavy output code: field mismatches or enum additions can silently desync metadata expectations.

**Study notes**
- Read in slices: metadata getters → command entrypoints → async callback chains.
- For behavior debugging, trace `nmc->return_value`, `nmc->return_text`, `nmc->should_wait`, `nmc->nowait_flag`.
- For Wi-Fi flows, follow `do_device_wifi_*` + `save_and_activate_connection()` + activation callbacks.
- For output regressions, start from `nmc_fields_*` arrays and section selection in `show_device_info()`.

---

## FILE: `sources/base-system/networkmanager/src/nmcli/devices.h`

**Purpose**
- Public interface for device command module used by other nmcli translation units.

**Important symbols/configuration**
- Exposes completion/monitor helpers: `nmc_complete_device()`, `nmc_complete_bssid()`, `nmc_monitor_devices()`.
- Exposes sorted device helper: `nmc_get_devices_sorted()`.
- Exposes state coloring helper: `nmc_device_state_to_color()`.
- Declares externally shared metadata arrays for output field definitions (`metagen_*`, `nmc_fields_*`).

**Dependencies**
- Includes `nmcli.h`; relies on `NMClient`, `NMDevice`, `NmcMetaGenericInfo`, `NMMetaColor` types from core nmcli/libnm headers.

**Integration role**
- Contract layer between `devices.c` implementation and rest of nmcli output/command infrastructure.

**Risks**
- Header/implementation drift on exported metadata symbols can break link-time or runtime field parsing.
- External users may rely on array ordering conventions; reordering can cause subtle output changes.

**Study notes**
- Treat these extern arrays as part of nmcli’s stable internal ABI between modules.
- When changing field names/types in `devices.c`, verify corresponding declarations remain aligned here.

---

## FILE: `sources/base-system/networkmanager/src/nmcli/gen-metadata-nm-settings-nmcli.c`

**Purpose**
- Standalone generator that emits XML-like metadata (`<nm-setting-docs>`) for nm-settings/nmcli property docs from `NMMetaSettingInfoEditor` and property descriptors.

**Important symbols/configuration**
- Entry point: `main()` iterates `nm_meta_setting_infos_editor` and prints setting/property attributes.
- Formatting/validation helpers:
  - `get_property_format()`, `get_property_valid_values()`, `get_property_special_values()`.
  - Specialized helpers: enum/int/mac/ethtool/multilist/DCB handling.
- Diagnostics:
  - `prop_assert`, `prop_warn`, `prop_abort` using `_prop_log()` with setting/property context.
- Output mechanics:
  - `_xml_escape_attribute()`, `_indent_level()`.
  - Includes `format`, `values`, `special-values`, and optional `nmcli-description`.

**Dependencies**
- `libnmc-setting` metadata descriptors (`nm-meta-setting-desc/base`).
- `libnm` enum/introspection helpers (`nm-enum-utils`, GType system).
- GLib utilities for strings/arrays and logging.

**Integration role**
- Build-time/doc-generation utility feeding nmcli setting documentation (not command runtime path).
- Encodes property type semantics into human-readable doc metadata, aligned with nmcli editor metadata model.

**Risks**
- Generator correctness depends on descriptor completeness (`property_typ_data`, enum ranges, subtype modes).
- Fatal assertions (`g_error`) can stop doc generation when new property formats/subtypes are introduced but not handled.
- Output schema is ad-hoc XML-like; downstream parsers are sensitive to attribute naming and escaping behavior.

**Study notes**
- If docs miss/incorrect values, inspect `get_property_valid_values()` decision path first.
- New `NMMetaPropertyTypeFormat` additions require explicit handling in both format and valid/special value logic.
- Warnings (`prop_warn`) indicate partial coverage cases that may silently reduce doc quality.

