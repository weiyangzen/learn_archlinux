## `sources/virtualization-containers/qemu/tests/qemu-iotests/014.out` (chunk `00010/00012`)

### Purpose
This chunk is part of a **golden expected-output log** for iotest `014`, capturing a long sequence of block I/O operations and sanitized performance lines. It is used for output-diff regression checks, not as executable logic.

### Important symbols / configuration visible in chunk
- Section markers: `=== IO: pattern 0`, `pattern 2`, `pattern 4`, `pattern 244`.
- Operation records:
  - `read <n>/<n> bytes at offset <off>`
  - `wrote <n>/<n> bytes at offset <off>`
- Sanitized perf suffix: `X ops; XX:XX:XX.X (XXX YYY/sec and XXX ops/sec)` (placeholder-normalized).
- Observed sizes/patterns in this slice:
  - Dense sequential `4 KiB` at low offsets (e.g., starting at `0`, stepping by `4096`).
  - Dense/semi-dense `2 KiB` ranges (many offsets stepping by `4096` in this chunked transcript).
  - `8 KiB` runs in `pattern 4` with larger stride.
  - Sparse `12 KiB` operations in `pattern 244` at large offsets.

### Dependencies
- Depends on qemu-iotests harness behavior and the command sequence defined elsewhere (likely test `014` script).
- Depends on output-normalization filters that replace timing/throughput with placeholders, keeping expected output stable across environments.

### Integration role
- Acts as a **fixture/baseline** for CI/local `qemu-iotests` comparisons.
- Validates ordering, sizes, and offsets across multiple IO “patterns” and both read/write phases.

### Risks / fragility
- Very large textual baseline: high maintenance cost and noisy diffs.
- Brittle to harmless formatting changes in `qemu-io` output.
- Placeholder sanitization intentionally drops real performance signal, so perf regressions are not detectable here.
- As this is a partial chunk, setup/teardown context and exact assertions are not visible.

### Study notes
- Treat this file as deterministic transcript data.
- When debugging failures, focus on:
  1. `pattern` boundary transitions,
  2. byte-count/offset progression,
  3. read/write phase symmetry for the same regions.
- Cross-reference with the corresponding `014` test script to map each `pattern N` to its generator rule; this chunk alone does not define those rules.
