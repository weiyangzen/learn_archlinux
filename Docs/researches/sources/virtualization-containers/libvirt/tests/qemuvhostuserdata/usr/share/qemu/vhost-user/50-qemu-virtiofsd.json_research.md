# Research: sources/virtualization-containers/libvirt/tests/qemuvhostuserdata/usr/share/qemu/vhost-user/50-qemu-virtiofsd.json

Source group: `group-029797-07d8272e5283`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/qemuvhostuserdata/usr/share/qemu/vhost-user/30-gpu.json`

- **Purpose**: Test fixture advertising a vhost-user GPU backend to libvirt/QEMU discovery logic.
- **Important symbols/config**:
  - `type: "gpu"`: device class selector.
  - `binary: "/usr/libexec/qemu/vhost-user/test-vhost-user-gpu"`: test backend executable path.
  - `tags: ["CONFIG_OPENGL_DMABUF=y"]`: capability/build-condition marker for DMABUF/OpenGL support.
- **Dependencies**:
  - Consumer that reads `usr/share/qemu/vhost-user/*.json` metadata.
  - Presence of the test binary at the given path.
- **Integration role**:
  - Part of `qemuvhostuserdata` test data; likely exercises metadata parsing/filtering by type and tags.
  - Filename prefix (`30-`) suggests ordering/priority may be relevant to tests.
- **Risks**:
  - Hardcoded binary path can break if packaging/layout changes.
  - Tag gating may cause backend exclusion when config expectation is unmet.
- **Study notes**:
  - Content is identical to later GPU entries (`50-gpu.json`, `60-gpu.json`), suggesting tests for duplicate entries and/or ordering behavior.

### `sources/virtualization-containers/libvirt/tests/qemuvhostuserdata/usr/share/qemu/vhost-user/50-gpu.json`

- **Purpose**: Second GPU backend descriptor fixture with same payload as other GPU JSON files.
- **Important symbols/config**:
  - Same as `30-gpu.json`: `type: "gpu"`, same `binary`, same `CONFIG_OPENGL_DMABUF` tag.
- **Dependencies**:
  - Same parser + binary availability dependencies as other GPU descriptors.
- **Integration role**:
  - Mid-priority filename (`50-`) likely helps test stable enumeration/selection when multiple valid GPU descriptors exist.
- **Risks**:
  - Duplicate semantics may create ambiguous selection if consumer doesn’t define tie-breaking clearly.
- **Study notes**:
  - Compare test expectations against filename order handling and duplicate de-duplication behavior.

### `sources/virtualization-containers/libvirt/tests/qemuvhostuserdata/usr/share/qemu/vhost-user/50-qemu-virtiofsd.json`

- **Purpose**: Fixture advertising a vhost-user filesystem backend (`virtiofsd`).
- **Important symbols/config**:
  - `type: "fs"`: distinguishes filesystem backend from GPU backends.
  - `binary: "/usr/libexec/qemu/vhost-user/test-virtiofsd"`: test virtiofsd executable path.
  - No `tags` field: implies unconditional availability in this fixture unless consumer requires tags.
- **Dependencies**:
  - Metadata reader for vhost-user JSON descriptors.
  - Test virtiofsd binary at the specified path.
- **Integration role**:
  - Ensures test coverage spans multiple backend classes (`gpu` and `fs`) under the same discovery directory.
- **Risks**:
  - Missing optional metadata (tags/capabilities) could expose parser assumptions if code expects those fields.
  - Hardcoded path fragility as above.
- **Study notes**:
  - Useful reference for minimal descriptor shape versus tagged GPU descriptors.

### `sources/virtualization-containers/libvirt/tests/qemuvhostuserdata/usr/share/qemu/vhost-user/60-gpu.json`

- **Purpose**: Third GPU backend descriptor, identical content to `30-gpu.json` and `50-gpu.json`.
- **Important symbols/config**:
  - `type: "gpu"`, same test binary, same `CONFIG_OPENGL_DMABUF=y` tag.
- **Dependencies**:
  - Same as other GPU fixtures.
- **Integration role**:
  - Higher sort prefix (`60-`) likely participates in ordering/precedence edge-case testing with repeated backend definitions.
- **Risks**:
  - If consumer picks “last wins”/“first wins” implicitly, behavior can change with filename ordering.
- **Study notes**:
  - Investigate surrounding tests for explicit assertions on ordering, deduplication, and selection strategy across multiple matching GPU descriptors.

