# Research: sources/graphics/mesa/src/freedreno/registers/adreno/adreno_pm4.xml

Source group: `group-020945-7e9dc141d57c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/freedreno/registers/adreno/adreno_pm4.xml`

**Purpose**
- Canonical PM4 command database for Adreno in Freedreno: packet IDs, event codes, draw/dispatch payload layouts, and chip-generation variants (`A2XX` through `A8XX`).
- Serves both decoding and codegen (C defines/pack structs) for command stream handling.

**Important symbols/configuration**
- Core enums: `vgt_event_type`, `adreno_pm4_packet_type`, `adreno_pm4_type3_packets`.
- Packet domains define binary payload schemas for most CP operations: draw (`CP_DRAW_*`), state load (`CP_LOAD_STATE*`), sync/wait (`CP_WAIT_*`, `CP_COND_*`), memory/register ops, compute, marker/preemption/context-switch, and A7+ concurrency/resource control.
- Heavy use of `varset="chip"`, `variants="..."`, `stripe`, and `addvariant="yes"` to model generation-specific opcode reuse and payload shape differences.
- Explicit 32-bit vs 64-bit address evolution across generations is encoded in separate stripes/regs.

**Dependencies**
- Imports: `freedreno_copyright.xml`, `adreno/adreno_common.xml`.
- Schema-driven XML (`rules-fd.xsd`) consumed by the register-header generator.

**Integration role**
- Feeds Meson custom targets that generate `adreno_pm4.xml.h` and `adreno-pm4-pack.xml.h`, plus compressed XML for decode tools.
- Acts as the shared truth for driver-side packing and tooling-side decoding.

**Risks**
- Opcode/event numeric reuse across generations can silently misdecode/mispack if `variants` are wrong.
- Many fields are marked uncertain (`TODO`, “not sure”, `UNK*`), so semantic drift is possible.
- Complex conditional payload layouts (`stripe` by mode/opcode) are easy to misuse.
- A7+/A8+ additions (resource table, thread control, timestamp/event write extensions) increase synchronization correctness risk.

**Study notes**
- Read in slices: `type3 packet enum` -> `CP_LOAD_STATE*` evolution -> draw packets -> wait/cond/predication -> A7+ concurrent binning/resource table.
- Focus on comments documenting firmware-observed behavior; they encode constraints not obvious from bitfields alone.

---

## FILE: `sources/graphics/mesa/src/freedreno/registers/adreno/meson.build`

**Purpose**
- Build orchestration for generating headers/Python defines/perfcounter headers from Adreno XML register databases.

**Important symbols/configuration**
- Source sets: `xml_reg_files`, `xml_files`, `perfcntr_files`, `adreno_pm4_xml`.
- PM4 outputs: `adreno_pm4.xml.h` (`c-defines`) and `adreno-pm4-pack.xml.h` (`c-pack-structs`).
- Loop-generated outputs for all XMLs (`c-defines`, optional `.xml.gz`) and perf counter JSON conversions (`perfcntrs` mode).
- Additional outputs: `a6xx-pack.xml.h`, per-XML `py-defines`.

**Dependencies**
- Tools/inputs: `gen_header_py`, `prog_python`, `prog_gzip`, `freedreno_schema`, `freedreno_copyright`, `rnn_src_path`.
- Most targets depend on `[xml_files, adreno_pm4_xml]` to keep generated artifacts consistent.

**Integration role**
- Appends generated artifacts to `freedreno_xml_header_files` / `freedreno_py_header_files` for broader Mesa build integration.
- Optional install path for decode-tool XML gzips controlled by `install_fd_decode_tools`.

**Risks**
- Broad `depend_files` coupling can trigger large rebuilds.
- `perfcntr_files` maps `a7xx/a8xx` JSON through `a6xx.xml`; intentional but easy to misread during maintenance.
- Adding/removing XML files requires synchronized updates across multiple lists.

**Study notes**
- Track each `custom_target` mode (`c-defines`, `c-pack-structs`, `perfcntrs`, `py-defines`) and its consumer.
- Verify install flag behavior separately from compile-time header generation.

---

## FILE: `sources/graphics/mesa/src/freedreno/registers/adreno/ocmem.xml`

**Purpose**
- Register description for the Adreno-related OCMEM block, including hardware profile, macro power/state control, and region/MPU registers.

**Important symbols/configuration**
- Domain: `OCMEM`.
- Enum: `ocmem_macro_state` (`PASSTHROUGH`, `PERI_ON`, `CORE_ON`, `CLK_OFF`).
- Key registers: `HW_VERSION`, `HW_PROFILE` (ports/macros/interleaving), `GEN_STATUS`, `PSGSC_STATUS`, `REGION_MODE_CTL`, `GFX_MPU_START`, `GFX_MPU_END`.
- `PSGSC` array models per-platform macro control width differences (commented lengths for different SoCs).

**Dependencies**
- Imports only `freedreno_copyright.xml`.
- Same schema/codegen pipeline as other register XML files via Meson loops.

**Integration role**
- Provides typed register constants/bitfields for tooling and generated headers, likely used when programming or debugging OCMEM behavior.

**Risks**
- Platform-dependent array length is documented in comments but fixed as `length="4"` in schema representation; consumer assumptions must stay aligned.
- Sparse semantic docs for status registers increase interpretation ambiguity.

**Study notes**
- Compare generated header output against SoC-specific usage sites to confirm `PSGSC` indexing assumptions.
- Treat `HW_PROFILE` fields as capability probes before using macro/region controls.

