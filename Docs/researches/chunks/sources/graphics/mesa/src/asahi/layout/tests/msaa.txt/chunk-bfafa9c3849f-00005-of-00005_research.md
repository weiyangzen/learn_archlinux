## `sources/graphics/mesa/src/asahi/layout/tests/msaa.txt` (chunk `...00005-of-00005`)

### Purpose
This chunk is a dense expected-results table for Asahi/MSAA layout validation, focused on large texture extents and boundary values. It appears to encode reference outputs for `PIPE_FORMAT_R8G8B8A8_UNORM` across many dimension/sample combinations.

### Important symbols/configuration
- Repeated format symbol: `PIPE_FORMAT_R8G8B8A8_UNORM`.
- Tuple shape is consistent and likely parameterized as:
  `format, dimA, dimB, dimC, dimD, samples, flag, hexA, hexB`
  (exact field names are not visible in this chunk).
- Strong boundary testing around powers of two and `+1` cases:
  `31/32/33`, `63/64/65`, …, `4095/4096/4097`.
- MSAA coverage in this slice is mainly `2x` and `4x`.
- Final hex fields scale predictably and often double with sample count, suggesting size/offset/extent-style layout outputs.

### Dependencies
- Gallium/Mesa format enum namespace (`PIPE_FORMAT_*`).
- A test harness/parser that reads this text and compares generated layout outputs against these constants.
- Asahi layout code under test (not shown here) must produce byte-exact matches.

### Integration role
This acts as a regression oracle for layout math in extreme-size and edge-alignment scenarios. It guards against subtle breakage in tiling/stride/address calculations when dimensions cross hardware-friendly boundaries.

### Risks
- High brittleness: many magic constants with no inline semantics.
- Easy to introduce silent mistakes when editing rows manually.
- Boundary-heavy values near large hex totals increase overflow/rounding risk in generator code.
- Without column labels in-file, maintenance and review accuracy are harder.

### Study notes
- Read this chunk as pattern families, not individual rows: each dimension triplet (`N-1, N, N+1`) is tested across the same MSAA variants.
- Confirm monotonicity and doubling behavior in trailing hex values when moving `2x -> 4x`.
- Cross-reference earlier chunks or generator code to map exact column meanings before modifying expectations.
