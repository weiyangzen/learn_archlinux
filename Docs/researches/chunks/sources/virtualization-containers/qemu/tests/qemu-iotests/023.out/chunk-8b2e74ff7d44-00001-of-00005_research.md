## `sources/virtualization-containers/qemu/tests/qemu-iotests/023.out` (chunk `chunk-8b2e74ff7d44-00001-of-00005`)

### Purpose
- Golden/expected log for qemu-iotests case `023`, used as a regression oracle.
- Verifies data correctness across repeated write/read passes, post-compression reads, and boundary/offset edge cases.

### Important symbols and configuration observed
- Image setup: `cluster size: 1024`, image size `8589934592` (8 GiB), format token `IMGFMT`.
- Determinism placeholders: `X ops`, `XX:XX:XX.X`, `XXX YYY/sec` indicate filtered performance fields.
- Validation markers: repeated `No errors were found on the image.` after major phases.
- Major test phases visible in this chunk:
  - Empty image writes/reads at offset `0`.
  - Same workloads at offset `4294967296` (4 GiB boundary).
  - `Compressing image` then `Testing compressed image`.
  - Odd-offset coverage (`offset 512` and `offset 4294967808` = 4 GiB + 512).
- Pattern groups:
  - Aligned runs: `0, 73, 144, 216, 33, 253`.
  - Odd-offset runs: incremented set `1, 74, 145, 217, 34, 253`.

### Dependencies (inferred from output format)
- qemu-iotests harness normalization/filtering.
- `qemu-img` (format/compress/check stages implied).
- `qemu-io`-style read/write command execution output.

### Integration role
- Acts as strict text baseline consumed by the iotests compare step.
- Guards against regressions in:
  - Cluster/offset mapping correctness.
  - Compression readback integrity.
  - Large-offset and misaligned I/O handling around 4 GiB.

### Risks and caveats
- Extremely large oracle file: easy to miss semantic deltas in review.
- Any unfiltered output format change can create noisy failures.
- This chunk is partial (1/5) and ends mid-stream; full-pass completion must be confirmed from later chunks.

### Study notes
- Focus on why this test stresses both aligned and +512 misaligned offsets at 0 and 4 GiB.
- Trace how pattern IDs map to expected byte contents in test `023` script for debugging future mismatches.
- If a failure appears, first classify by phase label (`empty`, `compressed`, `odd offsets`, `4 GiB region`) to narrow root cause quickly.
