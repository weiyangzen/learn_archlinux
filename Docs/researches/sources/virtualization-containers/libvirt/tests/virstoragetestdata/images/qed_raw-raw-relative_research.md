# Research: sources/virtualization-containers/libvirt/tests/virstoragetestdata/images/qed_raw-raw-relative

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/virstoragetestdata/images/qed_raw-raw-relative`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/virstoragetestdata/images/qed_raw-raw-relative/chunk-275b45680243-00001-of-00002_research.md` |
| 2 | 262144-327680 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/virstoragetestdata/images/qed_raw-raw-relative/chunk-275b45680243-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-275b45680243-00001-of-00002`

## CHUNK: `sources/virtualization-containers/libvirt/tests/virstoragetestdata/images/qed_raw-raw-relative` (bytes `0-262144`)
- **Purpose**
  - Binary test fixture for libvirt storage-chain probing of a QED image with a **relative raw backing file** (`raw`).

- **Important symbols/configuration (from visible header bytes)**
  - `magic`: `QED\0`
  - `cluster_size`: `0x00010000` (`65536`)
  - `table_size`: `4`
  - `header_size`: `1` cluster
  - `features`: `5` (consistent with “has backing file” + “backing format no-probe/raw” behavior)
  - `l1_table_offset`: `65536`
  - `image_size`: `1024` bytes
  - `backing_filename_offset`: `64`
  - `backing_filename_size`: `3`
  - backing filename at `0x40`: `"raw"`

- **Dependencies**
  - Consumed by libvirt storage format probing/tests in [virstoragetest.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virstoragetest.c:537).
  - Expected outputs encoded in:
    - [qed-qed_raw](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virstoragetestdata/out/qed-qed_raw)
    - [qed-auto_raw](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virstoragetestdata/out/qed-auto_raw)

- **Integration role**
  - `VIR_STORAGE_FILE_QED` path: parsed as QED, resolves backing `raw`, capacity `1024`.
  - `VIR_STORAGE_FILE_AUTO` path: treated as raw top-level (no backing chain resolution expected).

- **Risks**
  - Binary fixture is opaque; easy to break intent if regenerated with different endianness/feature bits.
  - Relative backing path behavior depends on resolver semantics and test cwd assumptions.

- **Study notes**
  - This chunk includes all meaningful non-zero metadata; content after header is zero-filled in the observed region.

### Chunk 2: `chunk-275b45680243-00002-of-00002`

## CHUNK Notes: `sources/virtualization-containers/libvirt/tests/virstoragetestdata/images/qed_raw-raw-relative` (bytes `262144-327680`)

- **Observed content**
  - This chunk is entirely `0x00` bytes (NUL-filled), with no readable strings, headers, or structured records visible in this range.

- **Purpose (inferred from path + content)**
  - Likely part of a **binary test fixture disk image** used by libvirt storage tests.
  - The all-zero region probably models unused/zeroed guest sectors or padding within a QED/raw-related test case (`qed_raw-raw-relative`).

- **Important symbols/configuration**
  - No symbols, constants, or config keys are present in this chunk.
  - The only concrete technical signal here is positional: this is the file tail segment (`262144-327680`), entirely zeroed.

- **Dependencies**
  - Directly consumed by libvirt test code that reads fixture images under `tests/virstoragetestdata/images/`.
  - Behavior depends on binary-safe file I/O and format readers in the test harness; this chunk itself has no executable logic.

- **Integration role**
  - Acts as static input data for storage/backing-chain/format handling tests.
  - Zeroed regions are typically important for validating extent mapping, allocation detection, or read semantics.

- **Risks**
  - Accidental text-mode edits, newline conversion, truncation, or regeneration can silently break tests.
  - If fixture assumptions include exact size/content, any byte-level drift in this region can cause regressions that are hard to diagnose.

- **Study notes**
  - To fully understand this fixture, inspect:
    1. The file header/initial chunks (where metadata would reside).
    2. The specific test cases referencing `qed_raw-raw-relative`.
    3. Any expected checksums/sizes in test assertions.
  - From this chunk alone, only “large zero-filled binary region” is defensible.
