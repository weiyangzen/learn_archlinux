# Research: sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-dt/firmware/devicetree/base/chosen/bootp-response

Source group: `group-004125-d1576141335a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-dt/firmware/devicetree/base/chosen/bootp-request`
- Purpose: Binary BOOTP/DHCP request fixture representing firmware-provided network boot state.
- Important symbols/configuration: Encodes `xid=0x3ee590f8`, client MAC `ac:7f:3e:e5:d8:18`, DHCP magic cookie, option `53=3` (DHCPREQUEST), option `60="OLPC"`, option `54=10.11.5.19`, option `50=10.43.2.3`.
- Dependencies: BOOTP/DHCP wire format conventions; this is raw test data, not parsed directly by structured helpers.
- Integration role: Present in fake `/chosen` tree for realism; current `nmi_dt_reader_parse()` does not decode this blob.
- Risks: Fixture can drift from parser behavior because parser only checks `bootp-response` existence, not this request content.
- Study notes: Good sample for future parser expansion if BOOTP option extraction is ever added.

## FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-dt/firmware/devicetree/base/chosen/bootp-response`
- Purpose: Binary BOOTP/DHCP reply fixture indicating successful DHCP provisioning.
- Important symbols/configuration: BOOTREPLY (`op=2`), `yiaddr=10.43.2.3`, `siaddr=10.38.5.13`, boot file `pxelinux.0`, options include `53=5` (DHCPACK), netmask `255.255.255.0`, router `10.43.2.254`, DNS `10.38.5.26` + `10.11.5.19`, domain `brq.redhat.com`.
- Dependencies: Same BOOTP/DHCP binary format dependency as above.
- Integration role: Critical only by presence; `nmi_dt_reader_parse()` flips to BOOTP mode if `/chosen/bootp-response` exists.
- Risks: Content is effectively unvalidated by parser; corrupted/contradictory bytes would not affect current test outcome.
- Study notes: This file is the BOOTP-mode trigger in `tests/test-dt-reader.c` (`/initrd/dt/ofw` path).

## FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-dt/firmware/devicetree/base/chosen/bootpath`
- Purpose: Open Firmware bootpath string used as primary parse input.
- Important symbols/configuration: `"/ethernet:10.0.0.1,/tftpboot/vmlinux\0"`; device node is `/ethernet`, trailing tokens model TFTP boot arguments.
- Dependencies: Parsed by `nmi_dt_reader_parse()` tokenization logic (`:` split then `,` split).
- Integration role: Mandatory; missing `bootpath` returns `NULL` connection.
- Risks: Token-order assumptions are strict; unusual bootpath layouts can change whether static fields are interpreted.
- Study notes: This file links `/chosen` to `/base/ethernet/*` MAC properties.

## FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-dt/firmware/devicetree/base/chosen/broadcast-ip`
- Purpose: Stores broadcast address bytes (`255.255.255.255`).
- Important symbols/configuration: Raw 4-byte IPv4 value.
- Dependencies: Would require IP property parsing if consumed.
- Integration role: Not read by current `nmi_dt_reader_parse()`.
- Risks: Dead fixture data can imply unsupported behavior to readers.
- Study notes: Included for firmware completeness, not for current assertions.

## FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-dt/firmware/devicetree/base/chosen/client-ip`
- Purpose: Encodes client IPv4 `10.43.2.3`.
- Important symbols/configuration: 4-byte IP property compatible with `dt_get_ipaddr_property()`.
- Dependencies: Used only in non-BOOTP branch.
- Integration role: In this fixture set, ignored because `bootp-response` presence forces BOOTP mode.
- Risks: Static-IP path is untested here despite valid bytes being present.
- Study notes: Relevant for contrasting with `sysfs-dt-tftp` static/manual test case.

## FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-dt/firmware/devicetree/base/chosen/client-name`
- Purpose: Firmware client hostname string.
- Important symbols/configuration: `"demiurge\0"`.
- Dependencies: Read by `dt_get_property()` and mapped to `NM_SETTING_IP_CONFIG_DHCP_HOSTNAME`.
- Integration role: Directly influences resulting NM IPv4/IPv6 DHCP hostname in BOOTP mode.
- Risks: NUL-termination and encoding assumptions are implicit.
- Study notes: Asserted in `test_read_dt_ofw()` as expected DHCP hostname.

## FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-dt/firmware/devicetree/base/chosen/domain-name`
- Purpose: DHCP/firmware domain name (`brq.redhat.com`).
- Important symbols/configuration: NUL-terminated string.
- Dependencies: None in current reader.
- Integration role: Not consumed by `nmi_dt_reader_parse()`.
- Risks: Could be mistaken as active input because same value also exists inside `bootp-response` options.
- Study notes: Another realism fixture currently outside parser scope.

## FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-dt/firmware/devicetree/base/chosen/gateway-ip`
- Purpose: Encodes gateway IPv4 `10.43.2.254`.
- Important symbols/configuration: 4-byte IP suitable for `dt_get_ipaddr_property()`.
- Dependencies: Static/manual config path only.
- Integration role: Ignored in this BOOTP-enabled fixture.
- Risks: Manual path behavior can regress unnoticed in this test set.
- Study notes: Complements `client-ip` and `netmask-ip` for non-DHCP scenarios.

## FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-dt/firmware/devicetree/base/chosen/name`
- Purpose: Node name marker (`"chosen\0"`).
- Important symbols/configuration: Devicetree metadata string.
- Dependencies: None in parser logic.
- Integration role: Informational only; not read.
- Risks: None functionally, but can distract during trace/debug as “important-looking” unused data.
- Study notes: Standard devicetree convention fixture.

## FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-dt/firmware/devicetree/base/chosen/netmask-ip`
- Purpose: Encodes subnet mask `255.255.255.0`.
- Important symbols/configuration: 4-byte IPv4 mask.
- Dependencies: Non-BOOTP branch computes prefix via `nm_ip4_addr_netmask_to_prefix()`.
- Integration role: Unused in this BOOTP fixture.
- Risks: Presence may hide that BOOTP mode bypasses mask/prefix derivation entirely.
- Study notes: Useful reference when validating static-IP conversion to prefix length.

## FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-dt/firmware/devicetree/base/chosen/root-path`
- Purpose: Placeholder root-path property (single NUL byte).
- Important symbols/configuration: Empty string.
- Dependencies: None currently.
- Integration role: Not parsed by `nmi_dt_reader_parse()`.
- Risks: If future code expects non-empty root-path, this fixture won’t cover it.
- Study notes: Indicates intentional “unset” semantics.

## FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-dt/firmware/devicetree/base/chosen/server-ip`
- Purpose: Intended server IP property, but encoded as 3 bytes (`0a 26 05`), not a valid IPv4/IPv6 length.
- Important symbols/configuration: Malformed length relative to `nm_utils_addr_family_from_size()`.
- Dependencies: Would be rejected by `dt_get_ipaddr_property()` if consulted.
- Integration role: Currently not read at all, so malformed content is inert.
- Risks: Silent bad fixture could become a latent failure if parser later starts consuming `server-ip`.
- Study notes: Good canary for validating strict length checks when extending parser coverage.

## FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-dt/firmware/devicetree/base/chosen/tftp-file`
- Purpose: Boot filename provided separately as `"pxelinux.0\0"`.
- Important symbols/configuration: Matches boot file inside BOOTP reply `file` field.
- Dependencies: None in current reader.
- Integration role: Not consumed; parser uses neither this property nor BOOTP `file` payload today.
- Risks: Duplicate source-of-truth with `bootp-response` can diverge unnoticed.
- Study notes: Useful for future logic that wants deterministic boot artifact extraction.

## FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-dt/firmware/devicetree/base/chosen/vendor-options`
- Purpose: Placeholder for vendor-specific options (empty/NUL).
- Important symbols/configuration: Empty payload.
- Dependencies: None currently.
- Integration role: Unused by parser and tests.
- Risks: No coverage for vendor option handling.
- Study notes: Signals reserved extension point rather than active configuration.

