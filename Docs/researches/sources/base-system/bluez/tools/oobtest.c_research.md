# Research: `sources/base-system/bluez/tools/oobtest.c`

## Purpose
Out-of-band pairing test harness that configures two controllers via BlueZ management interface and drives BR/EDR or LE pairing with configurable OOB data modes.

## Important Symbols / Config
- Feature toggles: `use_bredr`, `use_le`, `use_sc`, `use_sconly`, `use_legacy`, `use_random`, `use_privacy`, `use_debug`, `use_cross`.
- OOB provisioning toggles: `provide_tk`, `provide_p192`, `provide_p256`, `provide_initiator`, `provide_acceptor`.
- Controller selection: reads index list and picks two lowest controller IDs (`index1`, `index2`).
- Key event handlers:
  - `pin_code_request_event`, `new_link_key_event`, `new_long_term_key_event`.
- OOB data flow:
  - Reads local OOB (`READ_LOCAL_OOB_DATA` or `READ_LOCAL_OOB_EXT_DATA`).
  - Writes peer OOB via `MGMT_OP_ADD_REMOTE_OOB_DATA`.
  - Starts pairing with `MGMT_OP_PAIR_DEVICE`.
- Extensive controller setup sequencing in `read_info` and `set_powered_complete` (power cycle, clear keys, set BR/EDR/LE/SSP/SC/privacy/debug/bondable/static address).

## Dependencies
- BlueZ management (`src/shared/mgmt.h`) and mainloop.
- BlueZ crypto helper (`src/shared/crypto.h`) for TK generation.
- Bluetooth address/util helpers.

## Integration Role
- Regression and interoperability test utility for pairing paths and controller feature combinations.

## Risks / Caveats
- Destructive to local key material: explicitly clears link keys/LTKs/IRKs and remote OOB data.
- Requires at least two controllers and correct feature support; otherwise exits early.
- Complex option matrix with many invalid combinations guarded at runtime.

## Study Notes
- Best studied as a state machine from `read_index_list` -> `read_info` -> `set_powered_complete` -> `add_remote_oob_data_complete` -> `pair_device`.
- Validate option constraints in `main` before adding new test modes.
