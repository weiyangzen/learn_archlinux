# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu15/online

Source group: `group-031495-aff0a6324c26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu15/online`

- **Purpose**
  - Test-fixture leaf that represents Linux sysfs-style per-CPU online state for `cpu15`.
  - Content is `0`, meaning this logical CPU is modeled as offline in the `linux-subcores2` dataset.

- **Important symbols / configuration**
  - Single scalar value: `0` (with trailing newline).
  - Path structure is the key “symbol”: `cpu/cpu15/online` encodes CPU index (`15`) + attribute (`online`).

- **Dependencies**
  - Consumed by libvirt host CPU data test code that walks the fixture tree under `virhostcpudata`.
  - Semantically coupled with sibling topology/state files in the same dataset:
    - global CPU set files: `cpu/online`, `cpu/present`, `cpu/kernel_max`
    - other per-CPU `cpu*/online` files.

- **Integration role**
  - Provides per-core truth data used to validate parser/collector behavior for mixed online/offline CPU scenarios.
  - Helps ensure offline CPUs are handled correctly when reconstructing host CPU topology/capacity in tests.

- **Risks**
  - **Consistency risk:** if global masks (`cpu/online`) and per-CPU flags diverge, tests may become ambiguous or misleading.
  - **Format risk:** parser assumptions can break if fixture format changes (non-`0|1`, missing newline, extra whitespace).

- **Study notes**
  - Nearby fixtures (`cpu1`, `cpu14`, `cpu15`) are also `0`, indicating this dataset intentionally includes multiple offline CPUs.
  - Best read together with dataset-level mask files to verify expected mapping between bitmasks and per-CPU flags.

