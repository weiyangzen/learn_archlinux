# Research: sources/virtualization-containers/qemu/tests/rocker/bridge-vlan-stp

Source group: `group-036906-a0a79b8eadfe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/rocker/README`
- **Purpose:** Minimal test-suite entry note; declares external prerequisite and how to run the suite.
- **Important symbols/configuration:** Requires `simp` (Simple Network Simulator) from the linked GitHub repo; instructs running `all`.
- **Dependencies:** Hard dependency on external `simp` tooling not vendored here.
- **Integration role:** Acts as the only top-level operator guidance for the rocker test folder.
- **Risks:** No version pin for `simp`; behavior may drift with upstream changes.
- **Study notes:** Treat this file as contract for test environment bootstrap; verify `simp` CLI compatibility first.

### `sources/virtualization-containers/qemu/tests/rocker/all`
- **Purpose:** Sequential test runner for rocker scenarios.
- **Important symbols/configuration:** Executes `./port`, `./bridge`, `./bridge-stp`, `./bridge-vlan`, `./bridge-vlan-stp`; exits on first failure.
- **Dependencies:** Shell + executable test scripts in same directory.
- **Integration role:** Suite orchestrator; defines canonical execution order and pass/fail reporting.
- **Risks:** Fail-fast hides later regressions; no cleanup trap if interrupted.
- **Study notes:** Use this file to map scenario coverage quickly; each subscript is an independently runnable case.

### `sources/virtualization-containers/qemu/tests/rocker/bridge`
- **Purpose:** Validates basic 2-port Linux bridge forwarding over rocker switch ports.
- **Important symbols/configuration:**  
  - Topology lifecycle: `simp destroy/create/start` with `tut.dot`.  
  - Bridge setup: `ip link add br0 type bridge`, enslave `sw1p1/sw1p2`.  
  - Bridge tuning: `default_pvid=0`, disable `learning` and `flood` on both ports.  
  - Addressing: bridge `11.0.0.3/24`, hosts `11.0.0.1/24`, `11.0.0.2/24`.
- **Dependencies:** `simp`, `ip`, `bridge`, `ifconfig`, sysfs bridge attributes, sudo in guests.
- **Integration role:** Baseline L2 bridging test before STP/VLAN variants.
- **Risks:** Uses legacy `ifconfig`; fixed `sleep 10` and polling can be flaky/slow.
- **Study notes:** Disabling learning/flooding suggests reliance on hardware/offload behavior under test rather than normal software bridge defaults.

### `sources/virtualization-containers/qemu/tests/rocker/bridge-stp`
- **Purpose:** Validates bridge convergence behavior when STP is enabled.
- **Important symbols/configuration:** Same as `bridge` plus `brctl stp br0 on`; initial ping expected to fail (`if success -> exit 1`), then repeated delayed ping checks.
- **Dependencies:** Adds dependency on `brctl` (bridge-utils).
- **Integration role:** Exercises temporal behavior (blocked-to-forwarding transition), not just steady-state reachability.
- **Risks:** Timing-sensitive (`sleep 10` loops) and may be brittle across environments/CPU load.
- **Study notes:** The “must fail first, then pass later” pattern is the key assertion of STP state progression.

### `sources/virtualization-containers/qemu/tests/rocker/bridge-vlan`
- **Purpose:** Validates VLAN-aware bridging across two rocker ports.
- **Important symbols/configuration:**  
  - `vlan_filtering=1`, `default_pvid=0` on `br0`.  
  - Add VLAN `57` on both switch ports via `bridge vlan add`.  
  - Hosts create subinterfaces with `vconfig add sw1p1 57` and assign `11.0.0.1/24`, `11.0.0.2/24`.
- **Dependencies:** `vconfig` (legacy VLAN tooling), bridge VLAN support in kernel/userspace.
- **Integration role:** Adds tagged VLAN path coverage on top of bridge baseline.
- **Risks:** Legacy `vconfig`/`ifconfig` usage may fail on minimal modern images; only positive-path ping test.
- **Study notes:** Setting `default_pvid=0` avoids implicit untagged VLAN membership, making VLAN behavior explicit.

### `sources/virtualization-containers/qemu/tests/rocker/bridge-vlan-stp`
- **Purpose:** Combined validation of VLAN filtering and STP convergence.
- **Important symbols/configuration:** Merges `bridge-vlan` config with `brctl stp br0 on`; initial ping must fail, then repeated success checks after sleeps.
- **Dependencies:** Union of STP and VLAN script dependencies (`brctl`, `bridge`, `vconfig`, sysfs knobs).
- **Integration role:** Highest-complexity scenario in this set; ensures feature interaction works, not just isolated features.
- **Risks:** Most timing-sensitive script here; multiple moving parts increase flake probability.
- **Study notes:** Useful as regression sentinel for interactions between STP state machine and VLAN-aware forwarding.

### `sources/virtualization-containers/qemu/tests/rocker/port`
- **Purpose:** Smoke test for basic per-port L3 connectivity without bridging.
- **Important symbols/configuration:**  
  - Switch ports assigned distinct subnets: `sw1p1=11.0.0.1/24`, `sw1p2=12.0.0.1/24`.  
  - Hosts: `h1=11.0.0.2/24`, `h2=12.0.0.2/24`.  
  - Ping each host to its corresponding switch port IP.
- **Dependencies:** `simp`, `ifconfig`, `ping`, guest sudo.
- **Integration role:** Foundational test for port bring-up; run first in `all`.
- **Risks:** Asymmetric explicit error check (`if $? -eq 1`) may miss non-1 failure codes.
- **Study notes:** Good first diagnostic when full suite fails, since it isolates bridge/STP/VLAN complexity out.

### `sources/virtualization-containers/qemu/tests/rocker/tut.dot`
- **Purpose:** Defines simulated topology consumed by `simp create`.
- **Important symbols/configuration:** Graph with `sw1` connected to `h1..h4` via `swp1..swp4`; graph attrs include `hostidtype="hostname"`, `version`, `date`; edges `notify="log"`.
- **Dependencies:** Graphviz/DOT-style parser inside `simp`.
- **Integration role:** Shared testbed definition for all scripts; scripts currently use subset of links (`h1`, `h2` primarily).
- **Risks:** Static topology/date metadata may become stale; unused nodes (`h3`, `h4`) can confuse newcomers.
- **Study notes:** Logical naming mismatch (`swp*` in DOT vs `sw1p*` in commands) is resolved by simulator mapping; worth confirming in `simp` docs if extending tests.

