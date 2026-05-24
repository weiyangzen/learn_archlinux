# Research: sources/graphics/mesa/src/nouveau/ci/nvk-ad106-fails.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/nouveau/ci/nvk-ad106-fails.txt`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/nouveau/ci/nvk-ad106-fails.txt/chunk-72e755983afa-00001-of-00002_research.md` |
| 2 | 262144-414609 | `Docs/researches/chunks/sources/graphics/mesa/src/nouveau/ci/nvk-ad106-fails.txt/chunk-72e755983afa-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-72e755983afa-00001-of-00002`

## `sources/graphics/mesa/src/nouveau/ci/nvk-ad106-fails.txt` (chunk `00001/00002`)

### Purpose
Maintains a known-failures list for NVK on AD106 in Vulkan CTS runs, especially around a CTS uprev (`1.4.4.2 -> 1.4.5.3`) and newly observed regressions.

### Important Symbols / Configuration
- Comment headers segment failure epochs:
  - `# New failures with VK CTS 1.4.4.0`
  - `# VKCTS 1.4.4.2 -> 1.4.5.3 uprev`
- Entry format is CSV-like: `<dEQP test path>,<result>`
  - Results seen: `Crash`, `Fail`.
- High-volume prefixes in this chunk:
  - `dEQP-VK.spirv_assembly...cooperative_matrix...` (crashes)
  - `dEQP-VK.image.swapchain_mutable...` (many fails across format pairs/usages)
  - `dEQP-VK.wsi.direct...` and `...maintenance1...` (massive matrix of present mode / scaling / transform / alpha cases)

### Dependencies
- Vulkan CTS/dEQP test naming and versioning.
- NVK + Nouveau CI pipeline for AD106.
- Whatever CI parser consumes this list likely depends on exact line structure and status tokens.

### Integration Role
Acts as CI expectation metadata: captures known failing CTS cases so regression tracking can distinguish “known broken” from newly introduced failures during driver validation and CTS version bumps.

### Risks
- Large, repetitive fail matrix can hide signal (new regressions masked by broad expected-fail coverage).
- `Crash` vs `Fail` severity is mixed in one list; crash triage may be deprioritized if not separately tracked.
- File is brittle to formatting/parser assumptions.
- This chunk is partial and ends mid-entry (`...fifo_lates`), so conclusions are incomplete until chunk 2 is reviewed.

### Study Notes
- First triage split should be by top-level prefix (`spirv_assembly`, `swapchain_mutable`, `wsi.direct`) to map failures to likely subsystems.
- The dominant failure surface here is WSI direct + maintenance1 scaling/present behavior; investigate feature support/behavioral mismatches before per-case debugging.
- Diff this file against previous CTS baseline to isolate truly new failures vs inherited expected fails.

### Chunk 2: `chunk-72e755983afa-00002-of-00002`

### `sources/graphics/mesa/src/nouveau/ci/nvk-ad106-fails.txt` (chunk `00002/00002`)
- **Purpose**: This chunk is a large **known-fail manifest** for Vulkan CTS (`dEQP-VK`) on Nouveau `nvk` for AD106, listing test IDs with `,Fail`.
- **Observed structure / symbols**:
  - Line format is effectively `test_path,status` (status here is always `Fail`).
  - Test namespace is dominated by `dEQP-VK.wsi.direct.*` (Window System Integration, direct path).
  - Chunk begins mid-record (first line is truncated), confirming this is a partial byte-slice view.
- **Key configuration dimensions encoded in test names**:
  - Present modes: `fifo`, `fifo_relaxed`, `fifo_latest_ready`, `immediate`, `mailbox`.
  - Scaling modes and placement matrices: `aspect_stretch`, `one_to_one`, `stretch` with `center/min/max` combinations.
  - Timing sources/domains: `clock_monotonic_raw`, `clock_monotonic`, `device`, `present_stage_local`, `query_performance_counter`, `swapchain_local`.
  - Behavior flags: `allow_out_of_order_results`, `disallow_out_of_order_results`, `allow_partial_results`, `disallow_partial_results`.
- **Major failure clusters in this chunk**:
  - `maintenance1.scaling.resize_window.*` appears broadly failed across almost full mode/placement matrix.
  - `present_id_wait.*` and `present_timing.*` are extensively failed (absolute/relative scheduling plus query paths).
  - `shared_presentable_image.*` transformation/composite-alpha variants all fail.
  - Core `surface.*` queries and `swapchain.*` lifecycle/create/render/private_data/simulate_oom tests fail.
- **Dependencies implied by naming**:
  - Vulkan CTS (`dEQP-VK`) and WSI-related Vulkan capabilities/extensions (implied by suites like `present_id_wait`, `present_timing`, `maintenance1`).
- **Integration role**:
  - Used by CI to track/waive expected failures for this GPU/driver target so pipeline signal focuses on unexpected deltas.
- **Risks**:
  - Extremely broad WSI failure coverage can hide real regressions in present/swapchain paths.
  - If stale, this list may preserve already-fixed failures or normalize newly introduced ones.
  - Matrix-style entries are high-maintenance and prone to drift as CTS naming evolves.
- **Study notes**:
  - Treat this as a **capability-gap map** for direct WSI on AD106/NVK.
  - Prioritize triage by collapsing failures by prefix (`surface`, `swapchain`, `present_timing`, `present_id_wait`) before per-case debugging.
  - Because this is chunked input, confirm earlier file sections for header/comments/format conventions before automation changes.
