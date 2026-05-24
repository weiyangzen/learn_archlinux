# Research: sources/virtualization-containers/moby/integration/service/testdata/TestDockerIngressChainPosition_docker_forward.golden

Source group: `group-032756-bdbea47b7de2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/integration/service/testdata/TestDockerIngressChainPosition_docker_forward.golden`

**Purpose**
- Golden test fixture for Moby integration tests, defining the expected `DOCKER-FORWARD` chain rule order in iptables output.
- Validates that `DOCKER-INGRESS` is placed first among Docker-managed forward subchains.

**Important symbols / configuration**
- `-N DOCKER-FORWARD`: declares the chain.
- Ordered jumps in `DOCKER-FORWARD`:
  1. `-j DOCKER-INGRESS`
  2. `-j DOCKER-CT`
  3. `-j DOCKER-INTERNAL`
  4. `-j DOCKER-BRIDGE`
- The ordering itself is the key configuration under test.

**Dependencies**
- Linux netfilter/iptables chain semantics.
- Moby networking setup logic that creates and populates Docker-specific chains.
- Integration test harness comparing runtime-generated rules against this golden file.

**Integration role**
- Acts as an assertion baseline in `TestDockerIngressChainPosition...`.
- Ensures swarm/ingress forwarding evaluation happens before other Docker forwarding paths.

**Risks**
- Rule-order drift in engine networking code will fail tests even if behavior is otherwise tolerated, so this is intentionally brittle.
- Differences across iptables backends (`iptables-legacy` vs `nft`) or formatting changes can create fixture churn.
- If chain names or insertion strategy change, fixture must be updated alongside code and test intent.

**Study notes**
- This file is a strict order contract, not just presence checking.
- Focus review on why ingress precedence is required (policy/packet path correctness) when interpreting test failures.
- When updating, verify corresponding runtime packet-flow expectations, not only textual diff alignment.

