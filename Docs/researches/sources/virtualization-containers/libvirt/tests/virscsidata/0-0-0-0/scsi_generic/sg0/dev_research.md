# Research: sources/virtualization-containers/libvirt/tests/virscsidata/0-0-0-0/scsi_generic/sg0/dev

Source group: `group-032236-68034f9b1475`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virscsidata/0-0-0-0/scsi_generic/sg0/dev`

**Purpose**
- Fixture value for a libvirt SCSI-related test dataset, representing the device number for `sg0`.

**Important symbols / configuration**
- `21:0`
  - Standard Linux `major:minor` device-number format.
  - Interpretable as major `21`, minor `0` for the SCSI generic character device node.

**Dependencies**
- Consumed by test logic that reads sysfs-style `dev` files and parses `major:minor`.
- Implicit dependency on Linux kernel device-number conventions and libvirt parser expectations.

**Integration role**
- Helps validate that libvirt correctly discovers/maps SCSI generic devices from fixture data.
- Likely paired with neighboring fixture files under the same `virscsidata/.../sg0/` tree to emulate a real sysfs layout.

**Risks**
- Fragile if tests assume fixed major numbers across environments rather than fixture-local semantics.
- Parser edge cases (whitespace, malformed `x:y`) are not exercised by this single clean value.

**Study notes**
- Treat this as canonical minimal input for `dev` parsing in this fixture set.
- When tracing failures, verify whether the parser expects character vs block device context in addition to `major:minor`.

