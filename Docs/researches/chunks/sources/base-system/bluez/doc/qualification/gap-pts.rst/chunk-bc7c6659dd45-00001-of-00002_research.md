# Chunk Research Report

## Scope
- Source file: `sources/base-system/bluez/doc/qualification/gap-pts.rst`
- Chunk id: `chunk-bc7c6659dd45-00001-of-00002`
- Byte range analyzed: `0-262144`
- File size context: source file is `290924` bytes; this chunk is partial and ends before EOF.
- Content type: reStructuredText qualification document containing manual BLE GAP PTS test results and operator runbooks.

## High-Level Structure In Chunk
- Header and metadata:
  - SPDX: `GPL-2.0-or-later`
  - Copyright: `2025-2026 Collabora Ltd.`
  - Title: `GAP test results`
  - PTS version marker: `8.5.3 Build 4`
- Setup section with global prerequisites.
- Large results table with columns:
  - `Test name`
  - `Result`
  - `Kernel`
  - `BlueZ`
  - free-form notes/procedure text
- Chunk ends inside a table row (`GAP/SEC/CSIGN/BI-03-C`), so row content is incomplete in this chunk.

## Visible APIs / Commands / Config Surfaces
This is documentation, but it defines operational interfaces used during qualification.

### 1) BlueZ CLI/API surfaces (documented usage)
- `btmgmt` command family:
  - `add-adv -d <hex> <instance>`
  - `advertising on|off`
  - `find -l` / `find -L`
  - `connectable on`
  - `discov on`
- `bluetoothctl` command family:
  - adapter/session controls: `power off/on`, `scan le`, `scan on`, `remove <bdaddr>`
  - advertising controls: `advertise on`, `advertise.name on`, `advertise.discoverable-timeout <sec>`, `advertise.timeout <sec>`
  - management passthrough commands: `mgmt.privacy on|off`, `mgmt.add-adv ...`, `mgmt.connectable on`, `mgmt.advertising on`, `mgmt.discov off|limited`, `mgmt.bredr off|on`, `mgmt.sc off`
  - agent/security controls: `agent off`, `agent DisplayYesNo`, `agent DisplayOnly`, `pair <bdaddr>`, `connect <bdaddr>`
  - GATT server setup commands used by security signing tests:
    - `gatt.register-service 0xFFFF`
    - `gatt.register-characteristic 0xAAAA encrypt-authenticated-read`
    - `gatt.register-characteristic 0xBBBB authenticated-signed-writes`
    - `gatt.register-application`
- `btgatt-client` usage:
  - `btgatt-client -d <pts_bdaddr>`
  - interactive commands include `set-sign-key -c <local_CSRK>` and `write-value -w -s 0x<handle> 0`
- Other tooling noted:
  - `l2test -r -P 4097 -S`
  - `grep` pipeline to extract `LocalSignatureKey` from `/var/lib/bluetooth/<iut_bdaddr>/<pts_bdaddr>/info`

### 2) Test configuration and IXIT/TSPX data contract
Global setup and per-test notes expose explicit config fields:
- Setup-level IXIT parameters:
  - `TSPX_iut_device_name_in_adv_packet_for_random_address`
  - `TSPX_iut_invalid_connection_interval_min` (set to `0004`)
- Additional IXIT/TSPX keys referenced by test outcomes/procedures:
  - `TSPX_conn_update_int_max`
  - `TSPX_conn_update_int_min`
  - `TSPX_conn_update_peripheral_latency`
  - `TSPX_conn_update_supervision_timeout`
  - `TSPX_gap_iut_role` (switch to `Central` for one scenario, reset to `Peripheral` post-condition)
  - `TSPX_encryption_before_service_request`
- Data placeholders used throughout the procedures:
  - `<bdaddr>`, `<pts_bdaddr>`, `<iut_bdaddr>`, `<local_CSRK>`, `0x<handle>`
  - explicit advertising payload hex blob appears repeatedly:
    - `0201040503001801180D095054532D4741502D3036423803190000`

## Control Flow / Execution Semantics (as documented)
The chunk describes manual control flow rather than code flow. Recurrent pattern:
1. Pre-condition phase:
   - reset pairing state (`remove <bdaddr>`) and adapter state (`power off/on`)
   - configure advertising/discoverability/connectability/privacy/agent modes
   - sometimes prepare GATT server and characteristics
2. On-demand triggers during PTS execution:
   - execute one-shot commands when PTS prompts (`pair`, `connect`, `find`, `scan`, `disconnect`)
3. Post-condition cleanup:
   - restore adapter flags (for example `mgmt.privacy off`, `mgmt.bredr on`, role reset)

Behavioral coupling visible in the text:
- Result validity depends on exact sequencing of management toggles and agent mode.
- Several tests are sensitive to timing/timeout behavior (especially connection parameter update).
- Some tests require multi-terminal choreography (`btgatt-client` in one terminal, `bluetoothctl` in another).

## Coverage Snapshot Within This Chunk
- Parsed test rows in this chunk: `133`
- Result distribution:
  - `PASS`: `125`
  - `FAIL`: `3`
  - `INC`: `5`
- Kernel versions in rows:
  - mostly `6.1` (`131` rows)
  - some `6.9` (`2` rows)
- BlueZ versions in rows:
  - mostly `5.69` (`131` rows)
  - isolated `5.70` (`1` row)
  - isolated `5.73` (`1` row)

Top test families seen in this chunk:
- `GAP/SEC`: 71 rows (`66 PASS`, `5 INC`)
- `GAP/CONN`: 22 rows (`20 PASS`, `2 FAIL`)
- `GAP/DISC`: 16 rows (`15 PASS`, `1 FAIL`)
- `GAP/IDLE`: 11 rows (`11 PASS`)
- `GAP/BOND`: 7 rows (`7 PASS`)
- `GAP/BROB`: 5 rows (`5 PASS`)
- `GAP/EST`: 1 row (`1 PASS`)

## Notable Failures / Inconclusive Results In-Chunk
### FAIL rows (explicitly visible)
- `GAP/DISC/GENM/BV-01-C`
  - note text asks whether IUT can send non-connectable advertising report.
- `GAP/CONN/DCON/BV-01-C`
  - note says IUT advertising packet with event type `1` (Directed Connectable Mode) was not found.
- `GAP/CONN/CPUP/BV-02-C`
  - note indicates expected connection parameter update request timeout did not match expectation and recommends IXIT tuning of `TSPX_conn_update_*` values.

### INC rows (explicitly visible)
- `GAP/SEC/SEM/BV-15-C`
- `GAP/SEC/SEM/BV-49-C`
- `GAP/SEC/AUT/BV-22-C`
  - note includes security procedure failure / lost bond confirmation prompt.
- `GAP/SEC/AUT/BV-25-C`
- `GAP/SEC/AUT/BV-27-C`
  - both AUT cases show pair/connect choreography and later note that PTS did not receive ATT service request.

## Dependencies and External Coupling
- Runtime stack dependency:
  - Linux kernel behavior is part of expected outcome (`6.1` / `6.9` in table)
  - BlueZ userspace version is part of expected outcome (`5.69+`)
- Tooling dependency:
  - requires BlueZ CLI tools (`btmgmt`, `bluetoothctl`, `btgatt-client`), plus `l2test` in some tests.
- Persistent-state dependency:
  - relies on Bluetooth bond database under `/var/lib/bluetooth/...` for CSRK extraction.
- Environment/hardware dependency:
  - several steps assume LE-capable dongle and specific PTS behavior/profile role settings.

## Risks / Fragility Signals
- High operator error risk:
  - many tests depend on exact pre-condition and post-condition order; skipped resets can invalidate results.
- State leakage risk:
  - repeated requirement to remove PTS device and toggle power/privacy/BR/EDR suggests stale adapter/bond state can skew outcomes.
- Timing sensitivity:
  - connection parameter update timeout and on-demand prompt response timing can cause nondeterministic FAIL/INC.
- Security test brittleness:
  - ATT service request expectations and pairing mode (`DisplayYesNo` vs `DisplayOnly`) strongly affect AUT/SEM outcomes.
- Documentation truncation risk in this chunk:
  - last row is cut mid-command (`gatt.re...`), so procedure continuity cannot be validated from this chunk alone.

## Unresolved Cross-Chunk References
Because this chunk ends at byte `262144` before EOF:
- `GAP/SEC/CSIGN/BI-03-C` row is incomplete (cut mid-line).
- Any subsequent rows, notes, and final table closure are outside this chunk and must be read from `chunk-bc7c6659dd45-00002-of-00002`.
- This report intentionally does not perform merged per-file synthesis.

## Worker Notes
- Constraint compliance:
  - analyzed only byte range `0-262144` from the specified source path.
  - no web browsing used.
  - only chunk report output file was created/updated for this task.
