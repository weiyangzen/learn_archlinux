# Research: sources/multimedia/sof/tools/topology/topology2/include/components/rtnr/default_bytes.conf

Source group: `group-026213-ba7905c0adde`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/tools/topology/topology2/include/components/rtnr/default_bytes.conf`

**Purpose**
- Defines default IPC4 RTNR *bytes* payload object: `Object.Base.data."rtnr_bytes_config"`.
- Comment states this was copied/modified from topology1 RTNR capture pipeline and mapped to `param_id = 0` (`SOF_RTNR_CONFIG`).

**Important symbols / configuration**
- Object key: `rtnr_bytes_config`.
- Raw blob starts with `0x53,0x4f,0x46,0x34` (`"SOF4"` signature).
- Contains a fixed-size hex sequence (appears to include header-like fields plus config body).
- Includes notable literal values such as `0x20,0x00,0x00,0x00` and terminal `0x80,0xbb,0x00,0x00` (exact semantic meaning not declared in file).

**Dependencies**
- Depends on SOF topology2 config parser supporting `Object.Base.data` byte blobs.
- Semantically coupled to IPC4 RTNR ABI/parameter layout and `SOF_RTNR_CONFIG` interpretation in firmware/driver.
- Provenance dependency: topology1 source macro file referenced in comments.

**Integration role**
- Serves as default RTNR algorithm configuration payload used when building/instantiating RTNR component topology for IPC4.
- Likely consumed by control/IPC path that sends param id 0 data to RTNR module.

**Risks**
- Opaque hardcoded bytes: hard to review/maintain; field-level mistakes are easy and silent.
- Drift risk versus firmware ABI if RTNR config struct evolves.
- Endianness/size assumptions are implicit; no in-file validation metadata.

**Study notes**
- For deeper mapping, compare blob offsets against RTNR IPC4 struct definitions in SOF firmware headers.
- Track who references `rtnr_bytes_config` in topology2 includes/templates to confirm exact load path.
- Add/generated docs for blob field breakdown would reduce future reverse-engineering cost.

---

### FILE: `sources/multimedia/sof/tools/topology/topology2/include/components/rtnr/default_data.conf`

**Purpose**
- Defines default IPC4 RTNR *data* payload object: `Object.Base.data."rtnr_data_config"`.
- Comment maps it to `param_id = 1` (`SOF_RTNR_DATA`) and cites topology1 origin.

**Important symbols / configuration**
- Object key: `rtnr_data_config`.
- Byte blob also starts with `"SOF4"` (`0x53,0x4f,0x46,0x34`), with param-id byte set to `0x01` in header region.
- Shorter payload than `default_bytes.conf`, suggesting control/data separation between config and runtime data blocks.

**Dependencies**
- Same parser/format dependency on topology2 `Object.Base.data`.
- ABI coupling to RTNR parameter id 1 contract in IPC4 stack.
- Historical dependency on topology1 RTNR macro content.

**Integration role**
- Provides companion default payload for RTNR data channel distinct from config channel.
- Expected to be bound into topology artifacts and delivered via IPC to RTNR component initialization or runtime parameter programming.

**Risks**
- Binary blob is non-self-describing; intent of each field is not visible.
- Mismatch risk if `SOF_RTNR_DATA` schema changes independently from this file.
- Small blob may be mistaken as empty/no-op unless validated against expected RTNR behavior.

**Study notes**
- Cross-check id `1` handling in RTNR module code path to verify when this blob is applied.
- Compare with topology1 macro source to confirm no regression during IPC4 porting.
- Consider tooling to generate these blobs from named fields to improve maintainability.

