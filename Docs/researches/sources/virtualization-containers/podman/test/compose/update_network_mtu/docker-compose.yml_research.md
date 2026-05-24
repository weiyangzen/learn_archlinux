# Research: sources/virtualization-containers/podman/test/compose/update_network_mtu/docker-compose.yml

Source group: `group-034825-be11b12e9ad2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/test/compose/update_network_mtu/docker-compose.yml`

**Purpose**
- Compose fixture for a Podman test validating network option propagation (MTU, bridge iface name, macvlan mode) when bringing up services/networks.

**Important symbols / configuration**
- `version: '3.7'`: Compose schema version used by test fixture.
- Service `nginx`:
  - `image: alpine` (minimal container image for setup-only testing).
  - `ports: 8000:5000`.
  - Attached to two networks: `default` and `macvlan_net`.
- Network `default`:
  - `driver: bridge`.
  - `driver_opts`:
    - `com.docker.network.bridge.name: docker0`
    - `com.docker.network.driver.mtu: 9000`
- Network `macvlan_net`:
  - `driver: macvlan`
  - `driver_opts.mode: bridge`
  - IPAM subnet/gateway: `192.168.20.0/24`, `192.168.20.1`.

**Dependencies**
- Podman Compose compatibility with Docker-style network keys (`com.docker.network.*`).
- Host networking support for `bridge` and `macvlan` drivers.
- Test harness that creates networks with project-prefixed names.

**Integration role**
- Acts as input artifact for the paired `tests.sh` assertions; expected to produce networks whose inspected properties match declared driver options.

**Risks / edge cases**
- Hardcoded bridge interface name `docker0` may conflict with host reality or permissions.
- `macvlan` often requires elevated privileges/capabilities and suitable host NIC setup.
- Large MTU `9000` can fail on hosts/NICs not configured for jumbo frames.
- Port mapping is likely incidental; may introduce avoidable conflicts in constrained CI environments.

**Study notes**
- This fixture intentionally mixes two network drivers to verify option handling across distinct network backends.
- The option keys are Docker-namespace keys, useful for checking Podman Compose translation behavior.

---

### `sources/virtualization-containers/podman/test/compose/update_network_mtu/tests.sh`

**Purpose**
- Post-compose validation script asserting that created Podman networks reflect expected options from the compose file.

**Important symbols / checks**
- `podman network inspect --format=... update_network_mtu_default` then `like "$output" "9000"`:
  - Verifies MTU was set on default bridge network.
- Inspect `update_network_mtu_default` for `.NetworkInterface` and assert `docker0`:
  - Verifies bridge interface naming option applied.
- Inspect `update_network_mtu_macvlan_net` for `.Options.mode` and assert `bridge`:
  - Verifies macvlan mode option applied.
- `like` and `$output` imply shared test framework conventions (assertion helper + captured command output).

**Dependencies**
- Podman CLI with Go-template inspect formatting.
- Test harness providing `like`, `$output`, `$testname`, and command execution/capture.
- Prior step that created networks with names:
  - `update_network_mtu_default`
  - `update_network_mtu_macvlan_net`

**Integration role**
- Serves as targeted regression checks for compose-network option translation in Podman test suite.

**Risks / edge cases**
- Assertions are substring-based; may pass on noisy/ambiguous output.
- Relies on exact network naming convention from compose project/test harness.
- If inspect output shape changes across Podman versions, templates may break.

**Study notes**
- The script validates only selected fields (MTU, iface, mode), not full network state.
- Test naming indicates focus is “update network MTU,” but coverage also includes bridge interface and macvlan mode correctness.

