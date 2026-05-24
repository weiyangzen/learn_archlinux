# Research: sources/virtualization-containers/moby/daemon/libnetwork/internal/resolvconf/testdata/TestRCTransformForIntNS/ndots_host,_override_and_required.golden

Source group: `group-032570-ebebd9d85ed9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/moby/daemon/libnetwork/internal/resolvconf/testdata/TestRCTransformForIntNS/Extra_required_options.golden](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/libnetwork/internal/resolvconf/testdata/TestRCTransformForIntNS/Extra_required_options.golden)
- **Purpose**: Golden output for `TestRCTransformForIntNS` case where required resolver options are injected alongside existing options.
- **Important symbols/config**: `nameserver 127.0.0.11`; `options trust-ad ndots:0 attempts:3 edns0`; metadata `ExtServers: [host(127.0.0.53)]`; `Option ndots from: internal`.
- **Dependencies/integration**: Snapshot is consumed by test code that transforms host `resolv.conf` into container internal-NS config and compares exact text.
- **Risks**: Option ordering/content is string-sensitive; changes to default required options or ndots policy can break tests.
- **Study notes**: Confirms internal policy can force `ndots:0` even when other options are preserved.

### [sources/virtualization-containers/moby/daemon/libnetwork/internal/resolvconf/testdata/TestRCTransformForIntNS/IPv4_and_IPv6,_ipv6_enabled.golden](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/libnetwork/internal/resolvconf/testdata/TestRCTransformForIntNS/IPv4_and_IPv6,_ipv6_enabled.golden)
- **Purpose**: Golden output for dual-stack upstream DNS when IPv6 is enabled.
- **Important symbols/config**: Internal resolver `127.0.0.11`; `ExtServers` includes both IPv4 `10.0.0.1` and IPv6 `fdb6:b8fe:b528::1`.
- **Dependencies/integration**: Verifies transform retains both families in external server metadata for forwarding behavior.
- **Risks**: IPv6 enable/disable logic regressions can silently drop AAAA-capable upstreams.
- **Study notes**: Baseline dual-stack acceptance case without option overrides.

### [sources/virtualization-containers/moby/daemon/libnetwork/internal/resolvconf/testdata/TestRCTransformForIntNS/IPv4_and_IPv6_localhost.golden](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/libnetwork/internal/resolvconf/testdata/TestRCTransformForIntNS/IPv4_and_IPv6_localhost.golden)
- **Purpose**: Golden output for localhost upstreams in both families.
- **Important symbols/config**: `ExtServers: [host(127.0.0.53) host(::1)]`.
- **Dependencies/integration**: Tests classification/annotation of loopback resolvers from host config.
- **Risks**: Localhost handling is fragile across namespaces; mis-tagging can route DNS to unreachable loopback.
- **Study notes**: Useful for systemd-resolved-style host configs plus IPv6 loopback.

### [sources/virtualization-containers/moby/daemon/libnetwork/internal/resolvconf/testdata/TestRCTransformForIntNS/IPv4_localhost.golden](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/libnetwork/internal/resolvconf/testdata/TestRCTransformForIntNS/IPv4_localhost.golden)
- **Purpose**: Golden output for IPv4 loopback-only host resolver.
- **Important symbols/config**: `ExtServers: [host(127.0.0.53)]`; no options line.
- **Dependencies/integration**: Ensures localhost-only host DNS still maps to internal NS file structure.
- **Risks**: If localhost translation behavior changes, container DNS may fail on hosts using local stub resolvers.
- **Study notes**: Minimal localhost path; compare with override variant below.

### [sources/virtualization-containers/moby/daemon/libnetwork/internal/resolvconf/testdata/TestRCTransformForIntNS/IPv4_localhost_override.golden](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/libnetwork/internal/resolvconf/testdata/TestRCTransformForIntNS/IPv4_localhost_override.golden)
- **Purpose**: Golden output when nameserver override is applied to localhost resolver input.
- **Important symbols/config**: `ExtServers: [127.0.0.53]` (no `host(...)` tag); `Overrides: [nameservers]`.
- **Dependencies/integration**: Verifies override path changes provenance/annotation compared to host-derived path.
- **Risks**: Subtle formatting/tag differences can hide semantic source-of-truth changes.
- **Study notes**: Distinguishes “host-derived” versus “explicitly overridden” nameserver handling.

### [sources/virtualization-containers/moby/daemon/libnetwork/internal/resolvconf/testdata/TestRCTransformForIntNS/IPv4_only.golden](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/libnetwork/internal/resolvconf/testdata/TestRCTransformForIntNS/IPv4_only.golden)
- **Purpose**: Golden output for non-localhost IPv4-only upstream DNS.
- **Important symbols/config**: `ExtServers: [host(10.0.0.1)]`.
- **Dependencies/integration**: Validates common single-IPv4 host resolver scenario.
- **Risks**: Regressions here impact default enterprise/home network DNS setups most directly.
- **Study notes**: Clean baseline for comparison with IPv6-only and dual-stack cases.

### [sources/virtualization-containers/moby/daemon/libnetwork/internal/resolvconf/testdata/TestRCTransformForIntNS/IPv6_only.golden](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/libnetwork/internal/resolvconf/testdata/TestRCTransformForIntNS/IPv6_only.golden)
- **Purpose**: Golden output for IPv6-only upstream DNS.
- **Important symbols/config**: `ExtServers: [host(fd14:6e0e:f855::1)]`.
- **Dependencies/integration**: Confirms transform supports pure IPv6 host resolver inputs.
- **Risks**: IPv6 parsing/format normalization errors can break DNS on v6-first environments.
- **Study notes**: Should be paired with dual-stack tests when auditing IPv6 code paths.

### [sources/virtualization-containers/moby/daemon/libnetwork/internal/resolvconf/testdata/TestRCTransformForIntNS/No_config.golden](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/libnetwork/internal/resolvconf/testdata/TestRCTransformForIntNS/No_config.golden)
- **Purpose**: Golden output for empty/no external nameserver input.
- **Important symbols/config**: `# NO EXTERNAL NAMESERVERS DEFINED`.
- **Dependencies/integration**: Ensures deterministic output even when host config lacks usable upstream servers.
- **Risks**: Runtime behavior may depend on fallback logic outside this file; this fixture only asserts render text.
- **Study notes**: Important edge case for bootstrapping and error-path handling.

### [sources/virtualization-containers/moby/daemon/libnetwork/internal/resolvconf/testdata/TestRCTransformForIntNS/ndots_host,_override_and_required.golden](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/libnetwork/internal/resolvconf/testdata/TestRCTransformForIntNS/ndots_host,_override_and_required.golden)
- **Purpose**: Golden output for ndots precedence when host ndots, override, and required policy intersect.
- **Important symbols/config**: `options ndots:2`; `Overrides: [options]`; `Option ndots from: override`.
- **Dependencies/integration**: Tests precedence resolution logic, not just option presence.
- **Risks**: Wrong precedence causes lookup behavior/perf changes and hard-to-debug DNS search issues.
- **Study notes**: Clear assertion that override beats both host-provided and internal required defaults.

### [sources/virtualization-containers/moby/daemon/libnetwork/internal/resolvconf/testdata/TestRCTransformForIntNS/ndots_missing_but_required.golden](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/libnetwork/internal/resolvconf/testdata/TestRCTransformForIntNS/ndots_missing_but_required.golden)
- **Purpose**: Golden output when host options omit ndots but internal policy requires it.
- **Important symbols/config**: `options ndots:0`; `Option ndots from: internal`.
- **Dependencies/integration**: Verifies default injection path for required ndots.
- **Risks**: If injection stops working, resolver behavior may drift by environment defaults.
- **Study notes**: Companion case to “present_and_required” and “override” precedence tests.

### [sources/virtualization-containers/moby/daemon/libnetwork/internal/resolvconf/testdata/TestRCTransformForIntNS/ndots_present_and_required.golden](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/libnetwork/internal/resolvconf/testdata/TestRCTransformForIntNS/ndots_present_and_required.golden)
- **Purpose**: Golden output when host already sets ndots and policy also requires ndots.
- **Important symbols/config**: `options ndots:1`; `Option ndots from: host`.
- **Dependencies/integration**: Confirms transform preserves host ndots when acceptable, rather than replacing it.
- **Risks**: Overwriting host ndots unexpectedly can alter DNS query expansion and latency.
- **Study notes**: Validates host-value retention path in ndots decision matrix.

