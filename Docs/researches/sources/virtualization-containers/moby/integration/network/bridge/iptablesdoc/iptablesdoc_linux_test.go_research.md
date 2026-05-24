# Research: sources/virtualization-containers/moby/integration/network/bridge/iptablesdoc/iptablesdoc_linux_test.go

Source group: `group-032732-d558c5884bd7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/integration/network/bridge/iptablesdoc/index.md`

- **Purpose**
  - Top-level documentation for Docker Engine bridge-driver iptables behavior, explicitly marked as **development-only** and unstable across releases.
  - Explains that docs are generated from integration tests (`TestBridgeIptablesDoc`) and then golden-diffed.

- **Important symbols/configuration**
  - References bridge driver chain cleanup in `configure` (permalink to `bridge_linux.go`).
  - Defines scenario matrix via links to generated markdown files (`new-daemon`, `usernet-portmap`, `swarm-portmap`, etc.).
  - States IPv6 rules mirror IPv4 pattern, so only IPv4 is shown.

- **Dependencies**
  - Depends on generated artifacts under `generated/`.
  - Depends conceptually on daemon/network/container setup logic in test code and template files.

- **Integration role**
  - Human-facing index tying generated scenario docs together.
  - Serves as a stability checkpoint: when generated iptables output changes, this ecosystem highlights rule drift and expected behavior changes.

- **Risks**
  - Not a stable interface: consumers must not treat rule structure/order as API.
  - Notes rule ordering may change after daemon restart due to network restore ordering.
  - firewalld reload can clear rules; daemon must rebuild via dbus handlers.

- **Study notes**
  - Key operational nuance: Docker mainly manipulates `filter-FORWARD`/NAT/RAW paths for bridge traffic; `INPUT`/`OUTPUT` are not primary for this flow.
  - Scenario list is the best entry point for comparing behavior deltas by feature toggle (ICC, routed mode, loopback publish, swarm ingress, etc.).

---

### FILE: `sources/virtualization-containers/moby/integration/network/bridge/iptablesdoc/iptablesdoc_linux_test.go`

- **Purpose**
  - End-to-end integration test that launches a daemon in isolated netns, creates bridge/swarm networking scenarios, captures iptables state, renders markdown from templates, and golden-compares output.

- **Important symbols/configuration**
  - `index []section`: canonical scenario manifest driving all generated docs (`name`, `noUserlandProxy`, `swarm`, per-network/container settings).
  - `docNetworks`/`docGateways`: fixed TEST-NET ranges for deterministic IPAM.
  - `iptCmds`: command map for filter/nat/raw table snapshots (`-L` and `-S` variants).
  - `runTestNet`: per-scenario orchestration (daemon args, swarm init, network/service creation, capture, render, golden assert).
  - `createBridgeNetworks` / `createServices`: scenario realization for standalone containers vs swarm services.
  - `runIptables`: zero counters, capture outputs, normalize packet/byte counts for CI flake reduction.
  - `generate`: template rendering with generated-file header.
  - Skips: firewalld active, rootless mode, nftables backend.

- **Dependencies**
  - Docker internal integration helpers: daemon lifecycle, network/container creation wrappers, environment/test utilities.
  - `vishvananda/netlink` for IPVS family detection (swarm ingress precondition).
  - `gotest.tools` (`assert`, `golden`, `poll`, `skip`).
  - Local `templates/` and `generated/` directories for render+comparison workflow.

- **Integration role**
  - Acts as a documentation integrity gate in CI: network behavior changes must be reflected in generated docs/templates.
  - Bridges runtime behavior (actual iptables state) and repository docs via reproducible generation path.

- **Risks**
  - Environmental sensitivity: firewall backend, firewalld state, IPVS presence, namespace networking can cause skips or behavior drift.
  - Golden approach can hide semantic regressions if templates are updated incorrectly.
  - Polling for swarm ingress readiness via `"RELATED"` string is heuristic (`TODO` indicates fragility).
  - Rule ordering non-determinism (especially across restore/restart) can create churn if not normalized.

- **Study notes**
  - Good example of “docs as tested artifacts”: markdown is not hand-maintained truth; runtime capture is.
  - Counter normalization (`rePacketByteCounts`) is a practical flake-control pattern for packet-sensitive snapshots.
  - Scenario manifest (`index`) is the fastest way to map feature flags to expected rule-shape changes.

---

### FILE: `sources/virtualization-containers/moby/integration/network/bridge/iptablesdoc/main_linux_test.go`

- **Purpose**
  - Test harness bootstrap for the iptablesdoc package: tracing setup, environment initialization, frozen image assurance, cleanup, and shared test context protection.

- **Important symbols/configuration**
  - Globals: `testEnv *environment.Execution`, `baseContext context.Context`.
  - `TestMain`: configures tracing, builds execution environment, ensures required frozen Linux images, runs tests, reports status, shuts down tracing, exits with test code.
  - `setupTest`: creates per-test span, calls `environment.ProtectAll`, registers cleanup via `testEnv.Clean`.

- **Dependencies**
  - Internal Docker test infra: `testutil`, `environment`.
  - OpenTelemetry (`otel`, `codes`) for tracing/status signaling.

- **Integration role**
  - Provides stable preconditions for `TestBridgeIptablesDoc` and related tests.
  - Centralizes lifecycle concerns (env setup/teardown, tracing) so scenario tests stay focused on networking behavior.

- **Risks**
  - Hard failure (`panic`) if environment init or frozen image checks fail; test suite won’t proceed.
  - Global shared state (`testEnv`, `baseContext`) requires disciplined test isolation (handled partly by `ProtectAll`/cleanup).

- **Study notes**
  - This file is infrastructure glue; behavior logic lives in `iptablesdoc_linux_test.go`.
  - If test flakes appear early, inspect environment/frozen-image setup here before debugging scenario logic.

