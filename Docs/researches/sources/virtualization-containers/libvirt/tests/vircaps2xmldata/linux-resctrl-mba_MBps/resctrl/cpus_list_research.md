# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/cpus_list

Source group: `group-030519-d606260a95ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/cpus`
- **Purpose:** Fixture content for a `resctrl` group CPU bitmap in a libvirt capability-conversion test (`vircaps2xml` path).
- **Important symbols/config:**
  - `ffff,ffffffff` is a full 48-bit CPU mask (all listed CPUs enabled).
- **Dependencies:** Consumed alongside `cpus_list`; parser logic must keep bitmap and range representations consistent.
- **Integration role:** Provides the low-level (mask) view of CPU membership for this synthetic `resctrl` environment.
- **Risks:** Bit-order/width interpretation bugs can silently mis-map CPU sets.
- **Study notes:** Cross-check with `cpus_list` (`0-47`) to validate parser normalization.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/cpus_list`
- **Purpose:** Human-readable CPU membership list for the same `resctrl` group.
- **Important symbols/config:**
  - `0-47` indicates 48 CPUs assigned.
- **Dependencies:** Should match `cpus` mask exactly.
- **Integration role:** Tests range-list parsing path (vs. hex bitmap path).
- **Risks:** Off-by-one range parsing errors (`0-47` must include both endpoints).
- **Study notes:** Useful for verifying canonicalization between list and bitmap formats.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/mode`
- **Purpose:** Declares `resctrl` allocation mode for the group.
- **Important symbols/config:**
  - `shareable`
- **Dependencies:** Interpreted with schemata semantics (shared vs. isolated behavior in higher-level tooling).
- **Integration role:** Drives capability XML fields that reflect resource-group sharing model.
- **Risks:** Mode enum mismatches can produce incorrect capability output.
- **Study notes:** Keep mode handling aligned with kernel `resctrl` ABI accepted values.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/schemata`
- **Purpose:** Core allocation schema fixture for MBA/L2/L3 controls.
- **Important symbols/config:**
  - `MB:0=4294967295;1=4294967295`
  - `L2:<id>=ffff` across IDs `0-11` and `64-75`
  - `L3:0=7fff;1=7fff`
- **Dependencies:** Must be interpreted with `size` file for absolute capacity context.
- **Integration role:** Exercises parser handling of multiple resource types, multiple domains, and large numeric MBA values (MBps-mode scenario per directory name).
- **Risks:** Numeric overflow/typing issues (`4294967295`), domain-ID mapping mistakes, and cache-mask width assumptions.
- **Study notes:** Non-contiguous L2 IDs suggest topology segmentation; parser should not assume dense domain numbering.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/size`
- **Purpose:** Reports absolute sizes/capacities corresponding to schema domains.
- **Important symbols/config:**
  - `MB` domains set to `4294967295`
  - `L2` domains each `2097152` (2 MiB)
  - `L3` domains each `31457280` (30 MiB)
- **Dependencies:** Paired with `schemata`; same domain keys must align.
- **Integration role:** Enables conversion logic to include quantitative resource sizing in capabilities output.
- **Risks:** Unit confusion (bytes vs. control units) and MB/L2/L3 domain misalignment.
- **Study notes:** Validate one-to-one domain correspondence with `schemata` during parser tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/tasks`
- **Purpose:** PID membership file for the `resctrl` group.
- **Important symbols/config:**
  - Empty content (no tasks assigned).
- **Dependencies:** Usually optional for capability discovery; presence still tests file handling.
- **Integration role:** Confirms parser behavior with empty task lists.
- **Risks:** Empty-file handling bugs (treating empty as missing/error).
- **Study notes:** Distinguish “no tasks” from file absence in test logic.

