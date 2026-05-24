# Research: sources/base-system/bluez/tools/mgmt-tester.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/bluez/tools/mgmt-tester.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/bluez/tools/mgmt-tester.c/chunk-7b8bf14621fb-00001-of-00002_research.md` |
| 2 | 262144-515097 | `Docs/researches/chunks/sources/base-system/bluez/tools/mgmt-tester.c/chunk-7b8bf14621fb-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7b8bf14621fb-00001-of-00002`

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

### Chunk 2: `chunk-7b8bf14621fb-00002-of-00002`

# Chunk Research: `sources/base-system/bluez/tools/mgmt-tester.c` (chunk-7b8bf14621fb-00002-of-00002)

## Scope
- Analyzed byte range: `262144-515097` only.
- This chunk starts mid-function (first visible token is trailing `ata)`), then contains large portions of test fixtures, setup/test callbacks, and the tail of `main()` test registration.

## High-Level Role of This Chunk
- Defines a large matrix of management API test vectors (`static const struct generic_data ...`) for:
  - legacy and extended advertising,
  - PHY configuration and scan parameter behavior,
  - device flags and experimental features,
  - LL privacy (accept list/resolving list interactions),
  - suspend/resume behavior,
  - HCI devcoredump verification.
- Implements orchestration callbacks and test runners that:
  - register expected mgmt events/HCI hooks,
  - issue mgmt commands (sync/nowait),
  - coordinate async completion through condition counters,
  - simulate controller-side actions via `hciemu`/`bthost`/`vhci`.
- Registers a large set of tests in `main()`; in this chunk alone, 486 `test_*` registrations are visible.

## Visible APIs / Data / Configuration

### Core execution helpers in this chunk
- `setup_command_generic(const void *test_data)`
  - Generic setup dispatcher: optional setup HCI expectation hook, optional single setup mgmt command, or setup command array dispatch.
  - Uses `test_add_setup_condition()`/`test_setup_condition_complete()` semantics.
- `test_command_generic(const void *test_data)`
  - Generic test dispatcher:
    - optional `MGMT_EV_NEW_SETTINGS` subscriptions (`mgmt` + `mgmt_alt`),
    - optional alternate-event subscription on `mgmt_alt`,
    - optional single expected HCI command hook or HCI command list queue,
    - optional dynamic parameter producer via `send_func`,
    - optional `force_power_off` path (`mgmt_send_nowait` + direct HCI power-off ioctl).
  - Ends by issuing command and adding completion condition.
- `add_expect_hci_list(struct test_data *data)`
  - Converts `expect_hci_list` descriptors into queued runtime expectations.

### Setup/test helper functions added in this chunk
- Advertising/PHY setup:
  - `setup_add_adv_param_1m`, `setup_add_advertising_1m`, `setup_add_advertising_connectable_1m`
  - `set_phy_callback`, `setup_phy_configuration`
- Device flags / experimental features:
  - `setup_get_dev_flags`, `read_exp_feature_callback`, `setup_set_exp_feature_alt`
- LL privacy setup chain:
  - `setup_load_irks_callback`, `setup_add_device_callback`, `setup_remove_device_callback`,
  - `setup_add_adv_callback`, `setup_add_adv_callback_adv`,
  - `setup_ll_privacy_set_flags_1`, `setup_ll_privacy_add_2`, `setup_ll_privacy_set_flags_3`, `setup_ll_privacy_3_devices`,
  - `setup_ll_privacy_set_flags_4`, `setup_ll_privacy_add_3`, `setup_ll_privacy_device2_discovry`,
  - `setup_ll_privacy_add_4`, `setup_ll_privacy_set_flags_5`, `setup_ll_privacy_set_flags_6`,
  - `setup_ll_privacy_adv_3_devices`, `setup_ll_privacy_adv_1_device_2_advs`,
  - `setup_add_2_advertisings`, `setup_add_2_advertisings_no_power`,
  - `setup_ll_privacy_enable_powered`, `setup_ll_privacy_add_adv`, `setup_ll_privacy_add_device`
- Specialized test flows:
  - race/check hooks: `check_scan`, `hook_delay_cmd`, `trigger_device_found`, `check_le_ext_adv_discovery`
  - pairing/unpair subflows: `pairing_new_conn`, `test_pairing_acceptor`, `test_pairing_acceptor_ll_privacy_le_random`, plus several command/event callbacks for pair/unpair/remove/add chains
  - connection-triggered command runner: `connected_event`, `test_command_generic_connect`
  - ext adv + connection behavior checks: `test_adv_enable_hook`, `disconnected_event`, `le_connected_event`, `add_device_callback`, `test_connected_and_advertising`
  - controller capability parser: `read_50_controller_cap_complete`, `test_50_controller_cap_response`
  - suspend/resume trigger helpers and tests
  - devcoredump verification: `verify_devcd`, `test_hci_devcd`

### Static configuration/test vectors heavily defined in this chunk
- Multiple `static const uint8_t` command/expected payload blobs for:
  - mgmt cp/rp inputs and outputs,
  - HCI command payload expectations,
  - event payload expectations.
- 132 `static const struct generic_data ...` instances in chunk.
- Representative families:
  - `add_advertising_*`, `add_ext_advertising_*`, `remove_ext_advertising_*`, `multi_ext_advertising_*`
  - `get_phy_success`, `set_phy_*`
  - `start_discovery_*_ext_scan_*`, `stop_discovery_*`
  - `get_dev_flags_*`, `set_dev_flags_*`
  - `read_exp_feat_*`, `set_exp_feat_*`
  - `ll_privacy_*` (add/remove device, set flags, discovery, advertising, pair/unpair)
  - `suspend_resume_success_*`
  - `dump_complete`, `dump_abort`, `dump_timeout`

### Main test registration visible in this chunk
- Tail of `main()` registers a very broad matrix of tests across BR/EDR, LE, and 5.0 feature gates (`test_bredrle`, `test_le`, `test_bredrle50`, `_full` variants).
- Includes large suites for:
  - core mgmt commands,
  - advertising/ext advertising and discovery,
  - LL privacy, pairing/unpairing,
  - suspend/resume,
  - experimental features,
  - devcoredump.

## Control Flow and Execution Model

### 1) Setup phase orchestration
- Setup helpers queue asynchronous expectations first (event registration/HCI command hooks), then issue setup mgmt commands.
- Setup completion is condition-based; each expected async callback decrements setup conditions.

### 2) Test execution dispatcher (`test_command_generic`)
- Runtime behavior is mostly data-driven from `generic_data`:
  - event subscriptions (`expect_alt_ev`, settings events),
  - HCI observation mode (single command or ordered list),
  - optional dynamic send parameter generation,
  - command issue path (`mgmt_send` vs `mgmt_send_nowait` + forced power off).
- A completion condition is always added for the command callback path.

### 3) Scenario-specific orchestration
- Many tests build multistep chains by callbacks that issue next mgmt command:
  - pair -> disconnect -> unpair,
  - add device -> add another -> remove,
  - discovery start -> delayed peer advertising trigger -> verification,
  - suspend/resume state toggling with timed triggers.

### 4) External emulator/hardware simulation usage
- Uses `hciemu`, `bthost`, `vhci` to emulate controller and peer behavior:
  - program scanning/advertising/connect actions,
  - install pre/post HCI command hooks,
  - force suspend/resume,
  - trigger/read devcoredump artifacts.

## Dependencies Observed in This Chunk
- Mgmt transport/test framework APIs:
  - `mgmt_send`, `mgmt_send_nowait`, `mgmt_register`, `mgmt_unregister`
  - `mgmt_opstr`, `mgmt_evstr`, `mgmt_errstr`
  - `tester_*` lifecycle/logging/assertion/scheduling APIs
- Emulator and host stack:
  - `hciemu_*`, `bthost_*`, `vhci_*`
- Data structures/types/macros from BlueZ and kernel Bluetooth headers:
  - `struct mgmt_cp_add_advertising`, `struct mgmt_rp_add_advertising`,
    `struct mgmt_ev_controller_resume`, `struct mgmt_rp_read_controller_cap`,
    `MGMT_OP_*`, `MGMT_EV_*`, `MGMT_STATUS_*`, `BT_HCI_CMD_*`
- Local utility/container helpers:
  - queue (`queue_new`, `queue_push_tail`), allocator macro (`new0`), endian helpers, `ARRAY_SIZE`, `PTR_TO_INT`.

## Risks / Fragility Points in This Chunk
- Event validation gaps:
  - 3 explicit `TODO: validate the event` markers in new-link-key callbacks; currently only presence/timing is checked, not full payload integrity.
- Potential parser robustness issue in controller capability parser:
  - `read_50_controller_cap_complete` advances by `offset += (tag_len - sizeof(tag_type))` without explicit guard for `tag_len < sizeof(tag_type)` or overrun before dereference.
- Devcoredump parsing is brittle:
  - `verify_devcd` mutates tokenization state with `saveptr++` after `State` parsing; relies on exact formatting and null-placement semantics.
- Flake-prone timing dependencies:
  - multiple paths rely on fixed waits (`tester_wait(1/2/...)`) and asynchronous emulator behavior, making CI timing sensitivity likely.
- Race-oriented tests intentionally stress kernel paths:
  - `test_add_remove_device_nowait` intentionally injects delayed emulator response to expose kernel race/crash windows.
- Shared ID slot reuse:
  - `data->mgmt_discov_ev_id` is reused for different event registrations in multiple scenarios; safe only if lifetimes are tightly controlled.
- Setup sequences often fire multiple `mgmt_send(..., NULL callback)` operations before dependent commands; ordering relies on kernel/controller serialized command processing assumptions.

## Unresolved Cross-Chunk References (defined outside this byte range)
These are used in this chunk but not defined within this chunk’s visible range:
- Core callbacks/helpers:
  - `command_generic_callback`, `command_generic_event_alt`, `command_generic_new_settings`, `command_generic_new_settings_alt`
  - `command_hci_callback`, `command_hci_list_callback`, `command_setup_hci_callback`
  - `setup_mgmt_cmd_callback`, `setup_powered_callback`, `setup_discovery_callback`, `setup_add_advertising_callback`
  - `discovering_event`, `setup_bthost`, `setup_add_adv_param`
- Test framework state helpers:
  - `tester_get_data`, `test_add_condition`, `test_condition_complete`,
    `test_add_setup_condition`, `test_setup_condition_complete`,
    `tester_setup_complete`, `tester_setup_failed`, `tester_test_failed`, `tester_test_passed`, `tester_test_abort`
- Parameter/data symbols declared elsewhere:
  - many payload vectors and settings arrays used here (e.g., `settings_powered_le`, `set_local_name_param`, `add_device_success_param_*`, `remove_device_param_*`, `start_discovery_*`, etc.) are partially outside this range.
- Registration helpers/macros:
  - `test_bredrle`, `test_bredrle_full`, `test_bredrle50`, `test_bredrle50_full`, `test_bredr`, `test_le`, `tester_run`, `tester_init` implementation details are outside this chunk.

## Notable Design Pattern in This Chunk
- The file is strongly data-driven: hundreds of cases are encoded as `generic_data` rows, while a relatively small set of generic runners/callbacks execute and validate behavior. This lowers per-test code duplication, but increases coupling to shared callback correctness and condition bookkeeping.
