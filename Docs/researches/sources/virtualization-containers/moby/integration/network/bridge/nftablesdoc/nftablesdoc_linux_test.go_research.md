# Research: sources/virtualization-containers/moby/integration/network/bridge/nftablesdoc/nftablesdoc_linux_test.go

Source group: `group-032735-24fc6e62fc8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/integration/network/bridge/nftablesdoc/index.md`
- **Purpose**: Top-level documentation index describing Docker Engine’s nftables behavior for bridge networking, with links to scenario-specific generated docs.
- **Important content/config**:
  - Explicit stability warning: nftables layout is **not** a stable external interface.
  - Generation note ties docs to `TestBridgeNftablesDoc` (test-driven doc generation + golden diffing).
  - IPv6 note: same pattern as IPv4 but separate tables (`ip docker-bridges` vs `ip6 docker-bridges`), so page focuses on IPv4.
  - Operational assumptions: tables recreated on daemon start; Docker uses `filter-FORWARD`, not `filter-INPUT`/`filter-OUTPUT`.
  - Scenario matrix links define expected coverage surface (new daemon, user-defined bridge modes, loopback publish, no userland proxy, no ICC, internal, routed, nat-unprotected, swarm).
- **Dependencies**: Depends on generated markdown artifacts under `generated/` and on the integration test pipeline that refreshes/validates them.
- **Integration role**: Human-facing entrypoint for understanding and reviewing nftables changes detected by integration tests.
- **Risks**:
  - Template-only changes may evade detection if generated rules don’t change (called out in note).
  - Docs can drift if scenarios/tests are updated but index links are not kept aligned.
- **Study notes**:
  - Treat this as a navigation + contract surface for reviewers, not as authoritative implementation logic.
  - Compare scenario list with test `index` in Go to detect missing coverage or stale docs.

### `sources/virtualization-containers/moby/integration/network/bridge/nftablesdoc/main_linux_test.go`
- **Purpose**: Test harness bootstrap for nftablesdoc integration tests (environment setup, tracing lifecycle, cleanup wiring).
- **Important symbols/configuration**:
  - Globals: `testEnv *environment.Execution`, `baseContext context.Context`.
  - `TestMain`:
    - Initializes tracing via `testutil.ConfigureTracing()`.
    - Creates execution environment with `environment.New(ctx)`.
    - Ensures Linux frozen images via `environment.EnsureFrozenImagesLinux`.
    - Prints environment and runs test suite (`m.Run()`), setting span status on failures.
    - Performs shutdown and exits with suite code.
  - `setupTest(t)`:
    - Starts per-test span from `baseContext`.
    - Applies `environment.ProtectAll` and per-test cleanup `testEnv.Clean`.
- **Dependencies**:
  - Internal test infra: `internal/testutil`, `internal/testutil/environment`.
  - Observability: OpenTelemetry (`otel`, `codes`).
  - Standard `testing`, `context`, `os`.
- **Integration role**: Shared lifecycle gate for linux nftables doc tests; ensures deterministic environment preconditions and traceability.
- **Risks**:
  - Hard failures use `panic` in setup path (intentional but abrupt).
  - Global mutable state (`testEnv`, `baseContext`) requires predictable single-process test orchestration.
- **Study notes**:
  - If downstream tests fail unexpectedly, first verify `EnsureFrozenImagesLinux` and environment printout.
  - Tracing status propagation here is key for CI observability of infra/setup failures.

### `sources/virtualization-containers/moby/integration/network/bridge/nftablesdoc/nftablesdoc_linux_test.go`
- **Purpose**: End-to-end generation and golden verification of Docker bridge nftables documentation by running real daemon/network/container scenarios.
- **Important symbols/configuration**:
  - Scenario model types:
    - `ctrDesc` (container name + `PortMap`)
    - `networkDesc` (bridge options: `gwMode`, `noICC`, `internal`, container list)
    - `section` (document file, daemon knobs, swarm toggle, networks)
  - Fixed address pools: `docNetworks`, `docGateways` (TEST-NET ranges for deterministic docs).
  - `index []section`: canonical scenario list mapping directly to generated markdown filenames.
  - `TestBridgeNftablesDoc`:
    - Skips when firewalld active, rootless mode, or firewall backend not nftables.
    - Builds per-section isolated host netns via `networking.NewL3Segment`/`AddHost`.
    - Runs subtests `gen_<name>` calling `runTestNet`.
  - `runTestNet`:
    - Optional daemon args (`--userland-proxy=false`, swarm advertise addr).
    - Starts daemon inside section netns with OTEL exporter disabled for shutdown reliability.
    - Creates bridge networks/containers (or swarm, currently stubbed/commented), captures nftables, renders template, writes bundle output, and `golden.Assert` vs `generated/<name>`.
  - `createBridgeNetworks`:
    - Applies IPAM, bridge name, IPv4 gateway mode (`nat` default), ICC/internal options.
    - Runs containers with exposed ports + port mappings.
  - `runNftables`:
    - Executes `nft -s list table ip docker-bridges`.
    - Normalizes one priority string for stable output.
    - Produces template data map: full ruleset (`Ruleset4`) plus per-block entries keyed by first line (`map ...`, `chain ...`).
  - `lines`:
    - Custom iterator until Go 1.24 `strings.Lines` available.
  - `generate`:
    - Parses `templates/<name>`, prepends generated-file header, executes template.
- **Dependencies**:
  - Moby internals: daemon harness, integration network/container helpers, bridge driver constants.
  - External libs: `vishvananda/netlink` (IPVS family check), `gotest.tools` (`assert`, `golden`, `skip`).
  - Go stdlib: template, filepath, netip, strings, etc.
- **Integration role**:
  - Serves as executable spec for Docker nftables behavior per scenario.
  - Couples runtime nftables extraction to versioned docs (`generated/`) and CI regressions.
- **Risks**:
  - High environment sensitivity: firewall backend, firewalld, rootless mode, kernel/netns behaviors.
  - Output normalization is narrow (single string replacement); upstream nft output format shifts may cause noisy diffs.
  - `section.swarm` path exists but practical swarm service creation is commented out, so swarm coverage appears incomplete despite index mention.
  - Assumes `len(section.networks) < len(docNetworks)`; scaling scenarios requires expanding deterministic pools.
- **Study notes**:
  - For doc diffs, inspect both raw nftables changes and matching template (`templates/<name>`) semantics.
  - Keep `index.md` scenarios and Go `index` list synchronized.
  - The per-block keying strategy in `runNftables` is central to template granularity; template breakages often trace to key mismatches after nft syntax changes.

