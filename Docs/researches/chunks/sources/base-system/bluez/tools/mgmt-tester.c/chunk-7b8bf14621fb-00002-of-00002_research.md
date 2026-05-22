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

