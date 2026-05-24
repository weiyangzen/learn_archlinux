# Research: sources/gaming/vkd3d-proton/tests/shaders/workgraph/headers/two_level_thread_node_array.h

Source group: `group-018412-b83651c9ba6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/vkd3d-proton/tests/shaders/workgraph/headers/two_level_empty_node.h`
- **Purpose:** Embeds a precompiled DXIL work-graph shader fixture (`two_level_empty_node_code_dxil`) for tests of a two-level graph where node behavior is likely minimal/empty (inferred from filename).
- **Important symbols/config:** `two_level_empty_node_code_dxil` (raw DXBC/DXIL bytes), `two_level_empty_node_dxil` (`D3D12_SHADER_BYTECODE` wrapper), and `UNUSED_ARRAY_ATTR` (`__attribute__((unused))` on GCC only).
- **Notable embedded metadata:** DXBC container chunks (`SFI0`, `VERS`, `RDAT`, `HASH`, `DXIL`) are visible; strings include `EntryNode`, `RWBuf`, `A..H`, `C0/C1 ... H0/H1`, suggesting a multi-node topology encoded in RDAT.
- **Dependencies:** Requires `BYTE` and `D3D12_SHADER_BYTECODE` definitions from the D3D12/Windows headers used by the test harness.
- **Integration role:** Acts as a static shader artifact consumed by workgraph tests so they can create/validate pipelines without runtime HLSL compilation.
- **Risks/study notes:** Binary blob is opaque and hard to review; any regeneration can change metadata/hash and behavior subtly. For deeper study, disassemble and inspect RDAT/DXIL to map node IDs and launch types.

## `sources/gaming/vkd3d-proton/tests/shaders/workgraph/headers/two_level_thread.h`
- **Purpose:** Precompiled DXIL fixture for a two-level thread-launch workgraph scenario (`two_level_thread_code_dxil`), likely exercising thread node execution and resource writes.
- **Important symbols/config:** `two_level_thread_code_dxil`, `two_level_thread_dxil`, and the same `UNUSED_ARRAY_ATTR` portability macro pattern.
- **Notable embedded metadata:** Readable strings include `RWBuf0`, `RWBuf1`, `EntryNode`, `Thread0`, `Thread1`; this strongly indicates two UAV-like buffers and at least two thread nodes in the graph.
- **Dependencies:** Same D3D12 type dependencies as above; compiled artifact appears tied to a specific DXC toolchain/version encoded in `VERS`.
- **Integration role:** Provides a deterministic binary for workgraph thread-node tests in vkd3d-proton’s shader test suite.
- **Risks/study notes:** No source-level intent in this header itself; correctness relies on external generation pipeline. If test failures appear after toolchain updates, compare regenerated DXIL/RDAT and hashes before changing runtime code.

## `sources/gaming/vkd3d-proton/tests/shaders/workgraph/headers/two_level_thread_node_array.h`
- **Purpose:** Precompiled DXIL fixture for a two-level thread graph variant with node-array behavior (inferred from filename and metadata layout).
- **Important symbols/config:** `two_level_thread_node_array_code_dxil`, `two_level_thread_node_array_dxil`, and `UNUSED_ARRAY_ATTR`.
- **Notable embedded metadata:** Strings include `RWBuf0`, `RWBuf1`, `EntryNode`, `Thread0`, `Thread1`, plus `T`, indicating an additional named node/record entity versus the plain thread variant.
- **Dependencies:** Same D3D12/Windows type requirements; blob format is DXBC container with `RDAT/HASH/DXIL`.
- **Integration role:** Complements `two_level_thread.h` by covering array-style node routing/indexing semantics in workgraph tests.
- **Risks/study notes:** High maintenance cost of embedded binaries; semantic differences from `two_level_thread.h` are not obvious without disassembly. Recommended study path is side-by-side RDAT dump/diff of this file vs `two_level_thread.h` to isolate node-array-specific metadata.

