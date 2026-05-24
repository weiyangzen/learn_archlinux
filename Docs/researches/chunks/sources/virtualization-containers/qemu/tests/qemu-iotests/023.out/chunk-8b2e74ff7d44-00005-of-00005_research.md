## `sources/virtualization-containers/qemu/tests/qemu-iotests/023.out` (chunk `00005/00005`)

**Purpose**
- This chunk is the tail of a golden-output file for iotest `023`, capturing expected I/O trace text for compression-related image validation.
- It verifies correctness after image compression across normal and edge offsets, then repeats with a second fresh image and more complex cluster layouts.

**Important symbols / configuration visible in chunk**
- Boundary offsets: `0` and `4294967296` (`2^32`, 4 GiB) are explicit test anchors.
- Odd-offset mode: `With offset 512` and `With offset 4294967808` (`4 GiB + 512`) exercises unaligned I/O.
- Image size marker: `size=8589934592` (8 GiB).
- Pattern markers: `pattern 0/1/32/33/64/65/165` indicate distinct deterministic data payloads.
- Compression phases: `Compressing image`, `Testing compressed image`, `Clusters to be compressed [1..3]`, `Used clusters [1..3]`, `Read zeros`.
- Success sentinel: repeated `No errors were found on the image.` and final `*** done`.
- Performance placeholders (`X ops`, `XX:XX:XX.X`) indicate normalized/non-literal timing fields in expected output.

**Dependencies (inferred from output shape)**
- QEMU iotest harness + expected `.out` comparison.
- `qemu-io` style read/write traces and `qemu-img` style formatting/compression behavior.
- `IMGFMT` variable-dependent backend behavior.

**Integration role**
- Serves as a regression oracle: CI/test runner diffs runtime output against this file to catch behavior changes in compression, sparse/zero handling, and large-offset arithmetic.

**Risks**
- Highly brittle to textual formatting or offset-sequencing changes.
- Large expected-output files are hard to review and prone to accidental drift.
- Any backend change in cluster allocation/compression policy can cause false-positive failures even if user-visible correctness is intact.

**Study notes**
- Focus on transition points: pre/post compression, aligned vs unaligned offsets, and 4 GiB boundary crossings.
- The repeated write→read cycles with matching pattern IDs are the core correctness check; “Read zeros” blocks validate preserved sparse zero regions.
