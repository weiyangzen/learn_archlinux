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
