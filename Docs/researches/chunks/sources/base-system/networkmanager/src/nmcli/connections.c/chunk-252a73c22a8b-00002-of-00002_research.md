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
