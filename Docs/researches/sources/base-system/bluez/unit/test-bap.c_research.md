# Research: sources/base-system/bluez/unit/test-bap.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/bluez/unit/test-bap.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/bluez/unit/test-bap.c/chunk-58817a1b9f4a-00001-of-00002_research.md` |
| 2 | 262144-298108 | `Docs/researches/chunks/sources/base-system/bluez/unit/test-bap.c/chunk-58817a1b9f4a-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-58817a1b9f4a-00001-of-00002`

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

### Chunk 2: `chunk-58817a1b9f4a-00002-of-00002`

# Chunk Research Report

- Worker slot: 4
- Chunk id: `chunk-58817a1b9f4a-00002-of-00002`
- Source: `sources/base-system/bluez/unit/test-bap.c`
- Byte range: `262144-298108`

## Scope Notes

This chunk starts in the middle of a macro expansion (first visible token is `2, id3) ...`) and includes the end of the file through `main()`. Several macro/function definitions it references are defined in earlier chunks.

## Visible APIs, Config, and Data

### Macro-level test scripting and PDU builders

The chunk defines/uses macro builders that encode BAP control-point exchanges and expected ATT payloads:

- `ENABLE_ASE4(id1, id2, id3, id4)`
- `START_ASE2(id1, id2)`
- Composite streaming scenario macros:
  - `STR_SNK_SRC_STREAMING(...)`
  - `STR_SNK2_STREAMING(...)`
  - `STR_SRC2_STREAMING(...)`
  - `STR_SNK2_SRC_STREAMING(...)`
  - `STR_SNK2_SRC2_STREAMING(...)`
- Codec wrappers:
  - `*_LC3(...)` wrappers pass `LC3_CODEC_ID_DATA`
  - `*_VS(...)` wrappers pass `VS_CODEC_ID_DATA`

These macros combine:

- Discovery/service setup fragments (`DISC_*`, `SCC_*`, `QOS_*`)
- CP operations (`ENABLE_*`, `START_*`)
- Expected notifications (`*_NOTIFY(...)`)

They form declarative scenario scripts for define-test registration.

### BAP.TS configuration macro families

The chunk defines numerous named profiles aligned with BAP.TS sections:

- `4.10.1`: `DISC_AC1_*`, `DISC_AC2_*`, `DISC_AC4_*`, `DISC_AC10_*` + matching `STR_*`
- `4.10.2` vendor specific: `DISC_VS_AC*`, `STR_VS_AC*`
- `4.10.3`/`4.10.4` mixed sink/source ASEs: `DISC_AC3/5/7i`, `DISC_VS_AC3/5/7`
- `4.10.5`..`4.10.13`: `DISC_AC7ii_*`, `DISC_AC6i`, `DISC_AC6ii_*`, `DISC_AC9i`, `DISC_AC9ii_*`, `DISC_AC8i`, `DISC_AC8ii_*`, `DISC_AC11i`, `DISC_AC11ii_*`
- Additional custom stress discovery:
  - `DISC_MANY` using `DISC_SRC_ASE(0x000000ff, 0, LC3_PAC_CAPS(0xf), UNKNOWN_PAC_CAPS)`

### Test configuration data (`struct test_config` instances)

The chunk defines expected outcomes for `bt_bap_select()` in many `cfg_str_*` objects, including:

- role enablement flags (`.snk`, `.src`)
- selected channel location arrays (`.snk_locations[]`, `.src_locations[]`, `-1` terminators)
- expected QoS (`.qos = LC3_QOS_8_1_1`) when streaming is exercised
- stream count forcing (`.streams`) to disambiguate profiles with equivalent PACS
- vendor-specific mode (`.vs = true`)
- optional setup override:
  - `.setup_data = setup_data_no_location`
  - `.setup_data_len = ARRAY_SIZE(setup_data_no_location)`
- custom PAC capabilities in `cfg_str_many_2` / `cfg_str_many_8` via `.pac_caps`

Notably, several `(ii)` variants deliberately omit QoS with TODO comments to test selection only.

### Per-selection state carrier

`struct test_select_data`:

- `data`: parent `struct test_data *`
- counters: `num_src`, `num_snk`
- collected selected locations: `src_locations[4]`, `snk_locations[4]`
- `rpac`: currently paired remote PAC
- `stream_idx`: monotonically assigned stream/CIS index

## Control Flow in This Chunk

### Streaming path helpers

1. `streaming_ucl_state(...)` is registered as the BAP state callback.
2. On `BT_BAP_STREAM_STATE_CONFIG`:
   - clones cfg QoS, sets `cig_id = 0`
   - acquires/creates transport via `streaming_ucl_create_io(...)`
   - calls `bt_bap_stream_qos(...)`
3. On `BT_BAP_STREAM_STATE_QOS`:
   - waits until all selected streams reach QoS (`data->id` countdown)
   - then enables each stream in `data->streams`
   - optionally connects IO before enabling unless target steady state is ENABLING
4. On `BT_BAP_STREAM_STATE_ENABLING`:
   - conditionally calls `streaming_ucl_connect(stream)`
5. On `BT_BAP_STREAM_STATE_STREAMING`:
   - executes `streaming_ucl_do_stream(...)` which performs dummy data loopback validation

`streaming_ucl_do_stream(...)` behavior:

- gets per-stream user index (`bt_bap_stream_get_user_data`)
- resolves IO fd pair using stream QoS `cis_id`
- chooses data direction by stream dir (sink/source)
- writes stream index and a sentinel, reads peer value back
- fails test on mismatch or counter underflow
- passes test when all expected stream callbacks complete (`data->id == 0`)

`streaming_ucl_create_io(...)` behavior:

- rejects duplicate IO setup
- reads pending QoS pointers through `bt_bap_stream_io_get_qos`
- if already in connecting phase, returns existing CIS id
- if CIS unset, allocates first free `data->fds[i]` slot and writes CIS id into QoS object(s)
- creates `socketpair(AF_UNIX, SOCK_SEQPACKET|SOCK_CLOEXEC, ...)`
- marks stream connecting with `bt_bap_stream_io_connecting(stream, fd)`

### Selection path

- `test_select(...)` initializes IO, GATT db, PACS, BAP object and callbacks, then attaches BAP client.
- `bap_select_ready(...)` runs once BAP is ready:
  - iterates sink and source PACs with `bt_bap_foreach_pac(..., test_select_pac, ...)`
  - validates accumulated selected locations against cfg arrays
  - if cfg has no target latency, marks test passed immediately (selection-only mode)

`test_select_pac(...)`:

- stores current `rpac`
- calls `bt_bap_select(..., cfg->streams, &count, test_select_cb, sdata)`

`pac_select(...)` (installed as PAC ops `.select`):

- records selected `location` into sink/source arrays with bounds checks
- builds codec config (`cc`) by appending:
  - cfg base CC blob (`data->cfg->cc`)
  - LTV for Audio_Channel_Allocation (type `0x05`, len `0x03`, value `location` as LE32)
- invokes select callback: `cb(lpac, 0, &cc, &metadata, &data->cfg->qos, cb_data)`

`test_select_cb(...)`:

- if no target latency, exits with TODO warning (streaming not implemented for that case)
- else creates stream (`bt_bap_stream_new`), locks it, queues it, assigns QoS CIG/CIS strategy:
  - auto-assignment if `cfg->streams == 0` (unset IDs)
  - fixed separate CIS when `cfg->streams > 0` using `stream_idx`
- configures stream via `bt_bap_stream_config(...)`
- stores stream index in user data

### Test registration and program entry

`test_ucl_str()` registers many UCL stream tests via `define_test(...)`, covering:

- Generic LC3 AC1/2/3/4/5/6/7/8/9/10/11 variants
- vendor-specific counterparts
- left/right split variants for `(ii)` profiles
- two custom BLUEZ scenarios (`BLUEZ-1`, `BLUEZ-2`) for channel down-selection behavior

`main(...)` initializes tester and registers full suite groups:

- `test_disc()`
- `test_scc()`
- `test_bsrc_scc()`
- `test_bsnk_scc()`
- `test_bsnk_str()`
- `test_bsrc_str()`
- `test_ucl_str()`

Then runs `tester_run()`.

## Dependencies Observed in This Chunk

### BlueZ/BAP APIs

- stream lifecycle and transport:
  - `bt_bap_stream_new`, `bt_bap_stream_lock`, `bt_bap_stream_config`
  - `bt_bap_stream_qos`, `bt_bap_stream_enable`
  - `bt_bap_stream_get_qos`, `bt_bap_stream_get_dir`
  - `bt_bap_stream_get_io`, `bt_bap_stream_set_io`
  - `bt_bap_stream_io_get_qos`, `bt_bap_stream_io_is_connecting`, `bt_bap_stream_io_connecting`
  - `bt_bap_stream_set_user_data`, `bt_bap_stream_get_user_data`
- PAC/select:
  - `bt_bap_select`, `bt_bap_foreach_pac`, `bt_bap_pac_get_type`, `bt_bap_pac_set_ops`
- BAP object orchestration:
  - `bt_bap_new`, `bt_bap_set_debug`, `bt_bap_ready_register`, `bt_bap_state_register`, `bt_bap_attach`

### Test framework/util/system

- test harness: `define_test`, `tester_*`, `FAIL_TEST()`, `tester_test_passed/failed`
- queue API: `queue_push_tail`, `queue_get_entries`
- glib assert: `g_assert`
- iovec builder: `util_iov_push_mem`, `util_iov_push_u8`, `util_iov_push_le32`
- socket/io: `socketpair`, `read`, `write`, `io_get_fd`
- GATT/db: `gatt_db_new`, `bt_gatt_client_get_db`

## Risks and Gaps (as visible here)

1. Callback-phase IO mutation risk
- Code TODO explicitly notes `bt_bap_stream_set_io()` is not correct from ENABLING callback context (`streaming_ucl_state`).
- Could hide ordering/race bugs versus production sequence.

2. Partial test coverage for selection-only variants
- Many `(ii)` configs intentionally omit QoS and streaming checks.
- Leaves CIS-linking and bidirectional simultaneous connect behavior unverified.

3. ATT MTU known failure path
- Test comment says AC11(i) scenario fails due to ATT MTU size.
- This may mask regressions in larger CC/metadata payload handling.

4. Fixed-size location capture buffers
- `src_locations[4]`/`snk_locations[4]` hard cap in `test_select_data`.
- Over-selection triggers failure; valid for current fixtures but brittle if scenario set grows.

5. Non-audio payload simulation
- Streaming validation uses simple integer loopback and sentinel writes.
- Transport integrity is checked, codec encode/decode and timing semantics are out of scope.

## Unresolved Cross-Chunk References

Because this chunk begins mid-file and heavily composes earlier macros/types, the following are unresolved in this chunk alone and must be resolved against prior chunks:

- Macro primitives and constants:
  - `DISC_*`, `SCC_*`, `QOS_*`, `*_NOTIFY`, `SNK_ID`, `SRC_ID`, `CP_HND`
  - codec/qos/data macros such as `LC3_CODEC_ID_DATA`, `VS_CODEC_ID_DATA`, `QOS_SRC_8_1_1_DATA`, `LC3_QOS_8_1_1`
  - PAC capability macros: `LC3_PAC_CAPS`, `VS_PAC_CAPS`, `UNKNOWN_PAC_CAPS`, etc.
- Types and globals:
  - `struct test_config`, `struct test_data`
  - `setup_data_no_location`
  - `test_setup_pacs`, `test_setup`, and other suite setup helpers
- Earlier test group functions called by `main()`:
  - `test_disc`, `test_scc`, `test_bsrc_scc`, `test_bsnk_scc`, `test_bsnk_str`, `test_bsrc_str`
