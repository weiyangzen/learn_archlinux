# Research: sources/virtualization-containers/libvirt/tests/qemublocktestdata/jsontojson/ssh-passthrough-libguestfs-out.json

Source group: `group-029748-c148c1b95109`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/jsontojson/curl-libguestfs-in.json`

- **Purpose**: Test input fixture for JSON-to-JSON conversion of a libguestfs-style `file.*` flat map into QEMU block layer JSON for a `curl`/HTTPS backend.
- **Important symbols/config**
  - `file.driver: "https"` selects network block backend.
  - `file.url` lacks explicit port (`https://test.host/whatever.img`).
  - `file.sslverify: "off"` uses string form that should normalize to boolean.
  - `file.timeout`, `file.readahead` are numeric tuning fields.
  - `file.cookie` carries raw cookie header-ish value.
- **Dependencies**: Consumed by libvirt test machinery under `qemublocktestdata/jsontojson`; depends on parser/normalizer that understands libguestfs-prefixed keys.
- **Integration role**: Defines expected transformation behavior from legacy/flat key format into structured QEMU JSON.
- **Risks/edge cases**
  - Type coercion (`"off"` string -> boolean false) can regress.
  - URL canonicalization (implicit HTTPS port) must be deterministic.
  - Cookie quoting/escaping correctness is fragile.
- **Study notes**: Compare directly with paired `*-out.json` to infer normalization rules and canonical output ordering.

---

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/jsontojson/curl-libguestfs-out.json`

- **Purpose**: Expected output fixture after conversion of the corresponding HTTPS input.
- **Important symbols/config**
  - `driver: "https"` preserved.
  - `url` canonicalized to include `:443`.
  - `sslverify: false` normalized to boolean.
  - `cookie`, `timeout`, `readahead` propagated.
- **Dependencies**: Validates converter output in test assertions; likely compared byte/structure-wise by test harness.
- **Integration role**: Serves as golden reference for canonical QEMU block JSON shape.
- **Risks/edge cases**
  - Canonical URL port insertion may differ across implementations.
  - Output schema changes (field names/types) would break test compatibility.
- **Study notes**: This fixture documents intended semantic normalization, not just syntax conversion.

---

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/jsontojson/ssh-passthrough-libguestfs-in.json`

- **Purpose**: Input fixture for SSH backend conversion from flat `file.*` libguestfs-style keys.
- **Important symbols/config**
  - `file.driver: "ssh"`.
  - Connection fields: `file.user`, `file.host`, `file.port`, `file.path`.
  - `file.host_key_check: "no"` indicates disabled host key checking in source form.
- **Dependencies**: Parsed by same jsontojson conversion path; relies on mapping logic for SSH-specific options.
- **Integration role**: Exercises conversion of authentication/transport/security fields into structured QEMU SSH schema.
- **Risks/edge cases**
  - Port handling ambiguity (input has `1234`; expected output may normalize/override).
  - Security semantics mapping (`"no"` -> structured mode) must remain stable.
  - Flat-to-nested mapping can drop or misplace fields.
- **Study notes**: Key fixture for verifying passthrough vs normalization behavior in SSH transport options.

---

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/jsontojson/ssh-passthrough-libguestfs-out.json`

- **Purpose**: Expected structured SSH JSON output for the paired input fixture.
- **Important symbols/config**
  - Top-level `driver`, `path`, `user`.
  - Nested `server.host` and `server.port` (string `"22"`).
  - `host-key-check.mode: "none"` structured security setting.
- **Dependencies**: Golden file for test comparison in qemublock jsontojson tests.
- **Integration role**: Defines canonical nested layout for SSH block source config.
- **Risks/edge cases**
  - **Notable discrepancy**: input port `1234` vs output `server.port: "22"` suggests passthrough is not honored or defaulting occurs; potential intentional behavior or bug sentinel.
  - Numeric-to-string conversion for port can cause strict-type assertion issues.
  - Host key check mapping could weaken security if misinterpreted.
- **Study notes**: Investigate converter rule precedence for `file.port` and whether this fixture encodes expected defaulting or regression coverage.

