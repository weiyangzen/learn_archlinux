# Research: sources/base-system/iwd/autotests/testAP/dhcp/APConfig.ap

Source group: `group-003383-93546abc8686`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/autotests/testAP/dhcp/APConfig.ap`

**Purpose**
Defines a test AP profile for iwd autotests, including WPA passphrase and static IPv4/DHCP server behavior for AP mode.

**Important symbols / configuration**
- `[Security]`
  - `Passphrase=password123`: PSK used by clients in test.
- `[IPv4]`
  - `Address=192.168.1.1`: AP interface IP.
  - `Gateway=192.168.1.1`: DHCP-advertised default route (self).
  - `Netmask=255.255.255.0`: /24 subnet mask.
  - `DNSList=192.168.1.1,192.168.1.2`: DNS servers handed to clients.
  - `LeaseTime=10`: very short DHCP lease (likely seconds in this test context), useful for lease churn tests.
  - `IPRange=192.168.1.3,192.168.1.100`: DHCP dynamic pool range.

**Dependencies**
- Consumed by iwd AP autotest machinery (parser/launcher for `.ap` test profiles).
- Depends on DHCP support being enabled in iwd test runtime (`EnableNetworkConfiguration=true` in companion config).
- Implicitly depends on clients/test scripts expecting these subnet and lease characteristics.

**Integration role**
Acts as the AP-side network contract for DHCP-focused test cases in `autotests/testAP/dhcp`, controlling what clients should receive and what assertions tests can make.

**Risks / edge cases**
- `LeaseTime=10` can introduce timing flakiness if test environment is slow or scheduler-jittery.
- `DNSList` includes `192.168.1.2`; if no DNS service exists there, connectivity/name-resolution checks may fail unless test expects fallback.
- Hardcoded subnet may collide with host/lab networking in poorly isolated test setups.

**Study notes**
- Compare with test scripts to confirm lease-time unit assumptions and expected renew behavior.
- Verify whether iwd validates `IPRange` against `Address/Netmask` or silently accepts inconsistent values (important for negative tests).

---

### `sources/base-system/iwd/autotests/testAP/dhcp/main.conf`

**Purpose**
Provides iwd daemon settings for the DHCP AP autotest environment, enabling deterministic scanning identity and internal network configuration features.

**Important symbols / configuration**
- `[Scan]`
  - `DisableMacAddressRandomization=true`: stabilizes MAC identity for repeatable test behavior.
- `[General]`
  - `EnableNetworkConfiguration=true`: enables iwd-managed L3/L4 configuration (required for DHCP/AP network config tests).
- `[IPv4]`
  - `APAddressPool=192.168.80.0/27`: global AP pool from which AP addresses/subnets may be allocated in AP mode tests.

**Dependencies**
- Parsed by iwd at startup in test harness.
- Interacts with per-AP profile (`APConfig.ap`) and AP creation logic.
- Depends on tests being written for iwd-managed config path rather than external DHCP/network manager.

**Integration role**
Sets global daemon behavior used by this test suite; especially important for reproducibility (no randomized scan MAC) and enabling AP IPv4 allocation logic.

**Risks / edge cases**
- Potential overlap/precedence ambiguity between global `APAddressPool=192.168.80.0/27` and AP profile using `192.168.1.0/24`; behavior depends on iwd precedence rules.
- Disabled MAC randomization improves determinism but weakens privacy assumptions if reused outside test context.
- Small `/27` pool may be exhausted in parallel AP tests if allocation is global and persistent across cases.

**Study notes**
- Confirm precedence: does explicit `APConfig.ap [IPv4] Address` override `APAddressPool` allocation?
- Check whether tests isolate daemon state between runs to avoid pool exhaustion/artifacts.

