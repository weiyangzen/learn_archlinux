## CHUNK Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_aarch64.replies` (chunk `00001/00003`)

### Purpose
- Captured QMP conversation fixture for QEMU `v10.2.0` on `aarch64`.
- Used as deterministic test input to validate libvirt capability/schema parsing against a real-ish QMP reply stream.

### Important symbols and configuration seen in this chunk
- Initial handshake and identity:
  - `qmp_capabilities` negotiation
  - `query-version` → `{ major: 10, minor: 2, micro: 0, package: "v10.2.0" }`
  - `query-target` → `{ arch: "aarch64" }`
- Main payload is `query-qmp-schema` with:
  - Command entries (`meta-type: "command"`)
  - Event entries (`meta-type: "event"`)
  - Type system entries (`meta-type`: `object`, `enum`, `array`, `alternate`, `builtin`)
- Extensive capability surface captured, including:
  - block layer operations (`blockdev-*`, `query-block*`, jobs, bitmaps, export)
  - migration (`migrate*`, capabilities/parameters, postcopy/dirty-rate)
  - device/QOM/object management (`device_add/del`, `qom-*`, `object-add/del`)
  - network/chardev/display/input subsystems
- Feature flags are explicitly embedded per symbol, notably:
  - `unstable`
  - `deprecated`
  - command-specific features (e.g., `json-cli`, `allow-oob`).

### Dependencies and integration role
- Depends on QMP schema format conventions and command/event/type naming from QEMU.
- Acts as a golden test artifact in libvirt’s `qemucapabilitiesdata` dataset; downstream tests likely derive supported features from this schema snapshot.
- Numeric type references (`"arg-type": "NNN"`, `"ret-type": "NNN"`) require parser resolution against later object/enum definitions in the same reply.

### Risks / caveats
- Snapshot brittleness: any QEMU schema drift can invalidate expectations.
- Heavy use of deprecated/unstable markers means parser logic must handle both legacy and experimental symbols carefully.
- Chunk is partial (ends mid-type definition near `429`), so conclusions about full schema coverage must wait for chunks `00002/00003` and `00003/00003`.

### Study notes
- Read this file as a schema graph, not just a command list: command/event signatures map to numbered type definitions.
- Track architecture/version tuple (`aarch64`, `10.2.0`) as the primary context key when comparing with other fixture files.
- For follow-up analysis, focus on:
  - which commands/events are marked unstable/deprecated,
  - migration and block-job related type definitions,
  - arch-sensitive areas (`query-gic-capabilities`, CPU/machine sections).
