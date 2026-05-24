# Research: sources/virtualization-containers/podman/test/compose/ipam_set_ip/docker-compose.yml

Source group: `group-034816-ac9723bf6266`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/test/compose/ipam_set_ip/docker-compose.yml`

**Purpose**
- Defines a minimal Compose scenario to verify static IP and MAC assignment through Podman Compose networking with custom IPAM.

**Important symbols / configuration**
- `services.test.image: alpine`: lightweight test container base.
- `services.test.mac_address: 32:b5:b2:55:48:72`: explicit L2 address expectation.
- `services.test.networks.net1.ipv4_address: 10.123.0.253`: explicit static IPv4 assignment.
- `services.test.command: ["top"]` + `tty: true`: keeps container running for inspection.
- `networks.net1.driver: bridge`: user-defined bridge network.
- `networks.net1.ipam.config.subnet: 10.123.0.0/24`: subnet enabling static allocation validation.

**Dependencies**
- Compose parser/runtime compatible with Podman test harness behavior.
- Podman network stack supporting bridge + IPAM + static IP + static MAC options.
- Alpine image availability.

**Integration role**
- Acts as the fixture input for the corresponding test script, which inspects resulting container network settings.

**Risks / edge cases**
- Hardcoded IP/MAC could collide if test environment reuses same subnet/MAC space.
- Network name used at runtime may be project-prefixed, so assertions depend on predictable Compose project naming.
- Behavior may differ across Podman/CNI/netavark backends or Compose spec support levels.

**Study notes**
- Good example of how static container addressing is expressed in Compose for Podman-focused tests.
- Useful for tracing translation from Compose YAML into `podman container inspect` network fields.

---

### FILE: `sources/virtualization-containers/podman/test/compose/ipam_set_ip/tests.sh`

**Purpose**
- Validates that the container created from the compose fixture receives the exact configured IPv4 and MAC values.

**Important symbols / configuration**
- `ctr_name="ipam_set_ip-test-1"`: expected runtime container name.
- Inspect format for IP:
  - `{{ .NetworkSettings.Networks.ipam_set_ip_net1.IPAddress }}`
- Inspect format for MAC:
  - `{{ .NetworkSettings.Networks.ipam_set_ip_net1.MacAddress }}`
- `is "$output" ... "$testname : ..."`: test harness assertion helper comparing command output to expected literals.

**Dependencies**
- Podman CLI with Go-template inspect formatting.
- Test harness conventions providing:
  - command execution capturing into `$output`
  - `is` assertion function
  - `$testname` context variable
- Container/network naming convention matching compose project (`ipam_set_ip_net1`).

**Integration role**
- Runtime verifier paired with the compose fixture; checks Podman’s compose/network translation correctness.

**Risks / edge cases**
- Brittle to naming changes (project name/container index/network key path).
- Assumes deterministic single-container naming (`...-1`).
- Assumes inspect field paths remain stable across Podman versions.

**Study notes**
- Demonstrates direct, low-level validation strategy via `podman container inspect` rather than connectivity tests.
- Shows exact inspect paths needed for per-network IP/MAC assertions in Podman-based compose tests.

