## CHUNK Notes — `sources/virtualization-containers/libvirt/tests/virstoragetestdata/images/qcow2_qcow2-qcow2_qcow2-auto.qcow2` (bytes 0–262144)

### Purpose
Binary qcow2 **test fixture** for libvirt storage tests (`virstoragetestdata/images`).  
This chunk covers the qcow2 header, header extensions, backing-file name area, and early metadata clusters.

### Important symbols / configuration observed
- `magic`: `QFI\xfb` (`0x514649fb`) => qcow2 format.
- `version`: `3`.
- `cluster_bits`: `0x10` => 64 KiB cluster size.
- `virtual size`: `0x400` (1024 bytes) => deliberately tiny image for metadata-focused tests.
- `backing_file_offset`: `0x230`, `backing_file_size`: `0x16` (22 bytes).
- Backing filename at `0x230`: `qcow2_qcow2-auto.qcow2`.
- `l1_size`: `1`, `l1_table_offset`: `0x30000`.
- `refcount_table_offset`: `0x10000`, `refcount_table_clusters`: `1`.
- Snapshot fields: `nb_snapshots=0`, `snapshots_offset=0`.
- Feature bitfields (v3 header):
  - `incompatible_features = 1`
  - `compatible_features = 0`
  - `autoclear_features = 1`
  - `refcount_order = 4`
  - `header_length = 0x70`
- Header extensions observed:
  - `0x6803f857` (feature-name table), length `0x180`, with entries including:
    - `dirty bit`, `corrupt bit`, `external data file`, `compression type`, `extended L2 entries`, `lazy refcounts`, `bitmaps`, `raw external data`.
  - `0x23852875` (bitmaps extension), length `0x18`.
  - End marker `0x00000000`.

### Dependencies
- Depends on qcow2-capable tooling/consumers (QEMU block layer semantics).
- Depends on the named backing file `qcow2_qcow2-auto.qcow2` being resolvable in the test environment for backing-chain operations.

### Integration role in repository
- Serves as deterministic input for libvirt storage parsing/inspection logic (header decode, feature handling, backing-chain handling, and bitmap-extension awareness).
- Filename pattern and embedded backing name indicate it is part of a **multi-image qcow2 test set**, likely validating format auto-detection / backing metadata behavior.

### Risks / edge cases
- Binary fixture: accidental edits can silently invalidate multiple tests.
- Relative backing filename makes tests sensitive to working directory/layout assumptions.
- Feature bits/extensions (especially incompatible/bitmap-related) may trigger behavior differences across older/newer qcow2 implementations.

### Study notes
- For this chunk, analysis is reliable only for header + extension metadata; guest data content is not meaningful here.
- If deeper semantics are needed, inspect sibling images in the same directory and the corresponding libvirt test cases that open this fixture.
- `qemu-img` is unavailable in this environment, so interpretation is based on raw byte decoding only.
