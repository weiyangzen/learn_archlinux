# Research: sources/virtualization-containers/moby/daemon/libnetwork/internal/resolvconf/testdata/TestRCTransformForLegacyNw/IPv4_localhost,_IPv6_routeable,_ipv6_disabled.golden

Source group: `group-032571-6bf20f6c9624`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../TestRCTransformForLegacyNw/IPv4_and_IPv6_localhost,_ipv6_disabled.golden`
- **Purpose:** Golden output for legacy-network resolv.conf transform when host nameservers are localhost-only and IPv6 support is disabled.
- **Key config/symbols:** Keeps only IPv4 Google defaults (`8.8.8.8`, `8.8.4.4`); metadata comments include `(legacy)`, `Used default nameservers.`, `Overrides: []`.
- **Dependencies/integration:** Consumed by `TestRCTransformForLegacyNw`; depends on paired scenario input and an IPv6-disabled execution path.
- **Risks/study notes:** Encodes policy that localhost resolvers are dropped in legacy mode and replaced by defaults; brittle to comment/whitespace formatting changes.

### FILE: `.../TestRCTransformForLegacyNw/IPv4_and_IPv6_localhost,_ipv6_enabled.golden`
- **Purpose:** Expected transform when localhost-only resolvers are present but IPv6 is enabled.
- **Key config/symbols:** Includes both IPv4 and IPv6 Google defaults (`2001:4860:4860::8888`, `::8844`) plus the same legacy/defaults metadata.
- **Dependencies/integration:** Verifies IPv6-enabled branch appends IPv6 fallback resolvers.
- **Risks/study notes:** Locks in a specific fallback set; if default resolver constants change, this golden must change in tandem.

### FILE: `.../TestRCTransformForLegacyNw/IPv4_localhost,_IPv6_routeable,_ipv6_disabled.golden`
- **Purpose:** Expected output when IPv4 nameserver is localhost but IPv6 nameserver is routable, with IPv6 disabled.
- **Key config/symbols:** Drops provided servers and uses only IPv4 defaults (`8.8.8.8`, `8.8.4.4`); marks `Used default nameservers.`
- **Dependencies/integration:** Validates that routable IPv6 is ignored when daemon/network path has IPv6 disabled.
- **Risks/study notes:** Important regression guard for mixed-family host configs; ensures no accidental IPv6 leakage into IPv4-only runtime.

### FILE: `.../TestRCTransformForLegacyNw/IPv4_localhost,_IPv6_routeable,_ipv6_enabled.golden`
- **Purpose:** Expected transform for mixed input (IPv4 localhost + routable IPv6) with IPv6 enabled.
- **Key config/symbols:** Retains only routable IPv6 (`fd3e:2d1a:1f5a::1`); no default fallback comment line.
- **Dependencies/integration:** Confirms transform prefers valid host-provided resolver over defaults when at least one acceptable resolver remains.
- **Risks/study notes:** Subtle asymmetry vs other defaults-based cases; useful for studying “keep valid entries first, fallback only when needed” policy.

### FILE: `.../TestRCTransformForLegacyNw/IPv4_localhost,_ipv6_disabled.golden`
- **Purpose:** Golden for IPv4-localhost-only host config with IPv6 disabled.
- **Key config/symbols:** Falls back to IPv4 Google defaults; includes `Used default nameservers.` and empty overrides.
- **Dependencies/integration:** Covers simplest localhost-rejection path in legacy resolver transform.
- **Risks/study notes:** Confirms loopback DNS is considered unusable for container legacy networking unless explicitly overridden.

### FILE: `.../TestRCTransformForLegacyNw/IPv4_localhost,_ipv6_enabled.golden`
- **Purpose:** Same localhost-only scenario as above, but with IPv6 enabled.
- **Key config/symbols:** Uses both IPv4 and IPv6 defaults; metadata indicates no user overrides.
- **Dependencies/integration:** Ensures IPv6 flag expands fallback candidate set.
- **Risks/study notes:** Good pair with previous file to isolate IPv6 toggle effects only.

### FILE: `.../TestRCTransformForLegacyNw/Override_nameservers.golden`
- **Purpose:** Validates explicit nameserver override behavior in legacy transform.
- **Key config/symbols:** Output exactly matches overridden loopback servers (`127.0.0.1`, `::1`); metadata says `Overrides: [nameservers]`.
- **Dependencies/integration:** Depends on test harness passing nameserver override options; bypasses default/fallback filtering behavior.
- **Risks/study notes:** Confirms override precedence is absolute; potential operational risk if users override with unusable resolvers.

### FILE: `.../TestRCTransformForLegacyNw/Routable_IPv4_and_IPv6,_ipv6_disabled.golden`
- **Purpose:** Expected output when host already has routable IPv4+IPv6 resolvers but IPv6 is disabled.
- **Key config/symbols:** Keeps only IPv4 routable resolver (`10.0.0.1`); no fallback/default marker.
- **Dependencies/integration:** Verifies family-based filtering without unnecessary fallback replacement.
- **Risks/study notes:** Ensures daemon-level IPv6 disable is enforced even when host config is dual-stack.

### FILE: `.../TestRCTransformForLegacyNw/Routable_IPv4_and_IPv6,_ipv6_enabled.golden`
- **Purpose:** Expected output for dual-stack routable host resolvers with IPv6 enabled.
- **Key config/symbols:** Retains both host resolvers (`10.0.0.1`, `fdb6:b8fe:b528::1`); empty overrides.
- **Dependencies/integration:** Baseline “pass-through valid resolvers” case for legacy mode.
- **Risks/study notes:** Confirms transform is non-destructive when input is already suitable.

### FILE: `.../TestRCTransformForLegacyNw/Routable_IPv4_only.golden`
- **Purpose:** Expected behavior for host with only routable IPv4 resolver.
- **Key config/symbols:** Single retained nameserver `10.0.0.1`; legacy metadata, no overrides.
- **Dependencies/integration:** Guards minimal valid configuration path (no fallback insertion needed).
- **Risks/study notes:** Important control case to compare against fallback-heavy localhost scenarios; demonstrates that defaults are conditional, not always appended.

