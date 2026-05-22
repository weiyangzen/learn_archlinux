# Research: `sources/base-system/bluez/profiles/ranging/rap_hci.c`

## Purpose
`rap_hci.c` implements RAP’s LE Channel Sounding (CS) HCI integration: per-device CS state machine management, LE CS subevent registrations, command/event sequencing, and parsing of CS procedure result payloads into RAP callback structures.

## Important Symbols And Config
- `enum cs_state` + `state_names[]`: CS control states (`INIT`, `WAIT_CONFIG_CMPLT`, `WAIT_SEC_CMPLT`, `WAIT_PROC_CMPLT`, `STARTED`, etc.).
- `struct cs_state_machine`:
  - pointers to `hci` and `rap`
  - state tracking (`current_state`, `old_state`)
  - `event_ids` queue (registered subevent IDs)
  - `procedure_active` guard
  - per-instance CS options `cs_opt` (role, sync antenna, max tx power, RTT type)
  - `role_enable` preserved for command encoding
  - `conn_mappings` handle-to-connection metadata.
- Connection mapping helpers:
  - `add_conn_mapping`, `find_mapping_by_handle`, `remove_conn_mapping`, `remove_rap_mappings`.
- Command path:
  - `rap_send_hci_def_settings_command` sends `BT_HCI_CMD_LE_CS_SET_DEF_SETTINGS`.
- Event handlers:
  - `rap_rd_rmt_supp_cap_cmplt_evt`
  - `rap_cs_config_cmplt_evt`
  - `rap_cs_sec_enable_cmplt_evt`
  - `rap_cs_proc_enable_cmplt_evt`
  - `rap_cs_subevt_result_evt`
  - `rap_cs_subevt_result_cont_evt`
- Step parsing pipeline for interleaved CS payloads:
  - `parse_i_q_sample` (24-bit split into signed 12-bit I/Q)
  - `parse_mode_zero_data`, `parse_mode_one_data`, `parse_mode_two_data`, `parse_mode_three_data`
  - `parse_cs_step` dispatch by `CS_MODE_*`.
- Public integration APIs exported to RAP layer:
  - `bt_rap_attach_hci`
  - `bt_rap_set_conn_handle`
  - `bt_rap_clear_conn_handle`
  - `bt_rap_detach_hci`

## Dependencies
- Shared BlueZ utilities and RAP APIs: `src/shared/{util,queue,rap}.h`.
- HCI event/command definitions: `monitor/bt.h`.
- Logging: `src/log.h`.
- Endian conversion and parsing support: `<endian.h>`, iovec pull helpers (`util_iov_pull_*`).

## Integration Role
- Receives an existing raw HCI handle from `rap.c` and registers LE CS subevent callbacks against it.
- Converts raw HCI CS events into RAP-level event structures and forwards via callbacks:
  - `bt_rap_hci_cs_config_complete_callback`
  - `bt_rap_hci_cs_sec_enable_complete_callback`
  - `bt_rap_hci_cs_procedure_enable_complete_callback`
  - `bt_rap_hci_cs_subevent_result_callback`
  - `bt_rap_hci_cs_subevent_result_cont_callback`.
- Maintains per-device mapping and state so multiple RAP instances can share one adapter raw HCI channel safely.

## Risks / Observations
- Subevent parsing is defensive but complex; truncated payload cases often log and return, potentially dropping partial telemetry.
- `parse_cs_step` checks payload size, but parser functions consume from shared iovec; malformed `length` values can desynchronize remaining parse stream.
- Role semantics are split:
  - `role_enable` for outbound HCI command
  - `cs_opt.role` overwritten from config-complete event; misuse risk if callers conflate both meanings.
- Handles are mapped per state machine, but event handlers do not directly re-lookup mapping during each callback; correctness depends on RAP association (`sm->rap`) established at attach time.
- State transitions include TODOs for initiator-specific command progression, indicating incomplete initiator flow coverage.

## Study Notes
- File combines transport/event glue and protocol decoding; highest-value review areas are:
  - state transition correctness around failure paths
  - bounds correctness for step data parsing
  - cleanup symmetry in `bt_rap_attach_hci` fail path and `bt_rap_detach_hci`.
- This is the primary source for understanding BlueZ LE CS measurement payload interpretation in RAP.
