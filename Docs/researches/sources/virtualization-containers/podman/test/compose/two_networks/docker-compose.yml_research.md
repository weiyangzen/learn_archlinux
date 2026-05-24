# Research: sources/virtualization-containers/podman/test/compose/two_networks/docker-compose.yml

Source group: `group-034824-b3de3e08d909`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/test/compose/two_networks/Readme.md`

**Purpose**
- Documents the intent of the test: verify a container can be attached to more than one network in a compose scenario.

**Important symbols/configuration**
- Validation command checks `len .NetworkSettings.Networks` from `podman container inspect`.
- Expected value is `2`.

**Dependencies**
- Requires a running container created by this test scenario (`con1` service instance).
- Depends on Podman inspect Go-template support.

**Integration role**
- Serves as human-facing contract for what the test should prove and how to validate it quickly.

**Risks**
- Container name in README uses `two_networks_con1_1` (underscores), while test script uses `two_networks-con1-1` (hyphens), which may confuse manual validation if naming behavior changes.

**Study notes**
- Core assertion is count-based (`2`) rather than interface-level details, so it checks attachment presence, not traffic behavior.

---

## `sources/virtualization-containers/podman/test/compose/two_networks/docker-compose.yml`

**Purpose**
- Defines the compose fixture for the test: one service attached to two user-defined networks.

**Important symbols/configuration**
- `version: '3'`
- Service `con1`:
  - `image: alpine`
  - `command: top` (keeps container alive for inspection)
  - `networks: [net1, net2]`
- Top-level networks:
  - `net1:`
  - `net2:`

**Dependencies**
- Needs `alpine` image availability.
- Relies on compose-to-podman network provisioning and project-name prefixing (e.g., `two_networks_net1`).

**Integration role**
- Input data for the compose test harness; establishes expected runtime network topology consumed by `tests.sh`.

**Risks**
- Minimal network definitions test only attachment, not custom IPAM/options.
- Behavior may vary if compose naming rules or project name derivation changes.

**Study notes**
- This is a focused regression fixture: single container, dual network membership, no extra variables.

---

## `sources/virtualization-containers/podman/test/compose/two_networks/tests.sh`

**Purpose**
- Implements automated assertions for dual-network attachment after compose deployment.

**Important symbols/configuration**
- `ctr_name="two_networks-con1-1"`
- Assertions:
  - `podman container inspect ... '{{len .NetworkSettings.Networks}}'` then `is "$output" "2"`
  - `podman container inspect ... '{{.NetworkSettings.Networks}}'` then `like "$output" "two_networks_net1"` and `like "$output" "two_networks_net2"`

**Dependencies**
- Requires podman test framework helpers (`is`, `like`, `$output`, `$testname`) from surrounding harness.
- Requires container already created/running under expected name.
- Depends on inspect output containing prefixed network names.

**Integration role**
- Machine-enforced verification stage for this compose fixture; converts scenario intent into pass/fail checks in CI.

**Risks**
- String matching against inspect output can be brittle if formatting or naming conventions change.
- Hardcoded container/project naming may fail under altered compose project-name logic.

**Study notes**
- Test uses both structural check (network count) and semantic check (specific network names), giving better coverage than count-only validation.

