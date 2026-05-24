### `sources/graphics/mesa/src/intel/perf/oa-bdw.xml` (chunk `8b61c12e590b-00004-of-00004`)

- **Purpose**
  - This tail chunk defines final OA metric counters and the hardware register programming blocks (`NOA` and `OA`) for a Broadwell (`bdw`) metric set, then closes `<set>` and `<metrics>`.
  - It captures shader-thread dispatch counts and a stencil-cache stall percentage derived from core clocks.

- **Important symbols / configuration**
  - Counter (partially shown): geometry shader thread dispatch count (`equation="A 5 READ"`, `units="threads"`).
  - `PsThreads` / `ps_threads`: fragment shader thread dispatch count (`A 6 READ`).
  - `CsThreads` / `cs_threads`: compute shader thread dispatch count (`A 4 READ`).
  - `StcPMAStall` / `stc_pma_stall`: stall percentage formula `B 0 READ * 100 / $GpuCoreClocks`, gated by `availability="$SliceMask 1 AND"`.
  - MDAPI metadata present on each counter (`mdapi_group`, `mdapi_usage_flags`, `mdapi_hw_unit_type`) for external tooling classification.
  - `register_config type="NOA"`: long sequence of writes to `0x00009888` bracketed by mode-like writes to `0x00009840` (`0xA0` then `0x80`).
  - `register_config type="OA"`: OA mux/flex configuration writes to `0x2740`, `0x2710`, `0x2714`, `0x2720`, `0x2724`, `0x2770`, `0x2774`.

- **Dependencies**
  - Relies on Intel OA equation interpreter semantics (`READ`, `UMUL`, `FDIV`, symbolic vars like `$GpuCoreClocks`, `$SliceMask`).
  - Depends on BDW-specific counter routing and register map correctness.
  - Coupled to MDAPI consumers via symbol/group/usage metadata fields.

- **Integration role**
  - Acts as declarative input for Mesa Intel perf metric generation/runtime programming.
  - Enables runtime to program OA/NOA registers and decode OA report fields (`A*`, `B*`) into user-facing metrics.

- **Risks**
  - Register literals are hardware-generation specific; reuse on wrong platform can produce invalid metrics or undefined behavior.
  - Derived percent metric quality depends on correct clock normalization and availability gating.
  - Truncated visibility of the first counter in this chunk means name-level validation should be cross-checked in earlier bytes.

- **Study notes**
  - Verify how `A 4/5/6` and `B 0` map to OA report slots in BDW docs/codegen.
  - Trace where `availability` expressions are evaluated in Mesa Intel perf pipeline.
  - Compare this set’s OA/NOA programming pattern with adjacent sets to identify reusable programming templates vs set-specific routing.
