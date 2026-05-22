# Chunk Research Report

## Scope
- Source: `sources/base-system/bluez/tools/mgmt-tester.c`
- Chunk: `chunk-7b8bf14621fb-00001-of-00002`
- Byte range analyzed: `0-262144` (first half of file)
- Approximate decoded line coverage in this chunk: `1-7648`
- Constraint adherence: analysis limited to this chunk; no web usage.

## High-Level Purpose (Visible in This Chunk)
This chunk implements most of BlueZ `mgmt-tester` test harness plumbing plus a very large matrix of static test vectors for management (MGMT) opcodes. It sets up emulated controllers/hosts (`hciemu`, `bthost`), sends MGMT commands, validates MGMT responses/events and expected HCI commands, and tracks async completion through condition counters.

## Visible APIs / Data Contracts

### Includes and external interfaces
- System/lib headers: stdlib/string/unistd/ioctl/fcntl/errno + `glib.h`.
- Bluetooth stack headers: `bluetooth.h`, `hci.h`, `hci_lib.h`, `mgmt.h`, `l2cap.h`.
- Emulator/monitor: `monitor/bt.h`, `emulator/vhci.h`, `emulator/bthost.h`, `emulator/hciemu.h`, `emulator/btdev.h`.
- Shared test infra: `src/shared/util.h`, `tester.h`, `mgmt.h`, `queue.h`.

### Core state structs
- `struct test_data` (lines ~44+): per-test runtime state.
  - Holds mgmt handles (`mgmt`, `mgmt_alt`), event registration IDs, selected HCI emu type/index, expected settings/version/manufacturer, condition counters, expected HCI queue, and a socket fd.
- `struct devcoredump_test_data` (lines ~295+): coredump state machine payload (`IDLE/ACTIVE/DONE/ABORT/TIMEOUT`) and expected line data.
- `struct hci_cmd_data` + `struct hci_entry`: expected HCI opcode/params and queue wrapper.
- `struct generic_data` (lines ~317+): main static test descriptor schema.
  - Encodes setup knobs, command payload generators, expected statuses/params/events/HCI opcodes, pairing behavior flags, LE/SC/pin/auth options, advertisement payloads, and optional coredump expectations.
- `struct setup_mgmt_cmd` (lines ~612+): compact setup command tuple (`send_opcode`, `send_param`, `send_len`).

### Key helper functions (defined in this chunk)
- Lifecycle/setup:
  - `test_pre_setup`, `read_version_callback`, `read_commands_callback`, `read_index_list_callback`, `index_added_callback`, `index_removed_callback`, `test_post_teardown`.
- Condition tracking:
  - `test_add_condition`, `test_add_setup_condition`, `test_condition_complete`, `test_setup_condition_complete`.
- Generic validation callbacks:
  - `command_generic_callback`, `command_generic_new_settings`, `command_generic_new_settings_alt`, `command_generic_event_alt`, `verify_alt_ev`.
- HCI validation callbacks:
  - `command_setup_hci_callback`, `command_hci_callback`, `command_hci_list_callback`, `match_hci_cmd_opcode`.
- Pairing key validators:
  - `verify_ltk` (+ `ltk_is_authenticated`, `ltk_is_sc`), `verify_link_key` (+ `lk_is_authenticated`, `lk_is_sc`).
- Setup scenario helpers:
  - `setup_bthost`, `setup_pairing_acceptor`, `setup_start_discovery`, `setup_multi_uuid*`, `setup_load_ltks_20_by_1`, `setup_add_advertising*`, `setup_ext_adv_*`, etc.

### Macros / test registration templates
- `test_full(...)` macro and typed wrappers (`test_bredrle`, `test_bredr20`, `test_bredr`, `test_le`, `test_bredrle50`, `test_bredrle52`, `test_bredrle60`, `test_hs`).
- Encodes expected controller version/manufacturer/supported+initial settings per emulated type.

### Notable static feature/config blobs
- Experimental feature enabling payloads:
  - Mesh UUID enable payload (`set_exp_feat_param_mesh`).
  - Debug UUID enable payload (`set_exp_feat_param_debug`).
- Extended advertising parameter/data fixtures (`ext_adv_params_valid`, `ext_adv_data_valid`, expected HCI translations).
- Numerous opcode-specific request/response fixtures (power/connectable/discoverable/privacy/pairing/UUID/OOB/controller-cap/etc).

### Test vector inventory visible in this chunk
A regex inventory over this chunk found `347` `static const struct generic_data` definitions. Distribution by `send/setup_send opcode` in this chunk includes:
- Heavy coverage: `MGMT_OP_PAIR_DEVICE (33)`, `MGMT_OP_ADD_ADVERTISING (25)`, `MGMT_OP_SET_POWERED (21)`, `MGMT_OP_SET_DISCOVERABLE (20)`, `MGMT_OP_SET_CONNECTABLE (19)`.
- Also broad coverage over `READ_*`, `SET_*`, `LOAD_*`, `ADD/REMOVE_*`, `EXT_ADV_*`, `GET_CONN/CLOCK_INFO`, etc.

## Control Flow / Execution Semantics

### Pre-setup flow
1. `test_pre_setup` creates two mgmt sockets (`mgmt`, `mgmt_alt`), optionally enables debug logging + debug experimental feature.
2. Sends `READ_VERSION`, `READ_COMMANDS`, `READ_INDEX_LIST`.
3. `read_index_list_callback` registers for index add/remove events and initializes `hciemu`.
4. `index_added_callback` stores index, issues `READ_INFO`, and enables mesh experimental feature.
5. `read_info_callback` validates address/version/manufacturer/settings/class and finally notifies host ready via `bthost_notify_ready(... tester_pre_setup_complete)`.

### Setup gating model
- Async setup/test completion is explicit via counters:
  - `unmet_setup_conditions` gates `tester_setup_complete()`.
  - `unmet_conditions` gates `tester_test_passed()`.
- This allows multiple callbacks (MGMT + HCI + pairing events) to complete in any order while still requiring all expected observations.

### Runtime test orchestration
- `test_setup`:
  - Registers pairing-related MGMT events (`PIN_CODE_REQUEST`, `USER_CONFIRM_REQUEST`, `USER_PASSKEY_REQUEST`).
  - Configures client-side `bthost` options (PIN, IO capability, auth requirements, LE support, SC support, reject-confirm behavior).
  - Executes setup command sequences from `setup_settings` with command-specific param shaping:
    - special handling for discoverable/privacy/start-discovery/set-exp-feature,
    - optional no-BR/EDR path (`SET_LE` then `SET_BREDR off`).
- Last setup command receives callback `setup_complete`, which either triggers scenario-specific setup function (`data->test_setup`) or `setup_bthost`.

### Validation paths
- MGMT command response path (`command_generic_callback`):
  - checks status (with optional `fail_tolerant` behavior), expected response length, expected bytes/function-generated bytes.
- Alt-MGMT event path (`command_generic_event_alt`):
  - validates expected event length/payload or custom verifier.
- Settings-event path (`command_generic_new_settings*`):
  - validates bitmask transitions and unregisters listeners once done.
- HCI command observation path:
  - single expected command (`command_hci_callback`) or queue-based multi-command matching (`command_hci_list_callback`).

### Pairing/security-specific behavior
- Pairing request payloads can be dynamically generated from client bdaddr (`pair_device_send_param_func`).
- Key verification logic enforces expected authentication and SC/non-SC semantics for LTK/link-key events:
  - `just_works` expects unauthenticated keys.
  - MITM-like flows expect authenticated keys.
  - `expect_sc_key` toggles strict SC-type checks.

## Dependencies and Coupling
- Strongly coupled to BlueZ internal test libraries and emulator stack:
  - `mgmt_*` API for request/reply/event handling.
  - `hciemu_*`, `bthost_*`, `btdev_*`, `vhci_*` for virtual controller and client behavior.
  - `tester_*` framework for lifecycle, pass/fail, logging.
  - `queue_*` for expected-HCI tracking.
- Data-format coupling to kernel/BlueZ mgmt ABI constants and packet shapes (`MGMT_OP_*`, `MGMT_EV_*`, status codes, struct layouts).

## Risks / Fragility Signals (Visible Here)
- Async ordering sensitivity:
  - many setup helpers fire multiple `mgmt_send` calls without per-command callbacks, relying on backend ordering/behavior.
- Brittle byte-level assertions:
  - extensive direct `memcmp` on response/event/HCI payloads; small ABI or implementation changes can break tests.
- Hard-coded magic constants:
  - fixed expected versions/settings/manufacturer in macro wrappers; platform variance may cause false failures.
- Partial tolerance logic complexity:
  - `fail_tolerant` only tolerates status/non-status class mismatch in a specific way (`!!status` comparison), which can hide/overreport edge regressions depending on status code semantics.
- Queue cleanup assumptions:
  - `command_hci_list_callback` removes expected entries when opcode matches; missing/duplicate commands can leave dangling unmet conditions.
- Potential lifetime assumptions:
  - several helper functions return pointers to static buffers reused across calls (intentional but stateful).

## Unresolved / Cross-Chunk References
Because this is chunk `00001-of-00002`, several important pieces are incomplete or not visible yet:
- Truncated function at chunk end:
  - `setup_mgmt_cmd_callback(...)` starts at ~line 7647 and is cut mid-signature; its behavior is unresolved in this chunk.
- Registration/dispatch of many helpers likely appears later:
  - exact binding from each `generic_data` test vector to execution entrypoints (test table/main registration block) is not fully visible here.
- Completion of later helper callbacks and teardown paths tied to truncated region are unknown from this chunk alone.

## Practical Notes for Next Chunk Worker
- Continue from `setup_mgmt_cmd_callback` definition onward and map:
  - how `setup_mgmt_cmd_arr` is executed,
  - final command dispatch glue,
  - test case registration list and `main()`/suite bootstrap.
- Confirm how `mgmt_settings_id`, `mgmt_alt_settings_id`, `mgmt_alt_ev_id`, and `expect_hci_q` are initialized/populated (some initialization points likely in chunk 2).
