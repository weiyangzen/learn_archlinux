# Research: sources/virtualization-containers/libvirt/tests/virresctrldata/resctrl-skx-twocaches.schemata

Source group: `group-032232-627fc9b65a7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virresctrldata/resctrl-amd.schemata`
- **Purpose:** Test fixture for AMD-style `resctrl` schemata parsing/format handling in libvirt tests.
- **Important symbols/config:**  
  - `L3:` entries for cache IDs `0,2,4,...,14`, all masks `0000`.  
  - `MB:` same IDs, each `2048` (memory bandwidth control value).
- **Dependencies:** Depends on Linux `resctrl` schemata grammar (`RESOURCE:domain=value;...`) and libvirt test code that reads these fixtures.
- **Integration role:** Exercises handling of non-contiguous/even-numbered domain IDs and simultaneous `L3` + `MB` resources.
- **Risks:** All-zero cache masks can represent edge/sentinel input; if code assumes non-zero masks, behavior may diverge from production.
- **Study notes:** Compare with other AMD fixtures or expected parsed-output files to confirm `2048` semantics (percentage-like vs platform unit abstraction in test logic).

### `sources/virtualization-containers/libvirt/tests/virresctrldata/resctrl-cdp.schemata`
- **Purpose:** Fixture for Cache Data Prioritization (CDP) mode, where code/data masks are split.
- **Important symbols/config:**  
  - `L3CODE:0=00ffc;1=0ff00`  
  - `L3DATA:0=00000;1=03fff`
- **Dependencies:** Requires parser support for CDP resource names (`L3CODE`, `L3DATA`) in addition to plain `L3`.
- **Integration role:** Validates that libvirt test path handles dual-resource representation for same cache level/domains.
- **Risks:** CODE/DATA overlap and zero DATA mask on domain `0` are edge patterns; weak validation could accept invalid combinations silently.
- **Study notes:** Check whether tests assert relationship constraints between `L3CODE` and `L3DATA` masks or only syntax parsing.

### `sources/virtualization-containers/libvirt/tests/virresctrldata/resctrl-mba_MBps.schemata`
- **Purpose:** Fixture targeting MBA-in-MBps mode behavior.
- **Important symbols/config:**  
  - `L2:` many domains (`0-11`, `64-75`) all `0000`.  
  - `L3:0=0000;1=0000`.  
  - `MB:0=4294967295;1=4294967295` (max 32-bit unsigned value).
- **Dependencies:** Parser must support multi-resource schemata, large domain lists, and very large `MB` numeric values.
- **Integration role:** Stress/edge input for numeric bounds and mixed `L2/L3/MB` parsing under MBps-style semantics.
- **Risks:** `4294967295` can overflow signed/int-limited paths; sparse high domain IDs (`64+`) may break assumptions of compact indexing.
- **Study notes:** Verify downstream data types for bandwidth values and whether test expectations explicitly guard against truncation.

### `sources/virtualization-containers/libvirt/tests/virresctrldata/resctrl-skx-twocaches.schemata`
- **Purpose:** Fixture for Skylake-X-like two-cache-domain `L3` layout.
- **Important symbols/config:** `L3:0=001;1=000` (two domains with different masks).
- **Dependencies:** Basic `L3` schemata parsing with multiple domain assignments.
- **Integration role:** Minimal case for multi-domain handling (one non-zero, one zero).
- **Risks:** If code treats zero mask as invalid/empty instead of explicit config, test behavior can differ across parser versions.
- **Study notes:** Useful comparator against single-domain SKX fixture to isolate domain-list handling differences.

### `sources/virtualization-containers/libvirt/tests/virresctrldata/resctrl-skx.schemata`
- **Purpose:** Minimal Skylake-X-style single-domain `L3` fixture.
- **Important symbols/config:** `L3:0=70f`.
- **Dependencies:** Core `resctrl` `L3` parser path.
- **Integration role:** Baseline/simple positive case for single resource + single domain.
- **Risks:** None obvious beyond hexadecimal mask interpretation consistency.
- **Study notes:** Good control sample when debugging failures in more complex fixtures.

### `sources/virtualization-containers/libvirt/tests/virresctrldata/resctrl.schemata`
- **Purpose:** Generic/default multi-domain `L3` schemata fixture.
- **Important symbols/config:** `L3:0=000ff;1=000f0`.
- **Dependencies:** Standard `L3` grammar with semicolon-separated domain assignments.
- **Integration role:** Canonical multi-domain sample likely used as a common parsing regression fixture.
- **Risks:** Potential ambiguity if parser normalizes leading zeros differently than test expectations.
- **Study notes:** Compare with parser output normalization rules (string-preserving vs numeric reformatting).

