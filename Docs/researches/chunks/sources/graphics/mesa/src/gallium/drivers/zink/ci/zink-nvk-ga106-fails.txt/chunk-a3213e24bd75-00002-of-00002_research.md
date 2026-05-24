### CHUNK Notes — `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-nvk-ga106-fails.txt` (chunk-a3213e24bd75-00002-of-00002)

- **Purpose**
  - This chunk is a failure-list segment for CI on `zink` + `nvk` (GA106), recording test cases that currently fail.
  - Entries are machine-readable tuples like: `<test-id>,Fail`.

- **Important symbols / configuration patterns**
  - Test ID namespace pattern: `program@execute@<op-group>@<case-id>@<human label>,Fail`.
  - Dominant op groups in this chunk:
    - `vload` / `vloada_half` / `vload_half`
    - `vstore` / `vstore_half` / `vstorea_half`
  - Address spaces covered: `constant`, `global`, `local`, `private`.
  - Data types covered broadly: `char/uchar`, `short/ushort`, `int/uint`, `long/ulong`, `half`, `float`.
  - Vector widths repeatedly affected: scalar (some cases), `2`, `3`, `4`, `8`, `16`.
  - Variants include both base and `offset` forms, suggesting pointer/indexing-path failures are tracked separately.

- **Dependencies and context visible from chunk**
  - Depends on upstream test naming conventions (likely OpenCL/vector builtin conformance-style cases).
  - Depends on CI tooling that consumes this text list as known-fail expectations for this GPU/driver stack.
  - No executable logic is present here; this is data/configuration for test result handling.

- **Integration role**
  - Acts as a suppression/expectation artifact so CI can distinguish known regressions from new failures on GA106.
  - The breadth of entries suggests this file gates many vector memory builtins across multiple address spaces and type families.

- **Risks**
  - High masking risk: broad wildcard-like coverage by enumeration can hide newly introduced regressions in already-listed categories.
  - Maintenance risk: large manual lists are error-prone (duplicates/stale entries/hard-to-spot removals).
  - Signal quality risk: if underlying fixes land but list is not pruned, CI may underreport real progress.

- **Study notes**
  - Group failures by `(operation, address space, type, vector width, offset)` to find minimal failing dimensions.
  - Prioritize root-cause analysis around shared lowering paths for vector load/store and half conversions (`*_half`, `*a_half`).
  - Track whether failures are symmetric (`global/local/private`) or space-specific to isolate memory model vs type-conversion issues.

