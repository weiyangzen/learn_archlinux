## `sources/base-system/networkmanager/src/nmcli/connections.c` (chunk `0-262144`)

**Purpose**
- Implements much of `nmcli connection` command behavior: listing/showing profiles, showing active details, activating/deactivating, adding profiles, parsing property arguments, interactive `--ask` questionnaire flow, and readline tab completion.
- Bridges user-facing CLI syntax to libnm `NMConnection` / `NMActiveConnection` objects and async D-Bus operations.

**Important symbols and configuration**
- Core data structs: `OptionInfo`, `MetagenConShowRowData`, `ActivateConnectionInfo`, `ConnectionCbInfo`, `TabCompletionInfo`.
- Output metadata tables: `metagen_con_show`, `metagen_con_active_general`, `metagen_con_active_vpn`, `nmc_fields_con_active_details_groups`.
- Sorting/display logic: `nmc_active_connection_cmp()`, `con_show_get_items()`, `con_show_get_items_cmp()`, `parse_preferred_connection_order()`.
- Field splitting for detailed show: `split_required_fields_for_con_show()` with pseudo-groups `profile` / `active`.
- Activation flow: `nmc_activate_connection()`, `activate_connection_cb()`, `check_activated()`, timeout/progress callbacks.
- Deactivation flow: `do_connection_down()` + state/timeout callbacks.
- Add/modify parsing pipeline: `nmc_process_connection_properties()`, `set_property()`, `set_option()`, `enable_type_settings_and_options()`.
- Dynamic ask suppression/enablement cache: `_dynamic_options_set/get()`, `enable_options()`, `disable_options()`, `reset_options()`.
- Extensive usage/help text functions (`usage_connection_*`).
- Key constants: `NMC_FIELDS_SETTINGS_NAMES_ALL`, `NMC_FIELDS_CON_SHOW_COMMON`, prompt macros.

**Dependencies**
- Heavy GLib/GIO use: `GPtrArray`, `GArray`, `GHashTable`, async callbacks, `GMainLoop`, `GOutputStream`, `GError`.
- libnm + nmcli internals: connection/device lookup, settings metadata (`nm_meta_*`), printing/selection framework (`nmc_meta_generic_*`, `parse_output_fields`, `nmc_print_table`), secret agent helpers.
- Readline/editline hooks for CLI completion and interactive editing.

**Integration role**
- Central command handler layer for `nmcli connection` subcommands (`show`, `up`, `down`, `add`, etc.) in client mode and offline mode.
- Integrates three domains:
1. CLI UX (help text, prompts, completion, pretty progress).
2. Data/model translation (setting aliases, property aliases, mandatory/optional option logic).
3. Async NM operations (activate/deactivate/add, secret retrieval, timeout handling).

**Risks and edge cases observed**
- Large single-file command surface increases coupling and regression risk.
- Some behavior is intentionally compatibility-driven and surprising:
  - Active/invisible connection handling can expose IDs from active objects even when profile visibility is restricted.
  - Backward-compat special-case for IP config on port connections (`disabled/ignore` only).
- Dynamic option-state cache is static/global-ish (`_dynamic_options_set`), so correctness depends on `reset_options()` discipline.
- Multiple async flows with shared global loop/progress state (`progress_id`, `quit()`) can be fragile if new paths forget wait/cleanup symmetry.
- Several comments note known inconsistencies/technical debt (VPN info duplication, libnm visibility inconsistency).

**Study notes**
- Good entry points for behavior tracing:
1. `do_connections_show()` for listing/detail modes and field routing.
2. `do_connection_up()` + `nmc_activate_connection()` for activation lifecycle.
3. `do_connection_add()` + `nmc_process_connection_properties()` for argument interpretation and setting mutation.
- Metadata-driven design is key: many CLI semantics are defined by `nm_meta_setting_infos_editor`/property info, not hardcoded per setting.
- Chunk ends mid `nmcli_editor_tab_completion()`; editor completion path is only partially visible here.
