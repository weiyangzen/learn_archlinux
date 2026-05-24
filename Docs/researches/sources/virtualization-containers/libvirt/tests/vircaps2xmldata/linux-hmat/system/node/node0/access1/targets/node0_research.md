# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/node/node0/access1/targets/node0

Source group: `group-030028-9aae46453824`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/node/node0/access1/targets/node0`

- **Purpose**
  - Empty marker file representing HMAT access target NUMA node `0` for `node0/access1` in the libvirt `vircaps2xml` Linux sysfs fixture tree.
  - It contributes topology structure (which target exists) rather than numeric metrics.

- **Important symbols / configuration**
  - Filename `node0` encodes the target node id.
  - Zero-byte content is intentional; semantic value is in path + filename.
  - Sibling in same directory: `node1 -> ../../../node1` (symlink), indicating this fixture models both local (`0`) and remote (`1`) targets.

- **Dependencies**
  - Paired with `.../access1/initiators/*` files (`node0`, `read_latency`, `write_latency`, `read_bandwidth`, `write_bandwidth`) that carry numeric access attributes.
  - Consumed by libvirt test harness that reads `tests/vircaps2xmldata/linux-hmat/system` and compares generated output against `vircaps-...hmat...xml`.

- **Integration role**
  - Acts as part of the HMAT target enumeration input so generated capabilities can emit entries using `target='0'` (and, via symlink sibling, `target='1'`) in latency/bandwidth XML.

- **Risks**
  - Easy to mis-handle in tooling because it is intentionally empty; cleanup scripts may delete “empty” files and silently break fixture semantics.
  - Path-sensitive: renaming/moving breaks node-id mapping since id is derived from filename/location.
  - Mixed file/symlink target modeling (`node0` regular file vs `node1` symlink) can expose parser edge cases.

- **Study notes**
  - Treat this as a **presence-based fixture primitive**: existence matters, contents do not.
  - When validating failures, inspect both `targets/` and `initiators/` together; target markers define graph endpoints, while initiator files define measured values.

