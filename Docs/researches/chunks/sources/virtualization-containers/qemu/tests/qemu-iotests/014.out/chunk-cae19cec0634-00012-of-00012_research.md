## `sources/virtualization-containers/qemu/tests/qemu-iotests/014.out` (chunk `00012/00012`)

- **Purpose**: This tail chunk is expected-output data for an iotest, showing large sequential write/read verification runs and ending with `No errors were found on the image.` and `*** done`. It acts as a regression oracle, not executable logic.
- **Important symbols / structure**:
  - `=== IO: pattern <n>` marks workload phases (`0`, `2`, `4`, `244` in this chunk).
  - Repeated `wrote ... at offset ...` and `read ... at offset ...` lines record exact I/O size and offset sequences.
  - Performance fields are normalized placeholders (`X`, `XXX`, `XX:XX:XX.X`), indicating throughput/timing is intentionally de-emphasized for deterministic comparison.
- **Configuration signals visible here**:
  - Access spans offsets around and above `4294967296` (4 GiB boundary), stressing large-offset addressing.
  - Mixed block sizes appear (2 KiB, 4 KiB, 8 KiB, 12 KiB), implying multi-pattern alignment/extent coverage.
- **Dependencies**: Output format depends on the qemu-iotests harness and underlying I/O tool output conventions (phase markers, byte counts, offsets, completion footer).
- **Integration role**: This file chunk contributes to pass/fail by exact text matching in test 014; the final `No errors...` and `*** done` indicate successful end-state expected by CI.
- **Risks / fragility**:
  - Golden-output tests are sensitive to harmless formatting/output-order changes.
  - Large-volume repetitive logs can hide meaningful deltas during manual review.
  - Any change in pattern ordering, offset stepping, or wording can break comparison even if behavior is functionally equivalent.
- **Study notes**:
  - Focus on phase boundaries and offset progression, not placeholder perf numbers.
  - For debugging failures, first diff around `=== IO: pattern` transitions and final status/footer lines.

