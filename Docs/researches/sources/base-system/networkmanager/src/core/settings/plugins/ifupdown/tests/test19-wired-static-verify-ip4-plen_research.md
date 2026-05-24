# Research: sources/base-system/networkmanager/src/core/settings/plugins/ifupdown/tests/test19-wired-static-verify-ip4-plen

Source group: `group-003985-7daf84389d93`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/ifupdown/tests/meson.build`
- **Purpose:** Builds and registers the `ifupdown` parser test binary.
- **Important symbols/config:** `executable('test-ifupdown', ...)`, dependency `libNetworkManagerTest_dep`, `c_args: test_c_flags`, `link_with: libnms_ifupdown_core`, and `test(..., args: test_args + [exe.full_path()])`.
- **Dependencies:** Meson test harness + NetworkManager test/core libraries.
- **Integration role:** Connects `test-ifupdown.c` into the project-wide test runner.
- **Risks/study notes:** Build/link failures here can hide parser regressions by preventing test execution.

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/ifupdown/tests/test-ifupdown.c`
- **Purpose:** Main regression suite for `ifupdown` config parsing and conversion into `NMConnection`.
- **Important symbols/config:** `_connection_from_if_block`, `_connection_first_from_parser`, `Expected*` helper structs, `compare_expected_to_ifparser`, `init_ifparser_with_file`, and `g_test_add_func(...)` registrations.
- **Dependencies:** GLib test/assert APIs, NetworkManager core/test helpers, `nms-ifupdown-interface-parser.h`, `nms-ifupdown-parser.h`.
- **Integration role:** Verifies low-level parse tree behavior (block/key preservation) and higher-level NM setting mapping (IPv4/IPv6 addressing, DNS, searches).
- **Risks/study notes:**  
  - Assertions are strict and order-sensitive, so parser output order changes can break tests even if semantically equivalent.  
  - Test names use `/ifupdate/...` (likely legacy typo), but stable paths matter for CI filters.

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/ifupdown/tests/test1`
- **Purpose:** Validates that stray content before first stanza is ignored.
- **Important symbols/config:** Starts with invalid standalone `address ...`, then valid `auto` + `iface`.
- **Dependencies:** Consumed by `test1_ignore_line_before_first_block`.
- **Integration role:** Guards parser resilience to preamble noise.
- **Risks/study notes:** Prevents accidental creation of malformed blocks from orphan lines.

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/ifupdown/tests/test11`
- **Purpose:** Tests wrapped multi-word value where continuation line is not indented.
- **Important symbols/config:** `pre-up /sbin/ifconfig \` + `eth0 up`.
- **Dependencies:** Used by `test11_complex_wrap`.
- **Integration role:** Ensures continuation handling preserves command text across lines.
- **Risks/study notes:** Mis-join could truncate or split hook commands.

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/ifupdown/tests/test12`
- **Purpose:** Tests line wrap that splits a token mid-word.
- **Important symbols/config:** `up ifup ppp0\` + `=dsl` expected to become `ifup ppp0=dsl`.
- **Dependencies:** Used by `test12_complex_wrap_split_word`.
- **Integration role:** Verifies token concatenation logic.
- **Risks/study notes:** Bad join behavior can alter script arguments.

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/ifupdown/tests/test13`
- **Purpose:** Checks tolerance for mixed tabs/spaces and trailing whitespace.
- **Important symbols/config:** `iface dsl	inet ppp`.
- **Dependencies:** Used by `test13_more_mixed_whitespace`.
- **Integration role:** Normalization coverage for real-world hand-edited files.
- **Risks/study notes:** Whitespace parser bugs often cause hard-to-debug stanza misses.

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/ifupdown/tests/test14`
- **Purpose:** Ensures `iface` block starts are detected under varied leading whitespace.
- **Important symbols/config:** Three `iface` lines with tabs/spaces combinations.
- **Dependencies:** Used by `test14_mixed_whitespace_block_start`.
- **Integration role:** Confirms stanza boundary recognition is robust.
- **Risks/study notes:** If indentation handling regresses, entire interface definitions may be skipped.

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/ifupdown/tests/test15`
- **Purpose:** Verifies trailing space at line end is ignored.
- **Important symbols/config:** `iface bnep0 inet static `.
- **Dependencies:** Used by `test15_trailing_space`.
- **Integration role:** Guards against superficial formatting affecting parse results.
- **Risks/study notes:** Prevents false parse differences from editor-added spaces.

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/ifupdown/tests/test16`
- **Purpose:** Tests parsing when final line has no trailing newline.
- **Important symbols/config:** Single `mapping eth0` line (EOF immediately after).
- **Dependencies:** Used by `test16_missing_newline`.
- **Integration role:** Ensures EOF handling does not drop last stanza.
- **Risks/study notes:** Common file-generation edge case.

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/ifupdown/tests/test17-wired-static-verify-ip4`
- **Purpose:** Input for IPv4 static conversion to `NMConnection`.
- **Important symbols/config:** `address`, dotted `netmask`, `dns-search`, `dns-nameservers`.
- **Dependencies:** Used by `test17_read_static_ipv4` and conversion helper `_connection_first_from_parser`.
- **Integration role:** Validates parser + mapper pipeline (ifupdown -> NM IP4 setting).
- **Risks/study notes:** Confirms netmask-to-prefix translation and DNS list parsing order.

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/ifupdown/tests/test18-wired-static-verify-ip6`
- **Purpose:** Input for IPv6 static/tunnel-style mapping checks.
- **Important symbols/config:** `iface ... inet6 v4tunnel`, IPv6 address/prefix, endpoint, IPv6 DNS/search domains.
- **Dependencies:** Used by `test18_read_static_ipv6`.
- **Integration role:** Exercises IPv6 path in conversion layer.
- **Risks/study notes:** Endpoint is present but not asserted in this test; potential untested mapping gap.

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/ifupdown/tests/test19-wired-static-verify-ip4-plen`
- **Purpose:** Verifies numeric prefix-length style `netmask` input.
- **Important symbols/config:** `netmask 8` instead of dotted mask.
- **Dependencies:** Used by `test19_read_static_ipv4_plen`.
- **Integration role:** Confirms alternate netmask representation handling.
- **Risks/study notes:** Prevents regressions where parser only accepts dotted decimal masks.

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/ifupdown/tests/test2`
- **Purpose:** Tests simple wrapped line for an `auto` stanza.
- **Important symbols/config:** `auto \` newline `lo`.
- **Dependencies:** Used by `test2_wrapped_line`.
- **Integration role:** Baseline continuation behavior for top-level directives.
- **Risks/study notes:** Failure would break multi-line interface lists.

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/ifupdown/tests/test20-source-stanza`
- **Purpose:** Tests `source` include-glob behavior.
- **Important symbols/config:** `source test20-source-stanza.eth*`.
- **Dependencies:** Pulls in `test20-source-stanza.eth0` and `.eth1`; validated by `test20_source_stanza`.
- **Integration role:** Ensures include expansion merges external stanzas.
- **Risks/study notes:** Sensitive to file discovery/path rules in parser implementation.

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/ifupdown/tests/test20-source-stanza.eth0`
- **Purpose:** Included fragment providing first interface definition.
- **Important symbols/config:** `auto eth0`, `iface eth0 inet dhcp`.
- **Dependencies:** Loaded via `source` from `test20-source-stanza`.
- **Integration role:** Part of include-merging test.
- **Risks/study notes:** Establishes expected ordering/content from globbed includes.

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/ifupdown/tests/test20-source-stanza.eth1`
- **Purpose:** Included fragment providing second interface definition.
- **Important symbols/config:** `auto eth1`, `iface eth1 inet dhcp`.
- **Dependencies:** Loaded via `source` from `test20-source-stanza`.
- **Integration role:** Confirms multiple includes are aggregated.
- **Risks/study notes:** Helps detect dropped/partial include processing.

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/ifupdown/tests/test21-source-dir-stanza`
- **Purpose:** Tests `source-directory` directive behavior.
- **Important symbols/config:** `source-directory test21-source-dir-stanza.d`.
- **Dependencies:** Used by `test21_source_dir_stanza`; actual directory content is external to this snippet.
- **Integration role:** Verifies directory-based include mechanism.
- **Risks/study notes:** Partial visibility here; expected output indicates only one `eth0` config is loaded.

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/ifupdown/tests/test22-duplicate-stanzas`
- **Purpose:** Validates duplicate `iface` stanzas are preserved as separate blocks.
- **Important symbols/config:** Two `iface br10` stanzas (`inet manual` and `inet auto`) with bridge keys (`bridge_ports`, `bridge_stp`, etc.).
- **Dependencies:** Used by `test22_duplicate_stanzas`.
- **Integration role:** Ensures parser does not collapse/overwrite duplicate interface definitions.
- **Risks/study notes:** Critical for configs relying on layered or redefined stanzas.

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/ifupdown/tests/test3`
- **Purpose:** Tests wrapped multi-line `allow-hotplug` with multiple interface args.
- **Important symbols/config:** Continuations for `eth0`, `wlan0`, `bnep0`.
- **Dependencies:** Used by `test3_wrapped_multiline_multiarg`.
- **Integration role:** Checks fan-out of multi-arg stanzas into multiple blocks.
- **Risks/study notes:** Incorrect continuation parsing may lose entries or join incorrectly.

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/ifupdown/tests/test4`
- **Purpose:** Confirms `allow-auto` synonym handling.
- **Important symbols/config:** `allow-auto eth0` expected as `auto eth0`.
- **Dependencies:** Used by `test4_allow_auto_is_auto`.
- **Integration role:** Compatibility behavior for legacy/variant directive names.
- **Risks/study notes:** Regression would break configs using synonym forms.

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/ifupdown/tests/test5`
- **Purpose:** Tests multi-argument `allow-hotplug` plus trailing space.
- **Important symbols/config:** `allow-hotplug eth0 wlan0 `.
- **Dependencies:** Used by `test5_allow_auto_multiarg`.
- **Integration role:** Verifies argument splitting and whitespace trimming.
- **Risks/study notes:** Ensures no phantom empty token from trailing space.

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/ifupdown/tests/test6`
- **Purpose:** Another whitespace-robustness case for `iface` parsing.
- **Important symbols/config:** Heavy leading/mixed whitespace around `iface lo inet loopback`.
- **Dependencies:** Used by `test6_mixed_whitespace`.
- **Integration role:** Reinforces tokenizer tolerance.
- **Risks/study notes:** Prevents misclassification of indented stanza headers.

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/ifupdown/tests/test7`
- **Purpose:** Validates over-long line is fully ignored.
- **Important symbols/config:** Single extremely long numeric line.
- **Dependencies:** Used by `test7_long_line` expecting zero blocks.
- **Integration role:** Protects parser limits/safety behavior.
- **Risks/study notes:** Avoids buffer/overflow-style issues and garbage block creation.

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/ifupdown/tests/test8`
- **Purpose:** Tests over-long line with continuation; should still be ignored entirely.
- **Important symbols/config:** Very long line ending with `\`, followed by extra lines including `allow-test`.
- **Dependencies:** Used by `test8_long_line_wrapped` expecting zero blocks.
- **Integration role:** Ensures overflow handling is not bypassed by continuation semantics.
- **Risks/study notes:** Important for parser hardening against malformed adversarial input.

### FILE: `sources/base-system/networkmanager/src/core/settings/plugins/ifupdown/tests/test9`
- **Purpose:** Tests wrapped key-value lines inside an `iface` block.
- **Important symbols/config:** Wrapped `address` and `netmask`, plus normal `broadcast` and `gateway`.
- **Dependencies:** Used by `test9_wrapped_lines_in_block`.
- **Integration role:** Validates multiline value assembly within block context.
- **Risks/study notes:** In-block continuation bugs directly affect generated IP configuration.

