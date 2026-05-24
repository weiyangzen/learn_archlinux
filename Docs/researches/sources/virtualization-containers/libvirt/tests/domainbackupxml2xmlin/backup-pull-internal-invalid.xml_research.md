# Research: sources/virtualization-containers/libvirt/tests/domainbackupxml2xmlin/backup-pull-internal-invalid.xml

Source group: `group-029702-9bba2d25dfb3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/domainbackupxml2xmlin/backup-pull-encrypted.xml`
- **Purpose:** Input fixture for `domainbackup` **pull** mode covering encrypted scratch destinations.
- **Important symbols/config:** `mode='pull'`, global `<incremental>`, TCP server with `tls='yes'`; per-disk `exportname`/`exportbitmap`; `<scratch file|dev>` + `<encryption format='luks'>` with secret by `uuid` and by `usage`.
- **Dependencies:** Domain-backup XML schema, secret object resolution semantics, pull-mode NBD export metadata.
- **Integration role:** Exercises parser/normalizer handling of encryption blocks for both file and block scratch targets.
- **Risks:** Duplicate `exportname='test-vda'` across two disks may be intentional edge coverage; secret references are syntactically valid but unresolved in fixture context.
- **Study notes:** Compare against push-encrypted fixture to track `scratch` (pull) vs `target` (push) structural differences.

## `sources/virtualization-containers/libvirt/tests/domainbackupxml2xmlin/backup-pull-fd.xml`
- **Purpose:** Pull-mode fixture focused on `server transport='fd'`.
- **Important symbols/config:** `<server transport='fd' fdgroup='nbdfd'/>`; disk matrix with `backup='no'`, `backupmode='full'`, `backupmode='incremental'`, and per-disk `incremental` markers.
- **Dependencies:** FD-passing transport support, disk backup mode parsing/defaulting rules.
- **Integration role:** Validates non-network server form (no host/port/socket) and mixed disk policy parsing in one document.
- **Risks:** String incremental markers (`blah`, `bleh`) are non-realistic; useful for syntax-path testing but not semantic validity.

## `sources/virtualization-containers/libvirt/tests/domainbackupxml2xmlin/backup-pull-internal-invalid.xml`
- **Purpose:** Negative/internal fixture (explicitly marked `invalid`) to test rejection or guarded handling.
- **Important symbols/config:** Pull/TCP/TLS config plus disk `backup='yes' state='running|complete'`; `<privateData><objects>` with internal-looking `secret` and `TLSx509` aliases.
- **Dependencies:** Parser boundary between public XML and internal/private libvirt metadata.
- **Integration role:** Ensures internal runtime/private fields are not accepted as normal user input (or are specially handled in test expectations).
- **Risks:** If accepted too loosely, internal state injection could blur API contract and leak implementation details.
- **Study notes:** Key artifact for understanding what **must not** appear in user-facing backup XML.

## `sources/virtualization-containers/libvirt/tests/domainbackupxml2xmlin/backup-pull-seclabel.xml`
- **Purpose:** Pull-mode fixture for security labeling on scratch storage.
- **Important symbols/config:** `<seclabel model='dac' relabel='no'/>` under `<scratch file|dev>`.
- **Dependencies:** Security label parsing for backup scratch paths/devices.
- **Integration role:** Verifies seclabel blocks coexist with pull server/disks and survive xml2xml normalization.
- **Risks:** `relabel='no'` can be operationally sensitive if host policy expects relabeling.

## `sources/virtualization-containers/libvirt/tests/domainbackupxml2xmlin/backup-pull-unix.xml`
- **Purpose:** Pull-mode variant using Unix socket transport.
- **Important symbols/config:** `<server transport='unix' socket='/path/to/server'/>`; same disk backupmode combinations as other pull fixtures.
- **Dependencies:** Unix-domain endpoint parsing and transport-specific required attributes.
- **Integration role:** Transport coverage companion to TCP/FD pull tests.
- **Risks:** Socket-path-only server form must not accidentally require TCP fields.

## `sources/virtualization-containers/libvirt/tests/domainbackupxml2xmlin/backup-pull.xml`
- **Purpose:** Baseline pull-mode fixture.
- **Important symbols/config:** TCP server (`name`/`port`), global incremental checkpoint, disk include/exclude and full/incremental mode combinations.
- **Dependencies:** Core pull backup schema and per-disk override semantics.
- **Integration role:** Canonical “normal” pull input likely used as regression anchor.
- **Risks:** Ambiguity between global `<incremental>` and per-disk `incremental` values is a known complexity area.

## `sources/virtualization-containers/libvirt/tests/domainbackupxml2xmlin/backup-push-encrypted.xml`
- **Purpose:** Push-mode fixture for encrypted backup targets.
- **Important symbols/config:** `mode='push'`; disks with `<target file|dev>`; driver types (`qcow2`, `raw`); LUKS encryption with secret by `uuid` and `usage`.
- **Dependencies:** Push-mode target handling, encryption schema, secret lookup format.
- **Integration role:** Push-side analog of pull-encrypted, validating encryption placement under `target`.
- **Risks:** Mixed driver/encryption combinations need consistent validation rules.

## `sources/virtualization-containers/libvirt/tests/domainbackupxml2xmlin/backup-push-seclabel.xml`
- **Purpose:** Push-mode fixture for target seclabel support.
- **Important symbols/config:** `<seclabel model='dac' relabel='no'/>` under `<target file|dev>`.
- **Dependencies:** Security labeling in push backup target definitions.
- **Integration role:** Ensures seclabel parsing works in push path, not only pull scratch path.
- **Risks:** Same relabel policy caveat as pull-seclabel; policy mismatches can fail runtime even if XML parses.

## `sources/virtualization-containers/libvirt/tests/domainbackupxml2xmlin/backup-push.xml`
- **Purpose:** Baseline push-mode fixture with sparse/partial disk entries.
- **Important symbols/config:** One fully specified target disk; disks with only `backupmode`, only `name`, explicit `backup='yes'`, and `backup='no'`.
- **Dependencies:** Defaulting behavior for omitted fields in push mode.
- **Integration role:** Stress-tests parser normalization of minimal disk stanzas and include/exclude semantics.
- **Risks:** Under-specified disks (`<disk name='vdc'/>`) can expose edge-case default behavior regressions.

## `sources/virtualization-containers/libvirt/tests/domainbackupxml2xmlin/empty.xml`
- **Purpose:** Minimal/empty root fixture.
- **Important symbols/config:** `<domainbackup/>` only.
- **Dependencies:** Base element recognition and required-field validation path.
- **Integration role:** Validates how parser handles missing mode/server/disks (error path or defaults).
- **Risks:** If accepted unexpectedly, could weaken schema enforcement.

