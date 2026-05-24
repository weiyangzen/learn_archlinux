# Research: sources/virtualization-containers/moby/integration/container/testdata/cdi/vendor1.yaml

Source group: `group-032714-f9480598edd7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/integration/container/testdata/cdi/vendor1.yaml`

### Purpose
Test fixture for Moby integration tests around CDI (Container Device Interface) device injection. It defines a minimal vendor/device class and one device entry to validate env var edits applied to containers.

### Important symbols / configuration
- `cdiVersion: "0.3.0"`: Declares CDI spec version expected by test logic.
- `kind: "vendor1.com/device"`: Fully qualified CDI device kind namespace used for lookup/matching.
- `devices[0].name: foo`: Device identifier referenced by tests.
- `devices[0].containerEdits.env: ["FOO=injected"]`: Expected container mutation (environment variable injection).

### Dependencies
- Consumed by integration test code under Moby container test suite (CDI path).
- Semantically depends on CDI schema behavior for `kind`, `devices`, and `containerEdits`.

### Integration role
Acts as deterministic input data for CDI-enabled container creation/update flows. Likely used to assert that selecting `vendor1.com/device=foo` causes `FOO=injected` to appear in container environment.

### Risks / edge cases
- Version pin (`0.3.0`) may become stale if parser/tests move to newer CDI versions.
- Very narrow coverage: only env injection; no mounts, hooks, annotations, or multiple devices.
- Namespace and device naming collisions are possible in broader fixture sets if reused carelessly.

### Study notes
- Compare with sibling CDI fixtures to map full test matrix (invalid schema, multi-device, conflicting edits).
- Track where this file is loaded to understand exact assertions and failure modes.
- Useful as a baseline “happy-path” CDI fixture when adding new CDI integration tests.

