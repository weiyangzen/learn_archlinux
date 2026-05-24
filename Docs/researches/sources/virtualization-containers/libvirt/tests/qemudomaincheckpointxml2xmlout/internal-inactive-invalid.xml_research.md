# Research: sources/virtualization-containers/libvirt/tests/qemudomaincheckpointxml2xmlout/internal-inactive-invalid.xml

Source group: `group-029776-ce800899f5ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/qemudomaincheckpointxml2xmlout/disk-default.xml`
- **Purpose:** Baseline checkpoint XML with typical metadata (`name`, `description`, `parent`, `creationTime`) and one tracked disk bitmap.
- **Important symbols/config:** `checkpoint='bitmap'` with `bitmap='1525889631'` on `vda`; parent linkage via `<parent><name>1525111885</name>`.
- **Dependencies:** Relies on libvirt domain checkpoint XML schema and qemu checkpoint bitmap semantics.
- **Integration role:** Serves as an expected xml2xml output fixture for “default disk checkpointing” formatting/round-trip behavior.
- **Risks:** Timestamp-like names are string identifiers; tests must not assume numeric semantics beyond equality.
- **Study notes:** Good minimal “full metadata” reference fixture.

### `sources/virtualization-containers/libvirt/tests/qemudomaincheckpointxml2xmlout/empty.xml`
- **Purpose:** Minimal checkpoint fixture without optional description/parent.
- **Important symbols/config:** Only `name`, `creationTime`, and one bitmap disk (`vda`).
- **Dependencies:** Same checkpoint schema/parser path, but stressing optional-element omission handling.
- **Integration role:** Verifies canonical output when optional fields are absent.
- **Risks:** Despite filename `empty`, it is not empty; naming can mislead maintenance/readers.
- **Study notes:** Useful contrast against `sample.xml` to confirm optional block suppression.

### `sources/virtualization-containers/libvirt/tests/qemudomaincheckpointxml2xmlout/internal-active-invalid.xml`
- **Purpose:** Invalid/edge fixture embedding full `<domain>` XML and runtime `<active>1</active>` in checkpoint output set.
- **Important symbols/config:** Mixed disk policy (`vda` bitmap, `vdb` no checkpoint), internal domain definition (`type='qemu'`), active state marker.
- **Dependencies:** Couples checkpoint parsing with domain-def parsing; qemu-specific device model details included.
- **Integration role:** Negative/validation coverage for rejecting or specially handling “internal + active” checkpoint forms in xml2xml tests.
- **Risks:** Heavy embedded domain block increases fixture brittleness if domain XML formatting rules evolve.
- **Study notes:** Compare with `internal-inactive-invalid.xml` to isolate active-flag effect.

### `sources/virtualization-containers/libvirt/tests/qemudomaincheckpointxml2xmlout/internal-inactive-invalid.xml`
- **Purpose:** Companion invalid fixture to test internal checkpoint form with `<active>0</active>`.
- **Important symbols/config:** Structurally same as active variant; only active flag differs.
- **Dependencies:** Same dual parser dependency (checkpoint + full domain XML).
- **Integration role:** Validates behavior differences (or same invalid classification) between active and inactive internal checkpoints.
- **Risks:** Test intent can be ambiguous if harness does not clearly assert why invalid.
- **Study notes:** Ideal A/B pair with active version for precise regression checks.

### `sources/virtualization-containers/libvirt/tests/qemudomaincheckpointxml2xmlout/redefine.xml`
- **Purpose:** Rich fixture for checkpoint redefinition flows, including embedded domain definition and multi-disk policy.
- **Important symbols/config:** Checkpoint `name='c1'`; `hda/hdc` excluded (`checkpoint='no'`), `vda/vdb` bitmap-enabled; includes CPU mode, mixed block/file disks, CD-ROM readonly, and device topology.
- **Dependencies:** Strong dependency on qemu domain XML schema details plus checkpoint schema.
- **Integration role:** Exercises xml2xml stability for complex redefine input where checkpoint and domain config coexist.
- **Risks:** High maintenance surface; small unrelated domain XML normalization changes can break fixture comparisons.
- **Study notes:** Primary “complex scenario” specimen; useful for understanding disk inclusion rules across bus/device types.

### `sources/virtualization-containers/libvirt/tests/qemudomaincheckpointxml2xmlout/sample.xml`
- **Purpose:** Representative normal checkpoint fixture with metadata, parent chain, and mixed disk checkpoint decisions.
- **Important symbols/config:** `vda` bitmap vs `vdb` explicit `checkpoint='no'`; includes human-readable description.
- **Dependencies:** Core checkpoint schema and per-disk checkpoint attribute handling.
- **Integration role:** Likely canonical sample used across tests/docs within this directory for standard behavior.
- **Risks:** Similar to `disk-default.xml`; potential redundancy can obscure unique assertion intent unless test names differentiate.
- **Study notes:** Good reference for expected structure when multiple disks exist but only subset is tracked.

### `sources/virtualization-containers/libvirt/tests/qemudomaincheckpointxml2xmlout/size.xml`
- **Purpose:** Fixture covering optional bitmap size metadata.
- **Important symbols/config:** Disk `vda` has `checkpoint='bitmap'`, `bitmap='c2'`, and `size='1048576'`.
- **Dependencies:** Parser/formatter support for optional `size` attribute on checkpoint disk entries.
- **Integration role:** Regression guard for preserving numeric `size` during xml2xml round-trip.
- **Risks:** Unit/meaning of `size` is implicit in fixture; tests should avoid over-interpreting without schema comments.
- **Study notes:** Only file in this group exercising explicit size, so it is the key coverage anchor for that field.

