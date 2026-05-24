# Research: sources/virtualization-containers/libvirt/tests/domainbackupxml2xmlout/backup-pull-internal-invalid.xml

Source group: `group-029703-a9ca711141a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/domainbackupxml2xmlout/backup-pull-encrypted.xml`
- **Purpose:** Golden output fixture for `domainbackup mode='pull'` with encrypted scratch destinations across file and block disks.
- **Important symbols/configuration:** Top-level `<incremental>` checkpoint; TCP+TLS `<server>`; per-disk `backupmode='incremental'`, `exportname/exportbitmap`; `<scratch>` with `<encryption format='luks'>` and `<secret>` by `uuid` or `usage`.
- **Dependencies:** Libvirt domain backup XML schema, secret lookup semantics, NBD export-related fields.
- **Integration role:** Validates serializer/parser handling of pull backup + encryption + mixed disk backends.
- **Risks:** Secret reference mode (`uuid` vs `usage`) may be mishandled; file/block scratch attribute mismatch (`file` vs `dev`) is easy to regress.
- **Study notes:** `vdextradisk backup='no'` appears as a control entry for non-participating disks.

### `sources/virtualization-containers/libvirt/tests/domainbackupxml2xmlout/backup-pull-fd.xml`
- **Purpose:** Pull-backup fixture using `transport='fd'` instead of network address/socket.
- **Important symbols/configuration:** `<server transport='fd' fdgroup='nbdfd'/>`; mix of full/incremental disks; literal incremental tags include numeric and non-numeric values (`blah`, `bleh`).
- **Dependencies:** FD-group plumbing in backup XML handling and disk iteration logic.
- **Integration role:** Ensures fd transport serialization and preservation of per-disk incremental fields.
- **Risks:** Validators that force numeric incremental IDs could break this fixture expectation.
- **Study notes:** Includes skipped disks (`backup='no'`) interleaved with active disks, useful for ordering/selection checks.

### `sources/virtualization-containers/libvirt/tests/domainbackupxml2xmlout/backup-pull-internal-invalid.xml`
- **Purpose:** Negative/internal-state fixture containing fields likely not valid for public output.
- **Important symbols/configuration:** Per-disk `state='running|complete'`; `<privateData>` with internal object aliases (`secret tlskey`, `TLSx509`).
- **Dependencies:** Internal/private XML parsing paths, test coverage for rejection/sanitization behavior.
- **Integration role:** Guards boundary between public domainbackup XML and internal runtime/private metadata.
- **Risks:** Accidentally accepting or emitting `privateData`/runtime state can leak internal implementation details.
- **Study notes:** Structure mirrors encrypted pull case to isolate “invalidity” to state/private sections.

### `sources/virtualization-containers/libvirt/tests/domainbackupxml2xmlout/backup-pull-seclabel.xml`
- **Purpose:** Pull-backup fixture focused on security label propagation on scratch targets.
- **Important symbols/configuration:** `<seclabel model='dac' relabel='no'/>` under `<scratch>` for both file and block targets.
- **Dependencies:** Libvirt security labeling model handling in backup target XML.
- **Integration role:** Verifies seclabel round-trip in pull mode with mixed backend types.
- **Risks:** Relabel policy loss or wrong placement under disk/target nodes.
- **Study notes:** No TLS in server stanza here, isolating seclabel behavior from encryption/TLS complexity.

### `sources/virtualization-containers/libvirt/tests/domainbackupxml2xmlout/backup-pull-unix.xml`
- **Purpose:** Pull-backup fixture using UNIX socket transport.
- **Important symbols/configuration:** `<server transport='unix' socket='/path/to/server'/>`; mixed full/incremental disks; non-numeric incremental literals on some disks.
- **Dependencies:** Unix-socket server transport serialization.
- **Integration role:** Complements TCP/FD variants to cover transport matrix.
- **Risks:** Transport-specific required attributes (`socket`) may be dropped or misvalidated.
- **Study notes:** Disk set is similar to other pull fixtures, making transport the primary variable.

### `sources/virtualization-containers/libvirt/tests/domainbackupxml2xmlout/backup-pull.xml`
- **Purpose:** Baseline pull-backup fixture without encryption/seclabel extras.
- **Important symbols/configuration:** TCP server (`name`/`port`), top-level incremental, mixed per-disk backup modes.
- **Dependencies:** Core pull-mode XML parser/formatter.
- **Integration role:** Canonical reference case for pull mode behavior.
- **Risks:** Changes to defaults/order could break many downstream expectations since this is the simplest reference shape.
- **Study notes:** Useful starting point before comparing specialized pull fixtures.

### `sources/virtualization-containers/libvirt/tests/domainbackupxml2xmlout/backup-push-encrypted.xml`
- **Purpose:** Push-backup fixture with encrypted target destinations.
- **Important symbols/configuration:** `mode='push'`; per-disk `<target file|dev>` with `<encryption format='luks'>`; driver types vary (`qcow2`, `raw`).
- **Dependencies:** Push target handling, encryption metadata emission, secret reference resolution.
- **Integration role:** Validates encryption representation for push mode and backend diversity.
- **Risks:** Confusing push `<target>` and pull `<scratch>` trees can introduce cross-mode bugs.
- **Study notes:** Mirrors pull-encrypted coverage but in push semantics.

### `sources/virtualization-containers/libvirt/tests/domainbackupxml2xmlout/backup-push-seclabel.xml`
- **Purpose:** Push-backup fixture for security labels on backup targets.
- **Important symbols/configuration:** `<seclabel model='dac' relabel='no'/>` nested under `<target>` for file and block outputs.
- **Dependencies:** Security label serialization in push mode.
- **Integration role:** Ensures seclabel support is symmetric across push target types.
- **Risks:** Incorrect node placement or loss of relabel flags during transformation.
- **Study notes:** Minimal disk set emphasizes seclabel behavior over mode complexity.

### `sources/virtualization-containers/libvirt/tests/domainbackupxml2xmlout/backup-push.xml`
- **Purpose:** Baseline push-backup fixture with several disks and mixed backup modes.
- **Important symbols/configuration:** `mode='push'`; explicit target files; one `driver type='raw'`; full and incremental disks plus excluded disks.
- **Dependencies:** Core push-mode disk mapping and target path handling.
- **Integration role:** Main canonical push-case fixture for xml2xml output tests.
- **Risks:** Path suffix placeholders (`.SUFFIX`) imply normalization/templating assumptions that can drift.
- **Study notes:** Good comparator against `empty.xml` and encrypted/seclabel variants.

### `sources/virtualization-containers/libvirt/tests/domainbackupxml2xmlout/empty.xml`
- **Purpose:** Minimal push-backup fixture with a single disk and no global incremental/server elements.
- **Important symbols/configuration:** One active disk (`vdextradisk`) full backup to file target.
- **Dependencies:** Default handling when optional top-level fields are absent.
- **Integration role:** Boundary test for smallest viable domainbackup document shape.
- **Risks:** Code that assumes presence of top-level `<incremental>` may fail here.
- **Study notes:** Despite filename, it is structurally non-empty; “empty” likely means minimal/default scenario.

