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

