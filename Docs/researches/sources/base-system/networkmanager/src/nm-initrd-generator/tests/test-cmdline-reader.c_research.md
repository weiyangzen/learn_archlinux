# Research: sources/base-system/networkmanager/src/nm-initrd-generator/tests/test-cmdline-reader.c

Source group: `group-004095-66ef60a4c65e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/nm-initrd-generator/tests/meson.build`
- **Purpose:** Defines and registers unit test executables for `nm-initrd-generator` readers.
- **Important symbols/config:**
  - `test_units`: base tests (`test-dt-reader`, `test-ibft-reader`, `test-cmdline-reader`).
  - `enable_nbft`: conditionally appends `test-nbft-reader`.
  - Shared `c_args: test_c_flags`, `timeout: default_test_timeout`, and `test_script` runner with `test_args`.
- **Dependencies:** Links against broad NM internal/core libs (`libnmi_core`, `libnm_core_impl`, `libnm_platform`, `libnm_systemd_shared`, etc.) and uses `libnm_core_public_dep`.
- **Integration role:** Central build glue; ensures parser tests run in Meson test pipeline and inherit common test harness behavior.
- **Risks:** Tight coupling to many internal libs increases churn risk when link graph changes; conditional `enable_nbft` can hide regressions if disabled in some CI variants.
- **Study notes:** This file is the entry point for understanding which parser tests are expected in CI and which are feature-gated.

## `sources/base-system/networkmanager/src/nm-initrd-generator/tests/test-cmdline-reader.c`
- **Purpose:** Exhaustive behavioral test suite for kernel-cmdline parsing (`nmi_cmdline_reader_parse`) into `NMConnection` objects and global DNS/hostname outputs.
- **Important symbols/config:**
  - Helper macros: `_parse`, `_parse_cons`, `_parse_con`, `_parse_no_con`.
  - Coverage spans `ip=`, `nameserver=`, `bootdev=`, `BOOTIF=`, `rd.neednet`, `rd.route`, `rd.ethtool`, `rd.znet*`, `vlan=`, `bond=`, `bridge=`, `team=`, infiniband, iBFT selectors, DHCP tuning (`timeout`, retries, vendor-class, DSCP, client-id), global DNS (`rd.net.dns*`).
  - Frequent assertions on NM constants like `NMI_AUTOCONNECT_PRIORITY_CMDLINE`, `NMI_WAIT_DEVICE_TIMEOUT_MSEC`, `NMI_IP_REQUIRED_TIMEOUT_MSEC`.
  - `NMTST_EXPECT_NM_WARN` validates parse warnings for malformed input.
- **Dependencies:** GLib test/assert APIs, NM setting APIs, `nm-initrd-generator` parser API, NM test utils/verification helpers.
- **Integration role:** Serves as de facto executable spec of initrd cmdline grammar and merge/precedence semantics across connection types and option ordering.
- **Risks:**
  - Very large monolithic file; maintenance and review are hard.
  - Warning-message string matching is brittle to wording changes.
  - Implicit behavior dependencies (ordering/“last wins”) are encoded in tests; parser refactors can cause broad fallout.
- **Study notes:** Best read by feature clusters (DHCP tuning, L2 constructs, firmware inputs, s390/znet, validation/error paths). `main()` test registration list is a good capability index.

## `sources/base-system/networkmanager/src/nm-initrd-generator/tests/test-dt-reader.c`
- **Purpose:** Tests device-tree/OpenFirmware reader (`nmi_dt_reader_parse`) using fixture sysfs trees.
- **Important symbols/config:**
  - `test_read_dt_ofw`: OFW path with auto IPv4/IPv6 and DHCP hostname.
  - `test_read_dt_slof`: SLOF/tftp-like static IPv4 + disabled IPv6 + wired speed/duplex assertions.
  - `test_read_dt_none`: verifies no connection returned for non-DT fixture.
- **Dependencies:** NM core settings APIs, `nmi_dt_reader_parse`, NM test verification helpers.
- **Integration role:** Validates firmware-provided network bootstrap config ingestion outside cmdline path.
- **Risks:** Small scenario set; may miss edge cases in DT property variants.
- **Study notes:** Good compact reference for expected DT-to-connection mapping defaults.

## `sources/base-system/networkmanager/src/nm-initrd-generator/tests/test-ibft-reader.c`
- **Purpose:** Tests iBFT parser/update flow from sysfs tables into NM connections.
- **Important symbols/config:**
  - `read_connection()` helper: `nmi_ibft_read` + NIC lookup by MAC + `nmi_ibft_update_connection_from_nic`.
  - Scenarios: DHCP/static IPv4, VLAN iBFT, mixed fixture with IPv6 presence, malformed IP/gateway/DNS error paths.
  - Confirms firmware autoconnect priority (`NMI_AUTOCONNECT_PRIORITY_FIRMWARE`), VLAN shaping, DNS/gateway/address translation.
- **Dependencies:** iBFT parser APIs, NM setting APIs, GLib hash/object/error handling, NM test utils.
- **Integration role:** Guards firmware-based iSCSI boot networking interpretation and error handling.
- **Risks:** MAC-keyed lookup assumptions and fixture dependence; partial-path testing (focuses on NIC-derived connection update, less on broader merge context).
- **Study notes:** `g_test_add_data_func` malformed-fixture tests are key for parser robustness expectations.

## `sources/base-system/networkmanager/src/nm-initrd-generator/tests/test-nbft-reader.c`
- **Purpose:** Tests NBFT reader (`nmi_nbft_reader_parse`) for IPv4/IPv6 static/dhcp/auto and VLAN outputs.
- **Important symbols/config:**
  - Helpers: `find_connection_for_mac`, `verify_connection`, `verify_ipv4*`, `verify_ipv6*`, `count_nm_conn`, `free_connections`.
  - Checks connection typing (wired vs VLAN), MAC matching, firmware autoconnect priority, address/gateway/prefix behavior, and hostname extraction.
  - Includes multi-HFI and VLAN-per-MAC cases.
- **Dependencies:** NBFT parser API, NM connection/setting APIs, NM test utilities.
- **Integration role:** Newer firmware-table validation path (NBFT) complementary to iBFT, ensuring generated initrd profiles are consistent with firmware metadata.
- **Risks:** Heavy reliance on fixture datasets and MAC-based matching; potential blind spots for malformed NBFT/error scenarios (mostly positive-path assertions here).
- **Study notes:** Helper structure is clean and reusable; this file is a concise map of expected NBFT semantics in NM.

