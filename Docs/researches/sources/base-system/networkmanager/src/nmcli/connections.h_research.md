# Research: sources/base-system/networkmanager/src/nmcli/connections.h

Source group: `group-004147-ba3aefc99c00`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/nmcli/README.md`
- **Purpose**: Minimal orientation for `nmcli` as NetworkManager’s CLI frontend using D-Bus via `libnm`.
- **Important symbols/config**: No code; points users to authoritative manpages (`nmcli`, `nmcli-examples`, `nm-settings-nmcli`) and bash completion.
- **Dependencies**: Conceptual dependency on NetworkManager daemon, D-Bus, `libnm`.
- **Integration role**: Entry doc for developers/users to map CLI behavior to documented interfaces/settings.
- **Risks**: README is intentionally sparse; behavior details must be pulled from manpages/source, not this file.
- **Study notes**: Treat as index only; real semantics are in command implementations and `NmcMetaGenericInfo` tables.

## FILE: `sources/base-system/networkmanager/src/nmcli/agent.c`
- **Purpose**: Implements `nmcli agent` subcommands for running as secret agent, polkit agent, or both.
- **Important symbols/config**:
  - `nmc_command_func_agent()` dispatch table: `secret`, `polkit`, `all`.
  - `do_agent_secret()`: creates `NMSecretAgentSimple`, connects `secrets_requested`, increments `nmc->should_wait`.
  - `do_agent_polkit()`: initializes polkit listener via `nmc_polkit_agent_init`, connects error/registered signals.
  - `do_agent_all()`: composes both paths and preserves first error state.
  - Local readline prefill hook (`pre_input_deftext`, `set_deftext`) for secret prompts.
- **Dependencies**:
  - `libnmc-base/nm-secret-agent-simple.h`
  - `polkit-agent.h`, `libnmc-base/nm-polkit-listener.h`
  - readline/editline APIs
  - GLib main loop (`loop` external)
- **Integration role**: Bridges interactive terminal input to NM secret requests and polkit authorization callbacks; keeps nmcli process resident for async agent work.
- **Risks**:
  - `do_agent_polkit()` increments `should_wait` twice in success path; correctness depends on external decrement lifecycle.
  - Secret prompting is terminal-interactive; non-interactive contexts can fail/cancel.
  - Global readline hook usage can be fragile if concurrent prompt paths ever overlap.
- **Study notes**: Compare with `common.c:nmc_secrets_requested()` to understand differences between agent-mode secret flow and command-time secret flow.

## FILE: `sources/base-system/networkmanager/src/nmcli/common.c`
- **Purpose**: Core shared utilities for nmcli: metadata-based printing, connection lookup, secret prompting, readline handling, async command dispatch, completion helpers, and error simplification.
- **Important symbols/config**:
  - **Metadata printers**:
    - `_metagen_ip4_config_get_fcn`, `_metagen_ip6_config_get_fcn`, `_metagen_dhcp_config_get_fcn`
    - exported arrays `metagen_ip4_config`, `metagen_ip6_config`, `metagen_dhcp_config`
    - `print_ip_config()`, `print_dhcp_config()`
  - **Lookup helpers**:
    - `nmc_find_connection()` (supports `id|uuid|path|filename`, unique-match rules for `uuid/path`)
    - `nmc_find_active_connection()` (adds `apath`)
  - **Secrets flow**:
    - `vpn_openconnect_get_secrets()` integration
    - `get_secrets_from_user()` and `nmc_secrets_requested()`
  - **Readline subsystem**:
    - `nmc_readline()`, `nmc_readline_echo()`, `nmc_cleanup_readline()`
    - masking via `nmc_secret_redisplay()`
    - state globals (`nmcli_in_readline`, `rl_string`, hooks)
  - **Async command execution**:
    - `nmc_do_cmd()` + `call_cmd()`
    - lazy `NMClient` init (`got_client`)
    - offline mode stdin keyfile loader (`read_offline_connection*`)
  - **Misc**:
    - completion (`nmc_complete_strv`, `nmc_complete_bool`)
    - `nmc_error_get_simple_message()`
    - `nm_connectivity_to_string()`
- **Dependencies**:
  - GLib/GIO async primitives (`GTask`, `GInputStream`, main context)
  - `libnm` types (`NMClient`, `NMConnection`, `NMIPConfig`, `NMDhcpConfig`)
  - keyfile parser (`nm_keyfile_read`)
  - readline/history
  - VPN helper (`nm_vpn_openconnect_authenticate_helper`)
- **Integration role**: This is a central plumbing layer used by many nmcli command modules for I/O, command routing, and consistent output semantics.
- **Risks**:
  - Heavy use of global state (`loop`, readline globals, completion context) may complicate reentrancy/thread-safety.
  - Offline mode reads entire stdin keyfile into memory; malformed/large input handling depends on GLib error paths.
  - Secret handling must avoid leakage; code stifles history during hidden input, but behavior differs by readline feature macros.
  - Matching behavior (`uuid` prefix unique requirement) can surprise callers if ambiguity appears.
- **Study notes**:
  - Trace `NMCCommand` flags (`needs_client`, `needs_nm_running`, `supports_offline`, `needs_offline_conn`) to understand command lifecycle.
  - Meta table pattern (`NMC_META_GENERIC`) is key to extending printed fields without rewriting formatter logic.

## FILE: `sources/base-system/networkmanager/src/nmcli/common.h`
- **Purpose**: Public header for shared nmcli helpers defined in `common.c`.
- **Important symbols/config**:
  - Printing APIs: `print_ip_config`, `print_dhcp_config`
  - Lookup APIs: `nmc_find_connection`, `nmc_find_active_connection`
  - Secret callback: `nmc_secrets_requested`
  - Readline/completion APIs and globals (`nmc_rl_pre_input_deftext`, `nmc_rl_set_deftext`)
  - Command dispatcher: `nmc_do_cmd`
  - Completion macro: `nmc_complete_strings(...)` -> `nmc_complete_strv`
  - Exported meta tables and connectivity stringifier.
- **Dependencies**: Includes `nmcli.h` and secret-agent type header; exposes libnm/GLib types transitively.
- **Integration role**: Contract boundary used across nmcli submodules for shared behavior and consistent command plumbing.
- **Risks**:
  - Global extern (`nmc_rl_pre_input_deftext`) exposes mutable shared state.
  - Variadic functions/macros require careful call-site correctness.
- **Study notes**: Use this header as the index of reusable nmcli primitives; then jump to `common.c` for behavior details.

## FILE: `sources/base-system/networkmanager/src/nmcli/connections.h`
- **Purpose**: Interface for connection-focused command helpers and metadata exposed by the connections module.
- **Important symbols/config**:
  - Runtime functions: `nmc_monitor_connections`, `nmc_process_connection_properties`, `nmc_active_connection_cmp`, state-color mapping.
  - Validation helper: `nmc_connection_check_deprecated`.
  - Exported metadata groups: `metagen_con_show`, `metagen_con_active_general`, `metagen_con_active_vpn`, `nmc_fields_con_active_details_groups`.
- **Dependencies**: Depends on `nmcli.h` core types (`NmCli`, `NMConnection`, `NMActiveConnection`, `NMMetaColor`).
- **Integration role**: Declares APIs consumed by command handlers for `connection`/monitor/active-display operations.
- **Risks**: Header-only view here; behavior, sorting semantics, and deprecation checks require corresponding `.c` review before changing CLI output contracts.
- **Study notes**: Next step for deeper research is the matching `connections.c` implementation, especially meta field arrays and property mutation path (`nmc_process_connection_properties`).

