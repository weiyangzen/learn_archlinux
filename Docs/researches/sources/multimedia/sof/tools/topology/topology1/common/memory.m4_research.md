# Research: sources/multimedia/sof/tools/topology/topology1/common/memory.m4

Source group: `group-026178-8f7339094c09`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/tools/topology/topology1/common/abi.m4`

**Purpose**
- Declares a reusable `ABI_INFO(name, major, minor, patch)` macro that emits ABI metadata sections into topology output.
- Instantiates it once as `ABI_INFO(sof_manifest, SOF_ABI_MAJOR, SOF_ABI_MINOR, SOF_ABI_PATCH)`.

**Important symbols / configuration**
- `include(\`abi.h')`: pulls ABI version macros from a header-like m4 include.
- `SectionData."SOF_ABI"` with `bytes "$2,$3,$4"`: encodes major/minor/patch triplet.
- `SectionManifest.STR($1)` with `data [ SOF_ABI ]`: links manifest name to the ABI data blob.

**Dependencies**
- Requires `abi.h` to define `SOF_ABI_MAJOR`, `SOF_ABI_MINOR`, `SOF_ABI_PATCH`.
- Depends on topology generator syntax for `SectionData` / `SectionManifest`.

**Integration role**
- Centralizes ABI stamping so generated topologies carry a firmware-readable ABI marker.
- Likely consumed during topology/firmware compatibility checks.

**Risks**
- ABI macro mismatch vs firmware expectations can break load/parse compatibility.
- Byte formatting is string-based; malformed macro values would silently generate bad metadata.

**Study notes**
- Verify where `SOF_ABI` section is validated in SOF firmware/tooling.
- Check if other manifests override or add ABI sections to avoid duplication/conflicts.

---

## `sources/multimedia/sof/tools/topology/topology1/common/memory.m4`

**Purpose**
- Defines memory capability bit flags used to build capability masks for buffers/memory allocations sent to SOF firmware.

**Important symbols / configuration**
- Capability constants:
  - `MEM_CAP_RAM`, `MEM_CAP_ROM`, `MEM_CAP_EXT`, `MEM_CAP_LP`, `MEM_CAP_HP`, `MEM_CAP_DMA`, `MEM_CAP_CACHE`
- Values are computed with `eval(1 << n)` (bitmask positions 0..6).
- Commented contract: **must match `SOF_MEM_CAPS_*` in `ipc.h`**.

**Dependencies**
- m4 `eval` support for bit-shift evaluation.
- Tight coupling to firmware IPC header definitions (`ipc.h`).

**Integration role**
- Shared constants for topology fragments/macros that request specific memory types/performance traits.
- Ensures topology-authored memory requests map to IPC-level capability bits.

**Risks**
- Any bit position drift from `ipc.h` causes incorrect memory-class requests at runtime.
- Adding new caps requires coordinated updates across both topology macros and IPC definitions.

**Study notes**
- Cross-check exact enum/define ordering in `ipc.h`.
- Trace where these macros are ORed in topology component/buffer definitions.

---

## `sources/multimedia/sof/tools/topology/topology1/common/tlv.m4`

**Purpose**
- Provides reusable TLV scale presets for control volume ranges.

**Important symbols / configuration**
- `SectionTLV."vtlv_m64s2"`:
  - `min "-6400"`, `step "200"`, `mute "1"` (comment: “-64dB step 2dB”).
- `SectionTLV."vtlv_m50s1"`:
  - `min "-5000"`, `step "100"`, `mute "1"` (comment: “-50dB step 1dB”).

**Dependencies**
- Topology parser support for `SectionTLV`/`scale`.
- Referenced by controls elsewhere via TLV section name (`vtlv_m64s2`, `vtlv_m50s1`).

**Integration role**
- Standardizes control scaling across multiple widgets/components.
- Reduces duplication and keeps gain-law presets consistent.

**Risks**
- Incorrect TLV reference names in other files will break intended control scaling.
- Scale units/semantics must match consumer expectations; wrong min/step can produce bad UX or unsafe gain behavior.

**Study notes**
- Find call sites of `vtlv_m64s2` and `vtlv_m50s1` to map which controls use each curve.
- Confirm whether additional presets exist in other topology generations (`topology2`, platform-specific files).

