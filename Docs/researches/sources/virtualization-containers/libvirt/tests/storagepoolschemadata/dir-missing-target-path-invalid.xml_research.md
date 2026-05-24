# Research: sources/virtualization-containers/libvirt/tests/storagepoolschemadata/dir-missing-target-path-invalid.xml

Source group: `group-029827-642fc745fcfd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/storagepoolschemadata/dir-missing-target-path-invalid.xml`

**Purpose**
- Negative test fixture for libvirt storage pool schema validation.
- Models a `dir` storage pool definition that is intentionally invalid because `<target><path>` is missing.

**Important symbols / configuration**
- `<pool type='dir'>`: selects directory-backed storage pool type.
- `<name>test</name>`: pool identifier used by test harness.
- `<source></source>`: present but empty.
- `<target>` includes only `<permissions>`:
  - `<mode>0700</mode>`
  - `<owner>-1</owner>`
  - `<group>-1</group>`
- Missing required `<target><path>...`

**Dependencies**
- Consumed by libvirt test infrastructure under `tests/storagepoolschemadata`.
- Depends on storage pool XML schema/rules for `dir` pools (validation logic, not runtime pool creation).

**Integration role**
- Acts as a regression/validation input to ensure schema rejects `dir` pool XML without a target path.
- Helps confirm parser/validator error handling for structurally incomplete target definitions.

**Risks / edge cases**
- If schema requirements change (e.g., path becomes optional), this fixture may become outdated and fail expected-negative assertions.
- `owner/group = -1` may be accepted as sentinel in some contexts; test intent here is specifically missing path, so failure reason coupling should stay precise.

**Study notes**
- Compare with the corresponding valid `dir` pool fixture to isolate minimal required target fields.
- Check test assertions to ensure they validate the missing-path error, not a different incidental error.

