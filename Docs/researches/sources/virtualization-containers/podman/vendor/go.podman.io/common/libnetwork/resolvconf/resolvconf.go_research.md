# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/resolvconf/resolvconf.go

Source group: `group-035608-84f78a727b4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/resolvconf/resolv.go`

**Purpose**
- High-level API for generating and mutating container `resolv.conf` files.
- Selects an appropriate source `resolv.conf` (host, netns-specific, or “real” upstream when host file is a local stub), then merges/filters DNS settings based on caller parameters.

**Important symbols / configuration**
- `Params`: primary configuration surface for `New()`.
- `getDefaultResolvConf(params)`: chooses input file and handles special local-resolver cases.
- `New(params)`: main constructor for target resolv.conf content.
- `Add(path, nameservers)`, `Remove(path, nameservers)`: incremental nameserver edits.
- Constants:
  - `localhost = "127.0.0.1"`
  - `systemdResolvedIP = "127.0.0.53"`
- Netns override path pattern: `/etc/netns/<basename(ns.Path)>/resolv.conf`.
- Local stub fallbacks:
  - `/run/systemd/resolve/resolv.conf`
  - `/run/NetworkManager/no-stub-resolv.conf`
- `unsetSearchDomainsIfNeeded`: treats `"."` as explicit “unset search domain”.

**Dependencies**
- Internal package funcs from sibling file: `filterResolvDNS`, `getNameservers`, `getSearchDomains`, `getOptions`, `build`, `DefaultResolvConf`.
- External:
  - `specs-go` (`specs.LinuxNamespace`, `specs.NetworkNamespace`)
  - `go.podman.io/storage/pkg/fileutils` for file existence checks
  - `logrus` for debug logging
  - stdlib `os`, `filepath`, `slices`, `strings`, `errors`, `fmt`

**Integration role**
- Acts as orchestration layer above parsing/build helpers in `resolvconf.go`.
- Called by Podman networking setup to produce container-visible DNS config compatible with host/network namespace topology.

**Risks / edge cases**
- `Remove()` only removes exact string matches; no normalization.
- Local stub detection only triggers when exactly one nameserver exists and equals `127.0.0.53` or `127.0.0.1`; mixed or alternate stub formats may bypass logic.
- Missing fallback files are tolerated (`ErrNotExist`), which avoids hard failures but can leave suboptimal DNS source.
- Uses append semantics when `KeepHost*` flags are set; ordering/duplication handling is minimal.

**Study notes**
- `New()` has a fast path when all three of `Nameservers`, `Searches`, `Options` are provided and no `KeepHost*` flags are set.
- `hostNS` detection controls whether localhost nameservers are filtered (`!hostNS`).
- Search `"."` behavior is handled both before and during file build (defensive consistency).

---

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/resolvconf/resolvconf.go`

**Purpose**
- Low-level parsing, filtering, and writing utilities for `resolv.conf`.
- Implements container-safe DNS sanitization and default DNS fallback behavior.

**Important symbols / configuration**
- `DefaultResolvConf = "/etc/resolv.conf"`.
- Defaults used when no usable nameservers remain:
  - IPv4: `8.8.8.8`, `8.8.4.4`
  - IPv6: `2001:4860:4860::8888`, `2001:4860:4860::8844`
- Regexes:
  - `localhostNSRegexp`: strips loopback nameserver entries.
  - `nsIPv6Regexp` / `nsIPv6LinkLocalRegexp`: IPv6 filtering paths.
  - `nsRegexp`, `searchRegexp`, `optionsRegexp`: parsers for lines.
- Core funcs:
  - `filterResolvDNS(resolvConf, ipv6Enabled, netnsEnabled)`
  - `getLines`, `getNameservers`, `getSearchDomains`, `getOptions`
  - `build(path, dns, dnsSearch, dnsOptions)`

**Dependencies**
- Stdlib `bytes`, `os`, `strings`.
- `go.podman.io/storage/pkg/regexp` (delayed regex compilation wrapper).
- `logrus` for informational fallback logging.

**Integration role**
- Provides the shared parsing/filter/build primitives consumed by `resolv.go`.
- Encodes Podman-specific behavior inherited from Docker libnetwork but adjusted for container netns realities.

**Risks / edge cases**
- IPv6 regex is intentionally permissive (documented super-set), so acceptance is pragmatic rather than strict RFC validation.
- `getSearchDomains` / `getOptions` keep only the last matching line, matching resolver semantics but potentially surprising if inputs are malformed.
- Default DNS fallback uses public Google resolvers; operational/security policy concerns may exist in restricted environments.
- `build()` overwrites target file directly (`0644`) without atomic temp-file swap.

**Study notes**
- `filterResolvDNS` no-ops when `netnsEnabled` is false.
- With IPv6 enabled, link-local IPv6 nameservers are still removed due to interface zone mismatch in containers.
- `getLines` strips comments before regex matching, which simplifies parser behavior across inline comments.

