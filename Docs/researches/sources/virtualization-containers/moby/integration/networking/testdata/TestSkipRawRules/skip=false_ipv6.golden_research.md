# Research: sources/virtualization-containers/moby/integration/networking/testdata/TestSkipRawRules/skip=false_ipv6.golden

Source group: `group-032744-8065230407d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/integration/networking/testdata/TestSkipRawRules/skip=false_ipv4.golden`
- **Purpose:** Golden fixture for `TestSkipRawRules` when raw-rule skipping is disabled (`skip=false`) on IPv4.
- **Important symbols/configuration:**  
  - `-P PREROUTING ACCEPT`, `-P OUTPUT ACCEPT` set default chain policies.  
  - `-A PREROUTING -d 192.168.0.2/32 ! -i docker0 -j DROP` blocks packets to container IP unless ingress is via `docker0`.  
  - `-A PREROUTING -d 127.0.0.1/32 ! -i lo -p tcp --dport 8080 -j DROP` protects loopback-published TCP port from non-loopback ingress.
- **Dependencies:** Linux netfilter/iptables behavior, Docker bridge interface naming (`docker0`), loopback interface (`lo`), deterministic rule rendering.
- **Integration role:** Expected raw-table snapshot used by integration tests to verify daemon/network stack installs anti-spoof/protection rules when skip is off.
- **Risks:** Fixture can become brittle if interface names, test IPs, or rule formatting/order change across environments or iptables versions.
- **Study notes:** This file shows two distinct protections: container-address isolation and localhost-port pinning.

### `sources/virtualization-containers/moby/integration/networking/testdata/TestSkipRawRules/skip=false_ipv6.golden`
- **Purpose:** IPv6 golden fixture for `skip=false`.
- **Important symbols/configuration:**  
  - Same base policies (`PREROUTING`, `OUTPUT` = `ACCEPT`).  
  - `-A PREROUTING -d fd30:1159:a755::2/128 ! -i docker0 -j DROP` mirrors IPv4 container-address ingress restriction for IPv6.
- **Dependencies:** ip6tables/netfilter IPv6 path, Docker bridge semantics, stable test IPv6 address literal.
- **Integration role:** Confirms equivalent raw-rule enforcement exists for IPv6 when skipping is disabled.
- **Risks:** Potential parity drift vs IPv4 behavior (notably no loopback-port rule shown here); failures may occur with IPv6-disabled hosts or differing ip6tables backends.
- **Study notes:** Useful for checking IPv4/IPv6 symmetry and intentional asymmetry in localhost handling.

### `sources/virtualization-containers/moby/integration/networking/testdata/TestSkipRawRules/skip=true_ipv4.golden`
- **Purpose:** Golden fixture for IPv4 when raw-rule skipping is enabled (`skip=true`).
- **Important symbols/configuration:** Only default policies are present; no `PREROUTING` drop rules.
- **Dependencies:** Test harness logic that toggles skip behavior and captures effective raw table output.
- **Integration role:** Negative/absence assertion: verifies Docker does **not** inject protective raw rules under skip mode.
- **Risks:** Security posture changes if skip is misapplied in production-like configs; test may miss accidental partial rule insertion if only exact fixture compare is used.
- **Study notes:** Direct contrast target against `skip=false_ipv4.golden`.

### `sources/virtualization-containers/moby/integration/networking/testdata/TestSkipRawRules/skip=true_ipv6.golden`
- **Purpose:** IPv6 counterpart of skip-enabled golden fixture.
- **Important symbols/configuration:** Default `PREROUTING`/`OUTPUT` accept policies only; no IPv6 drop rule insertion.
- **Dependencies:** ip6tables capture path and skip-flag propagation into IPv6 rule programming logic.
- **Integration role:** Confirms skip behavior consistently suppresses raw-rule creation for IPv6 too.
- **Risks:** Same as IPv4 skip=true: can hide missing protections if skip is unintentionally active; backend differences may still affect baseline rendering.
- **Study notes:** Pair with `skip=false_ipv6.golden` to validate strict on/off behavior for IPv6 rule management.

