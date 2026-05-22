# Chunk Research Report

- Worker slot: 52
- Chunk id: `chunk-58817a1b9f4a-00001-of-00002`
- Source: `sources/base-system/bluez/unit/test-bap.c`
- Byte range: `0-262144`
- Decoded lines in chunk: ~9107
- Chunk end status: **truncated mid-macro** (ends at `#define ENABLE_ASE3(id1, id`)

## 1) Chunk Scope and Purpose

This chunk contains the majority of BlueZ BAP unit-test scaffolding and a very large set of table-driven test vectors for:

- Unicast discovery (`DISC`)
- Unicast stream control client/server (`SCC`): Config Codec, Config QoS, Enable, Disable, Release, Update Metadata
- Unicast streaming (`STR`) across many LC3 parameter variants
- Broadcast source/sink config and streaming (`BSRC` / `BSNK`), including multi-BIS and vendor-specific codec cases

The code is heavily macro-driven (`IOV_DATA` command/response scripts), and uses a common `define_test(...)` harness to instantiate many test cases from small config structs.

## 2) Visible Data Structures, Constants, and Config Surfaces

## 2.1 Core structs

- `struct test_config`
  - Per-test behavior knobs: codec config (`cc`), expected BASE (`base`), QoS (`qos`), role flags (`snk`, `src`, `vs`), target stream `state`, optional `state_func`, stream count, optional PAC capabilities/QoS overrides, and optional custom setup transcript (`setup_data` + len).
- `struct test_data`
  - Runtime object graph: GATT client/server/db, BAP object and PAC handles, queues for CCC state and streams, I/O script vectors, and fd matrix.
- `struct notify`
  - Notification payload helper metadata.
- `struct ccc_state`
  - Tracks CCC value per handle for GATT CCC read callback.

## 2.2 Important constants/macros in this chunk

- Handle/id helpers for PAC/ASE/CP attributes:
  - `SNK_PAC_HND`, `SRC_PAC_HND`, `SNK_LOC_HND`, `SRC_LOC_HND`, `CTX_HND`, `SUP_CTX_HND`
  - `SNK_HND(i)`, `SRC_HND(i)`, `SNK_CCC_HND(i)`, `SRC_CCC_HND(i)`
  - `SNK_ID(i)`, `SRC_ID(i)`, `CP_HND`, `CP_CCC_HND`
- Default codec capability/qos objects:
  - `lc3_caps = LC3_CAPABILITIES(...)`
  - `lc3_qos` preset.
- Massive protocol-sequence macro families:
  - Discovery: `DISC_*`
  - Config Codec: `SCC_*`, `SCC_PDU*`
  - Config QoS: `QOS_*`, `QOS_PDU*`
  - Enable/Disable/Start/Release/Metadata: `ENABLE_*`, `DISABLE_*`, `START_*`, `ASE_*_RELEASE`, `ASE_*_METADATA`
  - Streaming combinations: `STR_*` (many LC3 frequency/duration/channel-allocation/rate combinations)
  - Broadcast helpers: `VS_CC`, `VS_CFG`, `QOS_BCAST`

## 2.3 Static test transcript arrays

- `setup_data[]`: canonical ATT discovery transcript for PAC + ASCS service topologies.
- `setup_data_no_location[]`: variant without location characteristics plus explicit find-information CCC discovery.

## 3) Visible APIs and Callback Surface

## 3.1 BlueZ shared APIs used

- ATT/GATT:
  - `bt_att_new`, `bt_att_set_debug`, `bt_att_unref`
  - `bt_gatt_client_new`, `bt_gatt_client_ready_register`, `bt_gatt_client_get_db`, `bt_gatt_client_unref`
  - `bt_gatt_server_new`, `bt_gatt_server_send_notification`, `bt_gatt_server_unref`
  - `gatt_db_new`, `gatt_db_unref`, `gatt_db_ccc_register`, `gatt_db_attribute_*`
- BAP:
  - Object/session: `bt_bap_new`, `bt_bap_unref`, `bt_bap_attach`, `bt_bap_attach_broadcast`, `bt_bap_register`, `bt_bap_unregister`
  - PACs: `bt_bap_add_pac`, `bt_bap_add_vendor_pac`, `bt_bap_remove_pac`, `bt_bap_pac_set_ops`, `bt_bap_pac_register`, `bt_bap_foreach_pac`
  - Streams: `bt_bap_stream_new`, `bt_bap_stream_config`, `bt_bap_stream_qos`, `bt_bap_stream_enable`, `bt_bap_stream_start`, `bt_bap_stream_disable`, `bt_bap_stream_release`, `bt_bap_stream_metadata`, `bt_bap_stream_get_config`, `bt_bap_stream_get_base`, `bt_bap_stream_get_state`
  - Broadcast sink verification: `bt_bap_verify_bis`
  - State/ready wiring: `bt_bap_ready_register`, `bt_bap_state_register`
- Utility/infra:
  - `queue_*`, `util_iov_dup`, `util_iov_free`, tester harness (`tester_add`, `tester_setup_io`, `tester_io_send`, etc.)

## 3.2 Local callback functions (representative)

- Setup/teardown and plumbing:
  - `test_setup`, `test_setup_server`, `test_client`, `test_server`, `test_bcast`, `test_teardown`
- GATT CCC/notify:
  - `gatt_ccc_read_cb`, `gatt_notify_cb`, CCC state helpers
- Unicast stream lifecycle callbacks:
  - `bap_config`, `bap_qos`, `bap_enable`, `bap_start`, `bap_disable`, `bap_release`, `bap_metadata`
- Broadcast state callbacks:
  - `bsrc_state_cfg`, `bsnk_state`, `bsnk_state_str`, `bsrc_state_str`
  - `bsrc_state_estab`, `bsrc_state_disable`, `bsrc_state_release`

## 4) Control Flow (Observed in this Chunk)

## 4.1 Test instantiation model

- `define_test(...)` allocates static `test_data`, injects default or config-overridden `caps`/`qos`, duplicates iov scripts, creates `streams` queue, and registers test with `tester_add(..., test_teardown)`.

## 4.2 Client-side flow (`test_setup` + `test_client`)

1. Create scripted I/O channel with `setup_data` or config-specific setup transcript.
2. Build ATT + GATT client DB.
3. In `test_client`, create local DB, optional local PACs (`test_setup_pacs`), then `bt_bap_new(local_db, remote_db)`.
4. Register ready/state callbacks and attach BAP to GATT client.
5. In `bap_ready`, iterate remote sink/source PACs; `pac_found` creates streams and begins config.
6. Progression across config/qos/enable/start is driven by callback chain and by `cfg->state` threshold.

## 4.3 Server-side flow (`test_setup_server` + `test_server`)

1. Create local GATT DB + CCC handlers + sink/source PACs.
2. Start `bt_gatt_server`.
3. `test_server` registers a global BAP attach callback (`bt_bap_register`), then sends scripted peer traffic.
4. On attach (`bap_attached`), optional state callback registration for streaming scenarios.

## 4.4 Broadcast flow (`test_bcast`)

1. Build single DB and create BAP with same DB for local/peer view.
2. `bt_bap_attach_broadcast(data->bap)`.
3. `test_bcast_config` adds source and/or sink broadcast PACs depending on config.
4. PAC-added callbacks allocate streams and configure them.
5. State callbacks validate config/base equality and advance to enable/start as needed; test passes when target terminal state is reached.

## 4.5 Teardown

- Unregister/unref BAP + GATT client/server + DB.
- Free script/base iov buffers, close tracked fds, remove PACs, destroy stream queue.

## 5) Dependencies and Coupling

- Strong compile-time dependence on BlueZ shared internals (`src/shared/*`, especially `bap.h`, `gatt-*`, `att.h`, `lc3.h`).
- Test vectors are tightly coupled to handle values and ATT byte-level sequences.
- Functional correctness depends on many macros (`LC3_CONFIG_*`, `LC3_QOS_*`, `BASE_*`, `IOV_DATA`) defined in headers and/or later file portions.

## 6) Risks and Notable Findings in This Chunk

## 6.1 Potential correctness risks

- **Possible role inversion in `test_setup_pacs`:**
  - When `cfg->src` is true, code adds a PAC with `BT_BAP_SINK` into `data->snk`.
  - When `cfg->snk` is true, code adds `BT_BAP_SOURCE` into `data->src`.
  - This may be intentional for counterpart simulation, but naming/flag semantics are counterintuitive and easy to misuse.

- **Inconsistent test-mode setup in nominally server test groups:**
  - `test_usr_scc_qos_vs`: case `BAP/USR/SCC/BV-134-C` uses `test_setup` + `test_client` (client path), unlike surrounding USR cases.
  - `test_usr_scc_disable`: case `BAP/USR/SCC/BV-139-C` also uses client path.
  - Could be intentional edge coverage; otherwise likely copy/paste mistakes.

- **Duplicate test case IDs in `test_usr_str_1_1_1_lc3`:**
  - IDs `BV-121`..`BV-124` appear twice for different parameter sets (48_3_2 / 48_4_2 and again 48_5_2 / 48_6_2), suggesting numbering collision.

## 6.2 Resource-management/test-harness risks

- `ccc_states` queue is allocated in server setup but not explicitly destroyed in `test_teardown` (only `streams` queue is destroyed).
- `streams` queue is destroyed with `queue_destroy(data->streams, NULL)`; stored stream objects are not explicitly unref'd/freed here (depends on external ownership semantics).

## 6.3 Maintenance risks

- Extensive macro-generated iov scripts make behavior hard to audit and fragile under handle/layout changes.
- The chunk contains hundreds of near-duplicate configs/cases; high copy/paste error surface (supported by duplicate BV numbering above).

## 7) Unresolved / Cross-Chunk References

Because this chunk ends at byte 262144 mid-definition, these items are unresolved until chunk 2 is read:

- Incomplete macro at chunk end:
  - `#define ENABLE_ASE3(id1, id...` (truncated)
- All subsequent logic that likely consumes `SCC_ASE2/3`, `QOS_ASE2/3`, `ENABLE_ASE2/3` helpers.
- Final test registration/entrypoint wiring (`main` not present in this chunk).
- Whether `setup_data_no_location` is used later via additional `test_config` blocks in chunk 2.
- Confirmation of whether the observed client/server test-mix anomalies are corrected or intentionally complemented later.

## 8) Coverage Summary for This Chunk

Covered from this byte range:

- Publicly visible test harness scaffolding for unicast + broadcast paths.
- ATT/GATT + BAP callback control flow.
- Discovery, SCC, metadata, and large LC3/VS config matrices.
- Broadcast source/sink SCC and STR groups (single and multi-BIS).

Not covered due chunk boundary:

- Remainder of macro section after `ENABLE_ASE3...`
- Any file trailer (likely test aggregation/runner entrypoint).
