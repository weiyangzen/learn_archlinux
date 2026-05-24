# Research: sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-ipaddr/firmware/ibft/ethernet0/secondary-dns

Source group: `group-004114-93373c2918ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-ipaddr/firmware/ibft/ethernet0/gateway`
- **Purpose:** Test fixture value for iBFT Ethernet gateway (`192.168.35.254`).
- **Important symbols/config:** IPv4 default gateway candidate.
- **Dependencies:** Consumed by nm-initrd-generator test logic that reads mocked `/firmware/ibft/...` sysfs files.
- **Integration role:** Provides a valid peer network parameter while the test focuses on invalid local IP (`ip-addr` file).
- **Risks:** If parser rejects this too, test could fail for the wrong reason and hide the intended bad-IP branch.
- **Study notes:** Pair with `subnet-mask` and `prefix-len` to confirm fixture consistency assumptions in tests.

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-ipaddr/firmware/ibft/ethernet0/index`
- **Purpose:** Interface index fixture (`0`) for `ethernet0`.
- **Important symbols/config:** Numeric device slot/index identifier.
- **Dependencies:** Any iBFT device enumeration code in test path.
- **Integration role:** Anchors this directory as one interface instance in synthetic firmware data.
- **Risks:** Index semantics may differ across implementations; hardcoded `0` can mask ordering edge cases.
- **Study notes:** Check whether tests rely on numeric sort/order or just presence.

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-ipaddr/firmware/ibft/ethernet0/ip-addr`
- **Purpose:** Core negative-test input (`aa.bb.cc.dd`) to represent malformed IP address text.
- **Important symbols/config:** Non-parseable dotted string in place of valid IPv4.
- **Dependencies:** IP parsing/validation logic in nm-initrd-generator iBFT ingestion path.
- **Integration role:** Drives the `sysfs-bad-ipaddr` scenario; expected to trigger reject/fallback behavior.
- **Risks:** If validation is too permissive or error handling regresses, bad values may propagate into generated config.
- **Study notes:** This is the pivotal file for the test intent; verify expected assertion specifically ties to this parse failure.

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-ipaddr/firmware/ibft/ethernet0/mac`
- **Purpose:** Fixture MAC address (`00:33:21:98:b9:f0`) for interface identity.
- **Important symbols/config:** Standard 6-byte colon-separated MAC.
- **Dependencies:** Device matching or profile generation paths that key on MAC.
- **Integration role:** Keeps interface identity valid so test isolates bad IP handling.
- **Risks:** If parser normalizes/filters MAC differently, failures may be misattributed.
- **Study notes:** Confirm whether this value is referenced in expected output or only used internally.

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-ipaddr/firmware/ibft/ethernet0/origin`
- **Purpose:** Origin metadata (`1`) for iBFT-provided config source.
- **Important symbols/config:** Numeric origin flag (exact enum meaning not shown in this snippet).
- **Dependencies:** Parser logic that may gate behavior based on origin/source type.
- **Integration role:** Supplies realistic firmware metadata alongside network fields.
- **Risks:** Unknown enum mapping could alter control flow if test harness interprets `1` specially.
- **Study notes:** Resolve enum definition in source when deeper analysis is needed; current snippet alone cannot decode semantics.

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-ipaddr/firmware/ibft/ethernet0/prefix-len`
- **Purpose:** CIDR prefix fixture (`22`).
- **Important symbols/config:** Netmask length equivalent to `255.255.252.0`.
- **Dependencies:** Net config builder parsing numeric prefix lengths.
- **Integration role:** Provides valid subnet metadata independent of the malformed host IP.
- **Risks:** Duplicate subnet encoding (`prefix-len` + `subnet-mask`) can create precedence ambiguity in code paths.
- **Study notes:** Useful for checking whether parser prioritizes one representation when both exist.

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-ipaddr/firmware/ibft/ethernet0/primary-dns`
- **Purpose:** Primary DNS fixture (`10.16.255.2`).
- **Important symbols/config:** Valid IPv4 resolver address.
- **Dependencies:** DNS parsing/serialization in initrd connection generation.
- **Integration role:** Ensures non-IP-address fields remain usable in negative test context.
- **Risks:** If overall profile creation aborts on bad local IP, DNS may never be exercised.
- **Study notes:** Check whether expected test outcome keeps/drops DNS entries on partial parse failure.

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-ipaddr/firmware/ibft/ethernet0/secondary-dns`
- **Purpose:** Secondary DNS fixture (`10.16.255.3`).
- **Important symbols/config:** Additional resolver endpoint.
- **Dependencies:** Multi-DNS handling logic.
- **Integration role:** Supports testing list handling when multiple resolvers are present.
- **Risks:** Ordering or dedup logic bugs may appear only with multiple entries.
- **Study notes:** Compare with primary DNS behavior in generated output/assertions.

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-ipaddr/firmware/ibft/ethernet0/subnet-mask`
- **Purpose:** Legacy subnet mask fixture (`255.255.252.0`).
- **Important symbols/config:** Dotted-decimal mask equivalent to `/22`.
- **Dependencies:** Mask parser and mask-to-prefix conversion (if implemented).
- **Integration role:** Complements `prefix-len` to keep fixture realistic for firmware-derived configs.
- **Risks:** Conflicts between mask and prefix may be under-tested if always consistent in fixtures.
- **Study notes:** In this case it is internally consistent with `prefix-len=22`, which helps isolate bad `ip-addr`.

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-ipaddr/firmware/ibft/ethernet0/vlan`
- **Purpose:** VLAN fixture (`0`), likely indicating untagged/default VLAN.
- **Important symbols/config:** Numeric VLAN ID placeholder.
- **Dependencies:** VLAN parsing logic in iBFT import path.
- **Integration role:** Keeps VLAN dimension explicit in fixture without introducing extra complexity.
- **Risks:** Interpretation of `0` may differ (unset vs explicit ID), potentially affecting branch coverage.
- **Study notes:** Check parser docs/code for whether `0` is treated as “none” or a special sentinel.

