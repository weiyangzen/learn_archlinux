# Research: sources/virtualization-containers/libvirt/tests/virstoragetestdata/out/qcow2-qcow2_qcow2-qcow2_qcow2-auto

Source group: `group-032262-9e4d9e757a48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virstoragetestdata/out/directory-dir`
- **Purpose:** Golden output for directory-based storage source parsing where input is explicitly directory-like.
- **Important fields:** `type:dir`, `format:dir`, `protocol:none`, `capacity:0`, no backing/data file.
- **Dependencies/Integration:** Depends on path canonicalization token `ABS_SRCDIR`; validates libvirt storage metadata extraction for plain directories.
- **Risks/Study notes:** `capacity:0` for directories is expected; test guards against accidental file-format inference.

### `sources/virtualization-containers/libvirt/tests/virstoragetestdata/out/directory-none`
- **Purpose:** Baseline expected output when format is unspecified/none but object resolves as directory.
- **Important fields:** Same terminal shape as `directory-dir` (`type:dir`, `format:dir`).
- **Dependencies/Integration:** Exercises auto-detection/defaulting logic in parser.
- **Risks/Study notes:** Confirms “none” input path does not degrade to `format:raw`.

### `sources/virtualization-containers/libvirt/tests/virstoragetestdata/out/directory-raw`
- **Purpose:** Edge case where requested/declared format conflicts with directory object.
- **Important fields:** `type:dir` with `format:raw`.
- **Dependencies/Integration:** Tests how format override is represented even for non-file storage.
- **Risks/Study notes:** Potential mismatch risk between `type` and `format`; downstream code must not assume `raw` implies regular file.

### `sources/virtualization-containers/libvirt/tests/virstoragetestdata/out/qcow2-auto_qcow2-qcow2_raw-raw`
- **Purpose:** Verifies auto-detection path yielding a raw file endpoint (`wrap`).
- **Important fields:** `type:file`, `format:raw`, no backing chain reported.
- **Dependencies/Integration:** Uses build-dir fixtures (`ABS_BUILDDIR`), likely generated artifacts.
- **Risks/Study notes:** Important to distinguish “auto resolved to raw” vs explicit raw declarations.

### `sources/virtualization-containers/libvirt/tests/virstoragetestdata/out/qcow2-auto_raw-raw-relative`
- **Purpose:** Auto-detection for a qcow2-named file that resolves to raw.
- **Important fields:** `path:...qcow2_raw-raw-relative.qcow2`, `format:raw`, no backing.
- **Dependencies/Integration:** Validates parser trusts content/metadata over filename suffix.
- **Risks/Study notes:** Guards against extension-based false positives.

### `sources/virtualization-containers/libvirt/tests/virstoragetestdata/out/qcow2-datafile`
- **Purpose:** Expected parse result for qcow2 image using an external data file.
- **Important fields:** top node `format:qcow2`, `dataFileRaw:raw`, `capacity:1024`; nested `dataFileStoreSource` points to `.../raw`.
- **Dependencies/Integration:** Covers qcow2 data-file feature mapping into libvirt storage source model.
- **Risks/Study notes:** Data-file link must persist separately from backing chain; easy regression area.

### `sources/virtualization-containers/libvirt/tests/virstoragetestdata/out/qcow2-protocol-backing-file`
- **Purpose:** qcow2 image with file-based raw backing.
- **Important fields:** top `backingStoreRaw: raw`, `backingStoreRawFormat: raw(1)`; child node resolves local file with `relPath:raw`.
- **Dependencies/Integration:** Tests two-level backing representation and relative path handling.
- **Risks/Study notes:** Ensure `relPath` is retained for rebasing/use in XML round-trips.

### `sources/virtualization-containers/libvirt/tests/virstoragetestdata/out/qcow2-protocol-backing-nbd`
- **Purpose:** qcow2 with network (NBD) backing reference.
- **Important fields:** top `backingStoreRaw: nbd+tcp://example.org:6000/blah`; child `type:network`, `protocol:nbd`, `hostname:example.org`, `path:blah`.
- **Dependencies/Integration:** Validates URI decomposition into protocol/host/path fields.
- **Risks/Study notes:** Network backing parsing is brittle (URI formats, ports, export names).

### `sources/virtualization-containers/libvirt/tests/virstoragetestdata/out/qcow2-qcow2_nbd-raw`
- **Purpose:** Similar NBD-backing case with different fixture naming/capacity.
- **Important fields:** top `format:qcow2`, child network raw node (`protocol:nbd`).
- **Dependencies/Integration:** Reinforces consistent behavior across fixture variants.
- **Risks/Study notes:** Capacity differences (`1024` vs `10485760`) suggest tests separate structural parse from size semantics.

### `sources/virtualization-containers/libvirt/tests/virstoragetestdata/out/qcow2-qcow2_qcow2-auto`
- **Purpose:** qcow2 backing chain where backing format is auto/unknown at declaration time.
- **Important fields:** top `backingStoreRaw: qcow2`, `backingStoreRawFormat:<null>(-1)`; child resolves as `format:qcow2`.
- **Dependencies/Integration:** Tests deferred format resolution along chain.
- **Risks/Study notes:** `-1` sentinel must not be treated as hard failure if child node resolves successfully.

### `sources/virtualization-containers/libvirt/tests/virstoragetestdata/out/qcow2-qcow2_qcow2-qcow2_qcow2-auto`
- **Purpose:** Three-layer qcow2→qcow2→qcow2 chain with mixed explicit/auto backing format metadata.
- **Important fields:** top has explicit `qcow2(14)`, middle has `<null>(-1)`, leaf has none.
- **Dependencies/Integration:** Exercises recursive chain parsing and `relPath` propagation across multiple hops.
- **Risks/Study notes:** Chain traversal depth bugs and incorrect format carry-over are likely regression points.

### `sources/virtualization-containers/libvirt/tests/virstoragetestdata/out/qcow2-qcow2_qcow2-qcow2_raw-auto`
- **Purpose:** Mixed chain qcow2 → qcow2(auto raw backing) → raw file.
- **Important fields:** top backing format explicit `qcow2(14)`; middle `backingStoreRaw: raw` with unknown format sentinel; leaf `format:raw`.
- **Dependencies/Integration:** Validates heterogeneous chain resolution.
- **Risks/Study notes:** Parser must reconcile explicit top-level hint with inferred lower-level raw target.

### `sources/virtualization-containers/libvirt/tests/virstoragetestdata/out/qcow2-qcow2_qcow2-qcow2_raw-raw`
- **Purpose:** Build-dir fixture for explicit qcow2→qcow2→raw chain with absolute paths.
- **Important fields:** all three nodes absolute `ABS_BUILDDIR` paths; explicit formats `qcow2(14)` then `raw(1)`.
- **Dependencies/Integration:** Tests non-relative backing references and generated test artifacts.
- **Risks/Study notes:** Absolute-path fixtures can hide relative-path bugs; should be paired with relative tests (which this suite does).

### `sources/virtualization-containers/libvirt/tests/virstoragetestdata/out/qcow2-qcow2_raw-raw-relative`
- **Purpose:** qcow2 with relative raw backing.
- **Important fields:** top `backingStoreRaw: raw`, `backingStoreRawFormat: raw(1)`; child has `relPath:raw`.
- **Dependencies/Integration:** Focuses on relative backing resolution in source tree fixtures.
- **Risks/Study notes:** Critical for migration/rebase scenarios where relative references must remain stable.

### `sources/virtualization-containers/libvirt/tests/virstoragetestdata/out/qcow2-symlinks`
- **Purpose:** Validates backing-chain resolution through symlinks and `..` path components.
- **Important fields:** top path points to `sub/link2`; chain includes normalized-but-not-collapsed paths like `sub/../sub/link1`; leaf raw via `../raw`.
- **Dependencies/Integration:** Ensures libvirt preserves/handles symlinked relative links correctly.
- **Risks/Study notes:** Path traversal and normalization order are security/correctness sensitive.

### `sources/virtualization-containers/libvirt/tests/virstoragetestdata/out/qcow2datafile-qcow2_qcow2-datafile`
- **Purpose:** Combined case: qcow2 backing another qcow2 that itself uses external data file.
- **Important fields:** top `backingStoreRaw:datafile.qcow2`, `dataFileRaw:raw`; both top and child include `dataFileStoreSource` to `.../raw`.
- **Dependencies/Integration:** Cross-validates backing-chain metadata and data-file metadata coexisting.
- **Risks/Study notes:** High-complexity fixture; useful for catching model serialization omissions.

### `sources/virtualization-containers/libvirt/tests/virstoragetestdata/out/qed-auto_raw`
- **Purpose:** Auto-detect case that resolves fixture to raw despite qed-like naming.
- **Important fields:** `format:raw`, no backing, zero capacity.
- **Dependencies/Integration:** Validates format auto-detection behavior for QED-related fixtures.
- **Risks/Study notes:** Prevents accidental QED assumption from filename.

### `sources/virtualization-containers/libvirt/tests/virstoragetestdata/out/qed-qed_raw`
- **Purpose:** Explicit QED image with raw backing.
- **Important fields:** top `format:qed`, `backingStoreRaw:raw`, `backingStoreRawFormat:raw(1)`; child raw file with `relPath:raw`.
- **Dependencies/Integration:** Covers legacy/alternate format support (QED) plus backing-chain parsing.
- **Risks/Study notes:** QED is less common; regressions can go unnoticed without this fixture.

### `sources/virtualization-containers/libvirt/tests/virstoragetestdata/out/raw-auto`
- **Purpose:** Auto-detected plain raw file baseline.
- **Important fields:** single node `type:file`, `format:raw`, no backing/data/protocol.
- **Dependencies/Integration:** Core sanity fixture for simplest storage source parse.
- **Risks/Study notes:** Serves as control case for more complex format inference tests.

### `sources/virtualization-containers/libvirt/tests/virstoragetestdata/out/raw-raw`
- **Purpose:** Explicit raw format baseline (non-auto).
- **Important fields:** identical structural result to `raw-auto`.
- **Dependencies/Integration:** Confirms equivalence between explicit raw declaration and auto-detected raw outcome.
- **Risks/Study notes:** Useful for detecting accidental divergence between explicit and inferred code paths.

