### `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.0.0_x86_64.replies` (chunk `00004/00004`)

- **Purpose**: This chunk is a test-fixture fragment of a QEMU capability reply (JSON-like) used by libvirt tests, specifically the machine-type capability list for an x86_64 QEMU 8.0 dataset (`"id": "libvirt-5"`).
- **Important symbols/config**: Repeated machine records expose `name`, `hotpluggable-cpus`, `numa-mem-supported`, `default-cpu-type`, `acpi`, `cpu-max`, `deprecated`, `default-ram-id`, plus occasional `alias` and `is-default`.
- **Notable data points in this chunk**: `pc-i440fx-8.0` is marked `is-default: true` with `alias: "pc"`; `pc-q35-8.0` has `alias: "q35"`; `microvm` differs with `hotpluggable-cpus: false` and `default-ram-id: "microvm.ram"`; legacy machine types show `deprecated: true` in some entries (`pc-i440fx-1.4`, `1.6`).
- **Dependencies**: Depends on QEMU machine-type schema/semantics and is consumed by libvirt qemucapabilities test code that parses/compares expected probe replies.
- **Integration role**: Acts as a regression snapshot so libvirt capability detection logic can be validated against stable expected machine metadata across many versioned machine types.
- **Risks**: High brittleness to upstream QEMU changes (added/removed machine types, field toggles, default alias/default-machine changes, `cpu-max` differences like 255 vs 288). Incorrect assumptions about hotplug/NUMA/deprecation in libvirt logic can silently regress compatibility.
- **Study notes**: Track boundary changes by machine family (`pc-i440fx-*` vs `pc-q35-*`), especially where `numa-mem-supported` flips across versions; verify how tests treat ordering vs set-membership, and how `alias`/`is-default` are normalized during comparison.
