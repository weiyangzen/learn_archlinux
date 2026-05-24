# Research: sources/base-system/networkmanager/src/libnm-core-impl/nm-utils-private.h

Source group: `group-004025-8c854a69d71f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/libnm-core-impl/nm-team-utils.c`

**Purpose**
Implements the internal data model and conversion logic for team/team-port settings (`NMTeamSetting`): property storage, defaults, JSON parsing/synthesis, D-Bus variant conversion, verification, comparison, reset, and change notification.

**Important symbols / configuration**
- `TeamAttrData team_attr_datas[]`: central schema table mapping each `NMTeamAttribute` to:
  - setting property name
  - JSON key path (`js_keys`)
  - type (`NMValueType`)
  - defaults and optional range/enum constraints
  - controller/port applicability
- `SetFieldModeEnum` and `ResetJsonEnum`: govern whether a field is marked set/unset and whether changing a field invalidates cached JSON.
- `_runner_compat_lst`: cross-field compatibility matrix (runner-specific constraints).
- `link_watcher_attr_datas[]`: schema for link watcher JSON/D-Bus attributes.
- Key APIs:
  - config: `nm_team_setting_config_get/set`
  - attribute set/reset: `_nm_team_setting_value_set`, `nm_team_setting_value_reset`
  - list helpers: `...link_watchers_*`, `...runner_tx_hash_*`
  - validation: `nm_team_setting_verify`
  - D-Bus bridge: `nm_team_setting_reset_from_dbus`, `_nm_team_settings_property_to_dbus`

**Dependencies**
- GLib (`GPtrArray`, `GVariant`, `GError`, object notify/freeze/thaw).
- NM internal helpers:
  - value-type framework (`nm_value_type_*`)
  - JSON abstraction (`nm_json_vt`, `nm_json_*`)
  - link watcher objects (`nm_team_link_watcher_*`)
  - settings constants from `nm-setting-team(.h)` and `nm-setting-team-port(.h)`.

**Integration role**
- Acts as the canonical translator between:
  - user-facing/team setting properties,
  - persisted JSON `config`,
  - D-Bus key/value payloads.
- Supports strict vs relaxed parse modes:
  - strict-validated property mode when fields are manipulated directly.
  - relaxed “opaque JSON with partial extraction” when raw config is provided.

**Risks**
- Complex dual-source semantics (JSON config vs explicit properties) can cause subtle precedence issues; code intentionally ignores non-JSON attrs when valid JSON config is present.
- Field-set mask + default/unset behavior (`SET_UNLESS_DEFAULT`) is subtle and easy to mis-handle in callers.
- Link-watcher parsing is permissive in non-strict mode; malformed partial input may be silently dropped while preserving “invalid content” flags.
- Hardcoded range/enum lists require maintenance if teamd semantics evolve.

**Study notes**
- Start from `team_attr_datas[]` to understand every supported attribute and its JSON path.
- Follow state transitions through `_team_setting_attribute_changed()` to see when `_js_str` cache is cleared and strict mode toggled.
- Compare `_link_watcher_from_json()` vs `_link_watcher_from_variant()` for strictness differences.
- Review `nm_team_setting_reset_from_dbus()` for precedence and parse-flag behavior.

---

### `sources/base-system/networkmanager/src/libnm-core-impl/nm-team-utils.h`

**Purpose**
Declares internal `NMTeamSetting` structure, team attribute enum/bitflags, and APIs used by libnm-core internals for team/team-port setting manipulation.

**Important symbols / configuration**
- `NMTeamAttribute` enum:
  - shared attrs (`CONFIG`, `LINK_WATCHERS`)
  - controller-specific attrs
  - port-specific attrs
  - `_NM_TEAM_ATTRIBUTE_NUM` max-space for bitflag indexing.
- `nm_team_attribute_to_flags()`: packs attributes into a 32-bit change mask.
- `_NMTeamSettingData`:
  - cached JSON string/state flags (`_js_str_need_synthetize`, `strict_validated`, `js_str_invalid`)
  - `has_fields_mask`
  - union of controller/port value storage.
- API surface:
  - lifecycle: `nm_team_setting_new/free`
  - JSON config: `nm_team_setting_config_get/set`
  - typed getters/setters/reset
  - list APIs for link-watchers and runner tx-hash
  - verify/cmp/reset/reset_from_dbus
  - D-Bus property type descriptors (`nm_sett_info_propert_type_team_*`).

**Dependencies**
- Internal-only compile guard (`NM_NETWORKMANAGER_COMPILATION_WITH_LIBNM_CORE_PRIVATE`).
- NM core internal types and value-type system.
- GLib containers and GObject param/property types.

**Integration role**
- Contract header between this implementation and other libnm-core components (`NMSettingTeam`, `NMSettingTeamPort`, generic property/D-Bus machinery).

**Risks**
- Enum ordering and bitmask width are structural assumptions; changing them can break table indexing and change notifications.
- Typo in include guard macro name (`__NM_TEAM_UITLS_H__`) is consistent but nonstandard; refactors must preserve exact symbol to avoid accidental double-inclusion issues.

**Study notes**
- Read alongside `nm-team-utils.c`; almost every public/internal function here maps directly to implementation blocks there.
- Understand `has_fields_mask` semantics before changing setters or D-Bus import logic.

---

### `sources/base-system/networkmanager/src/libnm-core-impl/nm-utils-private.h`

**Purpose**
Private utility declarations for libnm-core, including team-setting D-Bus transform hooks used by the team utils implementation.

**Important symbols / configuration**
- Declares shared validation/conversion helpers (`_nm_utils_*`).
- Exposes team hooks:
  - `_nm_team_settings_property_to_dbus(...)`
  - `_nm_team_settings_property_from_dbus_link_watchers(...)`
- Provides `NMSettInfoPropertType` externs used by setting metadata tables.

**Dependencies**
- Depends on internal setting headers (`nm-setting-private.h`, `nm-setting-ip-config.h`) and NM type system.
- Built under private compilation guard only.

**Integration role**
- Central private header allowing multiple setting implementations to reuse conversion and validation hooks; team utils contributes implementations for the declared team-specific transforms.

**Risks**
- Broad, shared private header increases coupling; signature changes here can cascade across many setting modules.

**Study notes**
- For team-specific behavior, treat this file as declaration-only context and focus detailed logic in `nm-team-utils.c`.
- When tracing D-Bus property handling, follow call chain from metadata using these declared function pointers.

