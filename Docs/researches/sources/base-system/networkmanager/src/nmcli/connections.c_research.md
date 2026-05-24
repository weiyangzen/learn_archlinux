# Research: sources/base-system/networkmanager/src/nmcli/connections.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/src/nmcli/connections.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/src/nmcli/connections.c/chunk-252a73c22a8b-00001-of-00002_research.md` |
| 2 | 262144-396923 | `Docs/researches/chunks/sources/base-system/networkmanager/src/nmcli/connections.c/chunk-252a73c22a8b-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-252a73c22a8b-00001-of-00002`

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

### Chunk 2: `chunk-252a73c22a8b-00002-of-00002`

## Chunk Notes: `sources/base-system/networkmanager/src/nmcli/connections.c` (bytes `262144-396923`)

### Purpose
This chunk implements most of `nmcli connection`’s interactive/editor flow plus several non-interactive subcommands. It covers:
- Readline tab-completion behavior for editor and `nmcli con ...` prompts.
- Interactive connection editing menus (main + property submenu).
- Save/activate async callbacks and state handling.
- Connection operations: `edit`, `modify`, `clone`, `delete`, `monitor`, `reload`, `load`, `import`, `export`, `migrate`.
- Command dispatch wiring in `nmc_command_func_connection()`.

### Important Symbols and Configuration
- Enums: `NmcEditorMainCmd`, `NmcEditorSubCmd` for command parsing/state.
- Editor context: `NmcEditorMenuContext` (`level`, prompt, current setting, valid props).
- Async globals: `nmc_editor_cb_called`, `nmc_editor_error`, `nmc_editor_monitor_ac`.
- History file key: `NMCLI_EDITOR_HISTORY` in user cache dir; per-UUID command groups.
- Editor runtime toggles via `nmcli` subcommand:
  - `status-line` (show connection status line)
  - `save-confirmation` (confirm risky save/autoconnect)
  - `show-secrets`
  - `prompt-color` accepted in help text but explicitly ignored in logic.
- Main entry points in this chunk:
  - `do_connection_edit`, `editor_menu_main`, `property_edit_submenu`
  - `do_connection_modify`, `do_connection_clone`, `do_connection_delete`
  - `do_connection_import`, `do_connection_export`, `do_connection_migrate`
  - `nmc_command_func_connection`

### Dependencies
- GLib/GObject/GIO: `GError`, `GKeyFile`, `GWeakRef`, sources/timeouts, async callbacks.
- libnm objects/APIs: `NMClient`, `NMConnection`, `NMRemoteConnection`, `NMSetting*`, activation/update/delete/add flows.
- Readline/editline integration: completion hooks, prompt-sensitive generators.
- VPN plugin interfaces for import/export and WireGuard-specific import path.

### Integration Role
This code is the CLI-facing orchestration layer between user commands and NetworkManager/libnm operations. It:
- Parses command text into editor actions.
- Validates setting/property names and values before write.
- Keeps local editable connection state in sync with remote profile state.
- Bridges asynchronous libnm operations back into synchronous-feeling CLI UX via event-loop waits, progress, and messages.

### Risks and Fragile Areas
- Global mutable async state (`nmc_editor_*`) can be fragile/re-entrancy-prone.
- Manual wait loops with timeouts (`g_main_context_iteration`) can cause edge-case hangs/races.
- History persistence stores command lines (possibly sensitive values) in plaintext cache.
- `_split_cmd` is simple whitespace splitting; behavior with complex quoting depends on upstream input handling.
- Editor `set` path uses `ADD` modifier in one branch (commented as potentially unexpected behavior).
- Prompt/config UX inconsistency: `prompt-color` documented but ignored.

### Study Notes
- Trace editor control flow: `do_connection_edit()` -> `editor_menu_main()` -> `property_edit_submenu()`.
- Compare save/update/activate callback handling and how success/error/timeout are surfaced.
- Review how local-vs-remote dirty detection (`is_connection_dirty`) drives confirmations and activation gating.
- For VPN workflows, map plugin lookup/import/export error paths and temporary file handling in export.
