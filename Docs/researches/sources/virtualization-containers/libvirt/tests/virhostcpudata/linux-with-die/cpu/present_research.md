# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/present

Source group: `group-032177-dff0e99745a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/online`

**Purpose**
- Test fixture data emulating Linux CPU hotplug state (`/sys/devices/system/cpu/online`) for a host snapshot used by libvirt `virhostcpudata` tests.

**Important symbols / configuration**
- Content: `0-11`
- This is Linux CPU range-list syntax meaning CPUs 0 through 11 are online.

**Dependencies**
- Consumed by libvirt test code that parses Linux CPU mask/range strings.
- Implicit dependency on kernel-style cpulist parser behavior (`N-M` ranges).

**Integration role**
- Provides deterministic “all 12 CPUs online” input for scenario `linux-with-die`.
- Likely paired with topology files in the same fixture set to validate host CPU discovery and die-aware topology handling.

**Risks**
- If parser logic changes (or test expects sparse/offline CPUs), this fully contiguous set may miss edge cases.
- Ambiguity risk is low here, but fixture can hide bugs in handling commas, holes, or invalid ranges.

**Study notes**
- Compare with sibling fixtures that include partial/offline CPU lists to assess parser coverage breadth.
- Verify whether test assertions distinguish `online` from `present` semantics.

---

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/present`

**Purpose**
- Test fixture data emulating Linux CPU presence (`/sys/devices/system/cpu/present`) for the same host snapshot.

**Important symbols / configuration**
- Content: `0-11`
- Kernel cpulist indicating CPUs physically/structurally present: 12 CPUs indexed 0..11.

**Dependencies**
- Parsed by the same host CPU data ingestion path as `online`.
- Relies on Linux cpulist formatting conventions.

**Integration role**
- Establishes a baseline where `present == online` in this fixture, simplifying topology expectations.
- Supports consistency checks in test scenario `linux-with-die`.

**Risks**
- Equality with `online` means this fixture won’t catch logic bugs around present-but-offline CPUs.
- Limited coverage for hotplug transitions and heterogeneous availability states.

**Study notes**
- Useful baseline fixture; should be complemented by fixtures where `present` superset differs from `online`.
- In analysis of failures, treat this as a “no hotplug discrepancy” case.

