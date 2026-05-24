# Research: sources/base-system/networkmanager/src/nm-initrd-generator/tests/nbft-ipv6-auto/firmware/acpi/tables/NBFT-ipv6-noip+disc

Source group: `group-004098-bb5a164cdea4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/nbft-ipv6-auto/firmware/acpi/tables/NBFT-auto-ipv6`

- **Purpose**: Binary NBFT fixture for the IPv6-auto test set; exercises the parser path where an IPv6 address is present and gets translated into a manual IPv6 NetworkManager profile (not DHCP/auto).
- **Important symbols/configuration (observed)**: `NBFT` signature; OEM-like marker `BOCHS BXPCFACP`; UEFI firmware-volume path string; initiator NQN `nqn.2014-08.org.nvmexpress:uuid:70b1e81e-4ceb-4f86-b709-57d1079e201a`; host-like string `nvmepoc-sles15-sp5`; port `4420`; subsystem NQN `nqn.2022-12.de.suse.mwilck:zeus.vagrant-nvmet.subsys04`.
- **Dependencies**: Parsed through `libnvme` (`nvme_nbft_read`) and then mapped by `nmi-nbft-reader` logic for IP-family/method selection and connection normalization.
- **Integration role**: In `/initrd/nbft/ipv6-auto`, this file is expected to produce the connection for MAC `52:54:00:9e:20:1a` with IPv6 manual `fd09:9a46:b5c1:1ff:5054:ff:fe9e:201a/64` and IPv4 disabled.
- **Risks**: Because this is a raw binary fixture, accidental byte edits can silently change parser behavior; also the expected behavior depends on libnvme’s NBFT decode semantics, so library changes can alter test outcomes without source changes here.
- **Study notes**: Useful to validate the “IPv6 present + non-DHCP indicators => manual IPv6” branch in parser behavior.

## FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/nbft-ipv6-auto/firmware/acpi/tables/NBFT-dhcp-ipv6`

- **Purpose**: Binary NBFT fixture for the IPv6 DHCP/auto interpretation path.
- **Important symbols/configuration (observed)**: `NBFT`; `BOCHS BXPC`; firmware-volume path string; initiator NQN `nqn.2014-08.org.nvmexpress:uuid:a1b759e3-035d-4777-b3cc-1754b8b819b9`; hostname-like `nvmeof-sles`; port `4420`; subsystem NQN `nqn.2022-12.org.nvmexpress.boot.poc:bremer.vagrant-nvmet.subsys02`.
- **Dependencies**: Same `libnvme` decode + `nmi-nbft-reader` DHCP detection (`dhcp_override`, `ip_origin==3`, or DHCP server address validity).
- **Integration role**: In `/initrd/nbft/ipv6-auto`, this file is expected to yield MAC `52:54:00:b8:19:b9` with IPv6 method `auto` and IPv4 disabled.
- **Risks**: DHCP interpretation is heuristic because not all NBFT transport flags are exposed by libnvme; behavior could differ across firmware/libnvme versions.
- **Study notes**: This fixture is the counterpoint to `NBFT-auto-ipv6`, confirming that IPv6 in NBFT can map to `auto` when DHCP-origin cues exist.

## FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/nbft-ipv6-auto/firmware/acpi/tables/NBFT-ipv6-noip+disc`

- **Purpose**: Binary NBFT fixture for an IPv6 “no explicit host IP + discovery-oriented” scenario that should still produce an IPv6 auto profile.
- **Important symbols/configuration (observed)**: `NBFT`; OEM/model marker `DELL  PE_SC3`; discovery NQN `nqn.2014-08.org.nvmexpress.discovery`; discovery URI `nvme+tcp://[4321:BBBB::1]:4420/`; UUID-like initiator NQN; port `4420`.
- **Dependencies**: Same parser stack; behavior depends on how `libnvme` populates HFI fields when discovery data exists and host IP data is absent/minimal.
- **Integration role**: In `/initrd/nbft/ipv6-auto`, expected to produce MAC `40:a6:b7:c0:8a:c9` with IPv6 `auto` and IPv4 disabled.
- **Risks**: Highest ambiguity fixture in this set: embedded discovery strings are clear, but raw-byte meaning for missing-IP fields is opaque without decoded struct dumps; this can mask regressions if assumptions in libnvme change.
- **Study notes**: Good fixture for ensuring parser resilience when firmware provides discovery endpoints but incomplete direct addressing data.

**Cross-file integration anchor**: These three binaries are consumed together by `/initrd/nbft/ipv6-auto` assertions in [test-nbft-reader.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/nm-initrd-generator/tests/test-nbft-reader.c:305) and mapped via IPv6/DHCP logic in [nmi-nbft-reader.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/nm-initrd-generator/nmi-nbft-reader.c:97).

