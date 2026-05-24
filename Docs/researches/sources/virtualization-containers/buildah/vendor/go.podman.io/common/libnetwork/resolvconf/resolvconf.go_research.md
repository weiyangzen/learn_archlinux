# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/resolvconf/resolvconf.go

Source group: `group-027902-32d4bec54a20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/resolvconf/resolv.go`

**Purpose**
- High-level orchestration for generating and mutating container `resolv.conf`.
- Chooses source DNS config (host, netns-specific, systemd/NetworkManager “real” resolv files), applies policy flags, then writes final file.

**Important symbols / configuration**
- `Params`: central API contract for `New()`; controls output path, namespace context, IPv6 filtering, host-merge behavior, and explicit DNS/search/options overrides.
- `getDefaultResolvConf(params)`: selects base resolv.conf and detects special local-stub resolver cases.
- `unsetSearchDomainsIfNeeded(searches)`: if search contains `"."`, clears search list (explicitly unset behavior).
- `New(params)`: main builder path; has fast-path when all values explicitly provided and no host-merge flags.
- `Add(path, nameservers)`: prepends nameservers to existing config.
- `Remove(path, nameservers)`: removes matching nameservers from existing config.
- Constants: `localhost` (`127.0.0.1`), `systemdResolvedIP` (`127.0.0.53`).

**Dependencies**
- `specs-go` (`LinuxNamespace`, `NetworkNamespace`) for namespace detection.
- `fileutils.Exists` to probe `/etc/netns/<ns>/resolv.conf`.
- Local helpers from sibling file: `filterResolvDNS`, `getNameservers`, `getSearchDomains`, `getOptions`, `build`.
- `logrus` for debug logs.

**Integration role**
- Entry-point layer used by container/network setup logic to materialize per-container DNS files.
- Bridges runtime namespace semantics to low-level resolv.conf parsing/writing implemented in `resolvconf.go`.

**Risks / edge cases**
- If host resolv file is missing, non-fatal path can continue with empty content; downstream defaults may apply only after filtering.
- Local-stub detection handles only single nameserver case (`127.0.0.53` or `127.0.0.1`); mixed or alternative setups may bypass special handling.
- `Add`/`Remove` do not deduplicate entries beyond explicit removal matching.
- Search-domain `"."` behavior is subtle: used to mean “unset search”; merging flags can change outcome.

**Study notes**
- Read this file together with `filterResolvDNS()` and `build()` to understand full lifecycle.
- Behavior pivots on `hostNS` (network namespace present or not); this affects localhost filtering and default DNS fallback.

---

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/resolvconf/resolvconf.go`

**Purpose**
- Parsing, filtering, and serialization primitives for `resolv.conf`.
- Implements namespace-safe DNS cleanup and fallback to default public resolvers when needed.

**Important symbols / configuration**
- `DefaultResolvConf = "/etc/resolv.conf"`.
- Regex patterns:
  - `nsRegexp` for extracting nameserver IPs.
  - `searchRegexp`, `optionsRegexp` for parsing last effective `search`/`options`.
  - `localhostNSRegexp`, `nsIPv6Regexp`, `nsIPv6LinkLocalRegexp` for filtering.
- Defaults:
  - `defaultIPv4Dns`: `8.8.8.8`, `8.8.4.4`
  - `defaultIPv6Dns`: `2001:4860:4860::8888`, `::8844`
- Core functions:
  - `filterResolvDNS(resolvConf, ipv6Enabled, netnsEnabled)`
  - `getLines`, `getNameservers`, `getSearchDomains`, `getOptions`
  - `build(path, dns, dnsSearch, dnsOptions)`

**Dependencies**
- `go.podman.io/storage/pkg/regexp` delayed regex compilation wrapper.
- `bytes`, `strings`, `os`, `logrus`.

**Integration role**
- Utility backend consumed by `resolv.go` orchestration.
- Converts raw host/netns resolv content into safe container-facing config and writes final file.

**Risks / edge cases**
- IPv6 regex is intentionally permissive (documented); may accept superset formats.
- Link-local IPv6 nameservers are always removed in netns mode due to zone mismatch risk.
- If filtering removes all nameservers, code injects public Google DNS; this is functional fallback but may violate strict enterprise/compliance DNS expectations.
- For multiple `search`/`options` lines, only last line is kept (matches resolver semantics but can surprise readers).
- `build()` writes mode `0644`; ownership/SELinux labeling handled elsewhere.

**Study notes**
- `filterResolvDNS()` is the critical policy function: localhost removal + IPv6 gating + default fallback.
- `getLines()` strips comments before parsing, so parser behavior depends on pre-`#` content only.
- `build()` intentionally omits `search .` and empty options output.

