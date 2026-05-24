# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/node/possible

Source group: `group-031427-c2c103dbc47d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/node/online`
- **Purpose**: Test-fixture data representing the set of **online node IDs** in a Linux-style range-list format.
- **Observed value**: `0-1,16-17` (two contiguous low IDs and two higher IDs, non-contiguous overall).
- **Important symbols/configuration**:
  - Kernel/list syntax with comma-separated ranges (`A-B,C-D`).
  - Encodes sparsity/gaps, which is likely the point of this fixture.
- **Dependencies**:
  - Any libvirt test/parser code that reads node masks/range strings from fixture files.
  - Assumes support for Linux cpulist/nodelist-style parsing.
- **Integration role**:
  - Feeds host CPU/node topology tests (`virhostcpudata`) for a scenario with disjoint online-node ranges.
- **Risks**:
  - Off-by-one or delimiter/range parsing bugs.
  - Incorrect handling of sparse masks (e.g., flattening to contiguous or dropping high ranges).
- **Study notes**:
  - This file is tiny but semantically important: it validates that online-node parsing handles multiple separated ranges correctly.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/node/possible`
- **Purpose**: Test-fixture data representing the full **possible node ID space**.
- **Observed value**: `0-255` (large contiguous range of potential IDs).
- **Important symbols/configuration**:
  - Single inclusive range in Linux list syntax.
  - Defines capacity ceiling independent of what is currently online.
- **Dependencies**:
  - Same node-range parser path as `online`.
  - Any logic comparing `possible` vs `online` sets in topology construction/validation.
- **Integration role**:
  - Provides upper-bound node universe for this fixture, enabling tests where only a subset (`online`) is active.
- **Risks**:
  - Size/bitmap allocation mismatches for large ranges.
  - Confusion between “possible” and “online” semantics in downstream logic.
- **Study notes**:
  - Paired with `online`, this fixture captures a common kernel-model distinction: broad possible set, sparse active set.

