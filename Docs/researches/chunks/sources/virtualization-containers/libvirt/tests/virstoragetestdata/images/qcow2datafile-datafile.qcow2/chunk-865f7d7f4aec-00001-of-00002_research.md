## CHUNK: `sources/virtualization-containers/libvirt/tests/virstoragetestdata/images/qcow2datafile-datafile.qcow2` (bytes `0-262144`)

- **Purpose**
  - Binary test fixture for libvirt storage tests, specifically a QCOW2 image variant that references an **external data file** instead of embedding all payload data.

- **Important symbols / configuration seen in chunk**
  - QCOW2 magic appears at start (`QFI...`) and indicates a QCOW2 container.
  - Version marker is present and appears to be v3-format metadata.
  - Human-readable feature/extension strings include: `dirty bit`, `corrupt bit`, `external data file`, `compression type`, `extended L2 entries`, `lazy refcounts`, `bitmaps`, `raw external data`.
  - A referenced filename string is present: `datafile.qcow2`.
  - Large stretches of zero bytes suggest this chunk is mostly metadata/sparse region, not guest payload blocks.

- **Dependencies**
  - QCOW2 parsing/validation behavior in QEMU tooling and block format logic.
  - Libvirt storage test code that consumes this fixture.
  - Companion external data file (`datafile.qcow2`) for complete semantics.

- **Integration role in repo/tests**
  - Serves as deterministic input under `virstoragetestdata/images/` for tests that must verify libvirt behavior around QCOW2 feature flags and external-data-file layouts.

- **Risks / fragility**
  - Manual hex edits can silently corrupt structural offsets/feature tables.
  - If companion external file is missing/mismatched, tests may fail for environment reasons rather than logic regressions.
  - Behavior can vary by QEMU/libvirt feature support level (especially extended features/bitmaps/external data modes).

- **Study notes**
  - Treat this as a fixture, not a source artifact to refactor.
  - Best inspection path is metadata tools (`qemu-img info --output=json`, header dump tools) plus corresponding libvirt tests that load this exact filename.
  - Because this is only chunk `0-262144`, full-file conclusions (actual virtual size, full table layout, payload integrity) require whole-file inspection.
