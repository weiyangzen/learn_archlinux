# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/resolvconf/resolvconf.go

Source group: `group-033688-dc47886e9f44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/resolvconf/resolvconf.go`

### Purpose
Implements parsing, mutation, and regeneration of `resolv.conf` content for containers in BuildKit. It normalizes host DNS config, applies runtime overrides, and transforms config for two network modes:
- legacy networking (no internal resolver)
- internal sandbox resolver (container points to internal DNS, while upstream resolvers are tracked separately)

### Important symbols and configuration
- `ResolvConf`
  - Core model: `nameServers []netip.Addr`, `search []string`, `options []string`, `other []string`
  - `md metadata` tracks provenance and debug comments
- `Load(path)` / `Parse(reader, path)`
  - Build `ResolvConf` from file/reader
  - Collects invalid nameserver literals into `md.InvalidNSs`
- Override APIs:
  - `OverrideNameServers`, `OverrideSearch`, `OverrideOptions`, `AddOption`
  - Set metadata flags (`NSOverride`, `SearchOverride`, `OptionsOverride`, `NDotsFrom`)
- Transform APIs:
  - `TransformForLegacyNw(ipv6 bool)`: strips loopback and optional IPv6; falls back to defaults if empty
  - `TransformForIntNS(internalNS, reqdOptions)`: stashes existing resolvers as `ExtDNSEntry`, replaces in-file nameserver with internal resolver, enforces required options
- Generation:
  - `Generate(comments bool)` serializes canonical `resolv.conf` + optional debug trailer
- Defaults:
  - IPv4: `8.8.8.8`, `8.8.4.4`
  - IPv6: `2001:4860:4860::8888`, `2001:4860:4860::8844`
- Validation helper:
  - `removeInvalidNDots` removes malformed/negative `ndots`

### Dependencies
- Stdlib: `bufio`, `bytes`, `io`, `net/netip`, `os`, `slices`, `strconv`, `strings`, `context`
- BuildKit:
  - `errdefs.Internal` for wrapped parse scan errors
  - `bklog` for fallback DNS informational log in legacy transform

### Integration role
Acts as DNS config preparation layer between host resolver state / CLI overrides and container runtime config emission. Likely consumed by networking setup paths that need:
- deterministic `resolv.conf` file content
- conditional behavior by network mode
- side-channel data (`ExtNameServers`) for internal resolver upstream forwarding
- traceability via metadata comments

### Risks and edge cases
- `processLine` only parses plain IP literals for `nameserver`; hostnames or unusual forms become invalid and are ignored.
- In legacy mode, if all entries are loopback/filtered, hardcoded public defaults are injected (can be undesirable in restricted/offline environments).
- `search` semantics follow “last directive wins”; `options` accumulates all directives and `Option()` resolves last matching key.
- `TransformForIntNS` marks `HostLoopback` based on whether nameservers came from override vs host file; misuse of override path can alter namespace routing assumptions.
- Unknown directives are preserved in `other` and emitted verbatim; malformed-but-unrecognized lines are not normalized.

### Study notes
- Metadata (`NDotsFrom`, override flags, warnings, invalid NS list) is central to observability and debugging generated resolver files.
- `removeInvalidNDots` intentionally rewrites slice in place (memory reuse + GC cleanup), so option list mutation is deliberate.
- Internal-resolver flow is split: generated file points only at internal DNS, while original upstream servers are returned from `TransformForIntNS()` for separate resolver wiring.

