# Research: `sources/base-system/bluez/client/mgmt.c`

## Purpose
`mgmt.c` implements the BlueZ Management (`mgmt`) CLI submenu and monitor submenu. It talks to the kernel Bluetooth management socket through `src/shared/mgmt` APIs, exposing controller config, discovery, pairing, key management, advertising instance management, PHY/configuration controls, experimental features, and monitor pattern operations.

## Important Symbols And Configuration
- Global control state:
  - `static struct mgmt *mgmt`, `mgmt_index` (selected controller or `MGMT_INDEX_NONE`).
  - `discovery`, `resolve_names` flags, plus `prompt` struct for interactive pairing input context.
  - `pending_index` for multi-controller async fan-out completion.
- Utility translators/parsers:
  - `settings2str`, `options2str`, `adv_flags2str`, `phys2str`, `str2phy`, `hex2bin`, `bin2hex`, `str2pattern`, `parse_mgmt_tlv`, `parse_bytes`.
- Event handlers (registered via `register_mgmt_callbacks`):
  - Index/controller/device lifecycle (`index_added`, `connected`, `device_found`, `flags_changed`, etc.).
  - Security/pairing prompts (`request_pin`, `user_confirm`, `request_passkey`, `passkey_notify`).
- Command infrastructure:
  - `send_cmd` wrapper preserves opcode/index metadata for callback logging.
  - Many command handlers build specific `mgmt_cp_*` payloads and send with `mgmt_send` / `mgmt_reply` / `mgmt_send_tlv`.
- Major command families in `mgmt_menu`:
  - Adapter/controller info: `revision`, `commands`, `config`, `info`, `extinfo`, `secinfo`, `expinfo`.
  - State toggles: power/connectable/discoverable/ssp/sc/le/bredr/privacy/debug/wbs.
  - Discovery/service discovery: `find`, `find-service`, `stop-find`.
  - Pairing/device control: `pair`, `cancelpair`, `unpair`, `block`, `unblock`, `disconnect`, `add-device`, `del-device`.
  - Key/OOB management: `keys`, `ltks`, `irks`, `local-oob`, `remote-oob`, `bredr-oob`, `le-oob`.
  - Advertising: `advinfo`, `advsize`, `add-adv`, `rm-adv`, `add-ext-adv-params`, `add-ext-adv-data`.
  - System/advanced operations: `read-sysconfig`, `set-sysconfig`, `get-flags`, `set-flags`, `hci-cmd`, `phy`, `io-cap`, `conn-info`, `get-clock`, experimental feature toggles.
- Submenus:
  - `mgmt_menu` and `monitor_menu` (`features`, `add-pattern`, `add-pattern-rssi`, `remove`).
- Initialization/teardown:
  - `mgmt_menu_pre_run` creates socket object (`mgmt_new_default`), optional debug hook (`MGMT_DEBUG`), callback registration.
  - `mgmt_remove_submenu` cancels/unregisters and unrefs socket object.

## Dependencies
- Kernel/BlueZ protocol headers: `bluetooth/mgmt.h`, `bluetooth/hci*.h`, `sdp/uuid` helpers.
- Shared infrastructure: `src/shared/{mgmt,io,mainloop,shell,util}.h`, `src/uuid-helper.h`.
- Public API export tie-in: `client/mgmt.h` declarations used by main client.

## Integration Role
This file is the command-and-control bridge from interactive shell actions to low-level kernel management opcodes/events. It complements the D-Bus-focused main client logic by covering operations only available or more direct via management socket commands.

## Risks And Observations
- Very broad opcode surface; regressions can be introduced by small parsing or length-check mistakes.
- Heavy async callback use with shared globals (`pending_index`, `prompt`, `discovery`) increases concurrency/state coupling risk.
- Multiple commands parse positional args with `strtol` and minimal range checks in some paths; malformed input handling depends on command-specific logic.
- Menu command table is large and manual; easy to drift between usage text and actual parser behavior.
- Security-sensitive paths (pairing, keys, OOB, HCI raw cmd) need careful privilege and validation review when modified.

## Study Notes
- First read `register_mgmt_callbacks` + event handlers to understand unsolicited flow.
- Then follow `mgmt_menu` entries to `cmd_*` handlers and corresponding mgmt opcodes.
- For complex operations, inspect request struct fill, endian helpers, and response length/status validation.
- Focus areas for deep dive: advertising command builders (`add-adv`, `add-ext-*`), sysconfig TLV handling, pairing prompt pipeline (`ask` + `prompt_input`).
