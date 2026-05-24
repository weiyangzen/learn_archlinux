# Research: sources/virtualization-containers/libvirt/tests/networkxml2xmlupdateout/dhcp6host-routed-network-another-range.xml

Source group: `group-029732-96e59ad507c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/networkxml2xmlupdateout/dhcp6host-routed-network-another-range.xml`
- **Purpose:** Expected output fixture for routed network update tests with dual-stack DHCP host entries and static routes.
- **Important symbols/configuration:** `forward mode='route'` on `eth1`; bridge `virbr1`; IPv4 DHCP range plus static hosts; IPv6 DHCP static `host` entries using mixed `id`/`name`; IPv4+IPv6 `<route>`.
- **Dependencies:** Libvirt network XML parser/formatter; dnsmasq-style DHCP host semantics; route serialization.
- **Integration role:** Verifies update pipeline preserves/normalizes routed network + DHCPv6 host data while keeping route records.
- **Risks:** File name suggests “another-range” but content matches other range fixture; potential duplicate/misnamed case reducing coverage.
- **Study notes:** Inspect paired input/expected files to confirm what update operation this fixture is meant to distinguish.

### `sources/virtualization-containers/libvirt/tests/networkxml2xmlupdateout/dhcp6host-routed-network-range.xml`
- **Purpose:** Baseline routed-network expected output with DHCPv4 range and DHCPv6 host mappings.
- **Important symbols/configuration:** Same core elements as previous file; notable IPv6 host `id` forms (`DUID`-like and shorter forms), plus named/unnamed hosts.
- **Dependencies:** Same libvirt network XML round-trip logic and DHCPv6 host-ID validation paths.
- **Integration role:** Regression anchor for route-mode network XML updates affecting DHCP sections.
- **Risks:** Near-duplicate fixture can hide missing behavioral differentiation if both tests pass on identical output.
- **Study notes:** Compare with “another-range” test driver to see intended branch condition.

### `sources/virtualization-containers/libvirt/tests/networkxml2xmlupdateout/nat-network-dns-hosts-modified.xml`
- **Purpose:** Expected NAT network output after DNS host records are modified.
- **Important symbols/configuration:** `forward mode='nat'` on `eth0`; `<domain name='example.com'/>`; `<dns forwardPlainNames='no'>` with reordered/changed hostnames and mixed IPv4/IPv6 host IPs.
- **Dependencies:** DNS host-record update logic and deterministic XML emission order.
- **Integration role:** Checks host replacement/edit behavior in `<dns><host>` blocks.
- **Risks:** Hostname case/content changes (`Another`) may be normalization-sensitive.
- **Study notes:** Focus on whether update matches by IP, hostname set, or record identity.

### `sources/virtualization-containers/libvirt/tests/networkxml2xmlupdateout/nat-network-dns-more-hosts.xml`
- **Purpose:** Fixture for adding more DNS host entries to a NAT network.
- **Important symbols/configuration:** Adds extra IPv6-like host IP `f0:d::f0:d`; retains duplicate hostname `pudding` across two IPs; shared names across IPv4/IPv6 hosts.
- **Dependencies:** DNS host insertion logic; duplicate-name handling.
- **Integration role:** Validates coexistence of multiple A/AAAA-like mappings and stable output ordering.
- **Risks:** Duplicate hostnames can be ambiguous for consumers if test expectations don’t enforce intended behavior.
- **Study notes:** Useful for understanding allowed many-to-many hostname/IP mappings in libvirt DNS XML.

### `sources/virtualization-containers/libvirt/tests/networkxml2xmlupdateout/nat-network-dns-srv-record.xml`
- **Purpose:** Expected output for a single DNS SRV record in NAT network config.
- **Important symbols/configuration:** `<dns><srv .../></dns>` with explicit service/protocol/domain/target/port/priority/weight; network also carries multi-`<ip>` family entries.
- **Dependencies:** SRV element parse/format support and default handling for optional attributes.
- **Integration role:** Baseline SRV serialization test before multi-record/optional-field permutations.
- **Risks:** Target `"."` (root target) must be preserved exactly; parser may mis-handle as empty/invalid.
- **Study notes:** Compare with `...srv-records.xml` for optional field behavior.

### `sources/virtualization-containers/libvirt/tests/networkxml2xmlupdateout/nat-network-dns-srv-records.xml`
- **Purpose:** Expected output for multiple SRV records with varied optional attributes.
- **Important symbols/configuration:** Mix of records missing `domain`, `port`, `priority`, or `weight`; includes duplicate `service='name'` with different domain.
- **Dependencies:** SRV schema validation, optional-attribute serialization, record ordering.
- **Integration role:** Stress test for SRV list updates and non-uniform record forms.
- **Risks:** Optional-field defaults can drift across versions, causing fragile output diffs.
- **Study notes:** Good fixture to infer which SRV attrs are truly optional in libvirt’s XML model.

### `sources/virtualization-containers/libvirt/tests/networkxml2xmlupdateout/nat-network-dns-txt-modify-ok.xml`
- **Purpose:** Expected output after successful DNS TXT record modification.
- **Important symbols/configuration:** Single `<txt name='example' value='modified example'/>` under `<dns>`.
- **Dependencies:** TXT record update path and value escaping/round-trip.
- **Integration role:** Verifies targeted TXT mutation without disturbing other network sections.
- **Risks:** Tests only one TXT record; may not catch multi-record conflict behavior.
- **Study notes:** Pair with `...txt-none.xml` and `...txt-records.xml` for add/remove/update matrix.

### `sources/virtualization-containers/libvirt/tests/networkxml2xmlupdateout/nat-network-dns-txt-none.xml`
- **Purpose:** Expected NAT output when no DNS TXT records (and no `<dns>` block) remain.
- **Important symbols/configuration:** Entire `<dns>` section absent; DHCP and IP sections unchanged.
- **Dependencies:** Logic that prunes empty DNS container during updates.
- **Integration role:** Ensures cleanup behavior (removal of empty XML nodes) is correct.
- **Risks:** Some serializers keep empty `<dns/>`; this fixture enforces full omission.
- **Study notes:** Useful to detect normalization policy differences between parser versions.

### `sources/virtualization-containers/libvirt/tests/networkxml2xmlupdateout/nat-network-dns-txt-records.xml`
- **Purpose:** Expected output with multiple DNS TXT records present.
- **Important symbols/configuration:** Two TXT entries (`snowman`, `example`) under `<dns>`.
- **Dependencies:** TXT list insertion/order logic.
- **Integration role:** Baseline for multi-TXT serialization and update diffing.
- **Risks:** Order sensitivity may cause brittle tests if internal representation changes.
- **Study notes:** Check whether record identity is key-based (`name`) or tuple-based (`name`,`value`).

### `sources/virtualization-containers/libvirt/tests/networkxml2xmlupdateout/nat-network-forward-ifaces.xml`
- **Purpose:** Fixture for NAT forward-interface list updates.
- **Important symbols/configuration:** `<forward dev='eth47' mode='nat'>` with two `<interface>` entries (`eth47`, `eth1`); includes large SRV list.
- **Dependencies:** Forwarding interface list management and consistency between `forward@dev` and child interfaces.
- **Integration role:** Validates add/update of outbound interfaces while preserving rest of network XML.
- **Risks:** Potential inconsistency if `forward@dev` diverges from interface list semantics.
- **Study notes:** Compare with `nat-network-no-forward-ifaces.xml` to understand null vs explicit-list behavior.

### `sources/virtualization-containers/libvirt/tests/networkxml2xmlupdateout/nat-network-host-updated.xml`
- **Purpose:** Expected output after updating a DHCP host’s static IPv4 assignment.
- **Important symbols/configuration:** First host IP changed to `192.168.122.47`; range unchanged.
- **Dependencies:** DHCP host match-and-rewrite logic (likely keyed by MAC/name).
- **Integration role:** Confirms in-place host update rather than delete/reinsert side effects.
- **Risks:** No explicit collision check shown; updated IP could overlap range/other host in broader scenarios.
- **Study notes:** Good fixture to track identity rules used when editing host entries.

### `sources/virtualization-containers/libvirt/tests/networkxml2xmlupdateout/nat-network-hosts.xml`
- **Purpose:** Expected output with an additional DHCP host entry.
- **Important symbols/configuration:** Third host `m.example.com` with MAC `00:16:3e:77:f0:0d` and IP `.12`.
- **Dependencies:** DHCP host append behavior and deterministic ordering.
- **Integration role:** Tests host-add operation in NAT network XML update flow.
- **Risks:** Ordering assumptions can break if implementation sorts by key rather than insertion.
- **Study notes:** Compare to `nat-network-one-host.xml` and `nat-network-no-range.xml` for host list edge cases.

### `sources/virtualization-containers/libvirt/tests/networkxml2xmlupdateout/nat-network-no-forward-ifaces.xml`
- **Purpose:** Expected output when NAT forwarding has no explicit interface/device binding.
- **Important symbols/configuration:** `<forward mode='nat'/>` only; no `dev` and no child `<interface>`.
- **Dependencies:** Forward element normalization and optional-attribute pruning.
- **Integration role:** Ensures update logic can remove interface constraints cleanly.
- **Risks:** Runtime behavior may differ significantly from explicit-interface configs; test is syntax-focused only.
- **Study notes:** Key fixture for optional forward interface semantics.

### `sources/virtualization-containers/libvirt/tests/networkxml2xmlupdateout/nat-network-no-hosts.xml`
- **Purpose:** Expected output where DNS host list has been reduced (network-level DHCP block absent in this fixture).
- **Important symbols/configuration:** `domain example.com`; `dns forwardPlainNames='no'`; remaining hosts are one IPv4 singleton and two shared-name mappings.
- **Dependencies:** DNS host deletion logic.
- **Integration role:** Verifies selective host removal from DNS mappings without disturbing remaining records.
- **Risks:** Ambiguity in “no-hosts” filename vs still-present DNS hosts may confuse maintenance.
- **Study notes:** Name likely refers to removed specific hosts from source case, not empty host list.

### `sources/virtualization-containers/libvirt/tests/networkxml2xmlupdateout/nat-network-no-range.xml`
- **Purpose:** Expected output with DHCP static hosts but no dynamic `<range>`.
- **Important symbols/configuration:** `<dhcp>` contains only `<host>` entries.
- **Dependencies:** DHCP range removal logic and allowance for static-only DHCP config.
- **Integration role:** Confirms serializer accepts valid host-only DHCP block.
- **Risks:** Some backends may expect range for DHCP service; runtime mismatch not covered here.
- **Study notes:** Useful edge case for static assignment-only deployments.

### `sources/virtualization-containers/libvirt/tests/networkxml2xmlupdateout/nat-network-one-host.xml`
- **Purpose:** Expected output after reducing DHCP host list to a single host.
- **Important symbols/configuration:** Only `b.example.com` remains; range retained.
- **Dependencies:** Host deletion/filtering logic.
- **Integration role:** Tests minimal non-empty host list behavior.
- **Risks:** If deletion keyed incorrectly, wrong host could survive; fixture enforces exact survivor.
- **Study notes:** Pair with `nat-network-hosts.xml` for add/remove symmetry.

### `sources/virtualization-containers/libvirt/tests/networkxml2xmlupdateout/nat-network.xml`
- **Purpose:** Core NAT network expected output fixture with DNS SRV, DHCP range/hosts, and multi-family IPs.
- **Important symbols/configuration:** NAT on `eth1`; six SRV records; DHCP range + 2 static hosts; extra IPv4/IPv6 subnet declarations.
- **Dependencies:** Broad network XML formatting across forward, DNS, DHCP, and IP sections.
- **Integration role:** Canonical baseline for many update-out variants in this directory.
- **Risks:** High coupling baseline; small formatting changes can fan out to many test failures.
- **Study notes:** Treat as reference “steady state” when diffing specialized fixtures.

### `sources/virtualization-containers/libvirt/tests/networkxml2xmlupdateout/openvswitch-net-modified.xml`
- **Purpose:** Expected output for modified Open vSwitch-backed bridged network with portgroups.
- **Important symbols/configuration:** `forward mode='bridge'`; global `virtualport type='openvswitch'`; portgroups `bob` (default), `alice`, `native`; VLAN trunks with tags and `nativeMode='tagged'`.
- **Dependencies:** OVS virtualport parsing, portgroup VLAN trunk schema, profile parameter serialization.
- **Integration role:** Validates portgroup mutation/update behavior in OVS network XML.
- **Risks:** Mixed explicit/implicit `virtualport type` across groups can expose normalization inconsistencies.
- **Study notes:** Check whether absent type in `alice` should inherit global OVS type by design.

### `sources/virtualization-containers/libvirt/tests/networkxml2xmlupdateout/openvswitch-net-more-portgroups.xml`
- **Purpose:** Fixture for adding extra OVS portgroups and changing VLAN tag sets.
- **Important symbols/configuration:** New `alison` portgroup with multiple tags; `alice` tags differ from modified variant; all trunked.
- **Dependencies:** Portgroup list insertion and deterministic ordering.
- **Integration role:** Ensures multiple portgroup updates serialize correctly with per-group virtualport parameters.
- **Risks:** Tag list order and group order may be fragile if implementation sorts differently.
- **Study notes:** Compare with `...without-alice.xml` to confirm add/remove semantics by group name.

### `sources/virtualization-containers/libvirt/tests/networkxml2xmlupdateout/openvswitch-net-without-alice.xml`
- **Purpose:** Expected output after removing one portgroup (`alice`) from OVS network.
- **Important symbols/configuration:** Remaining groups: `bob` (default) and `native`; VLAN configs retained.
- **Dependencies:** Portgroup deletion logic keyed by name.
- **Integration role:** Validates clean removal without affecting surviving portgroup attributes.
- **Risks:** If default-group handling is buggy, deletion could accidentally alter `default='yes'` placement.
- **Study notes:** Good negative case for orphan cleanup after group deletion.

