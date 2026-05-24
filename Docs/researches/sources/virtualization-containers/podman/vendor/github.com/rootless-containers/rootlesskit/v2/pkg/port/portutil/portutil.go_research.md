# Research: sources/virtualization-containers/podman/vendor/github.com/rootless-containers/rootlesskit/v2/pkg/port/portutil/portutil.go

Source group: `group-035466-4877178a0ff8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/rootless-containers/rootlesskit/v2/pkg/port/portutil/portutil.go`

- **Purpose**
  - Provides parsing and validation utilities for RootlessKit port forwarding specs (`port.Spec`).
  - Supports Docker-like strings with optional child IP and IPv6 bracket notation, then validates semantic correctness and conflict conditions.

- **Important Symbols / Configuration**
  - `ParsePortSpec(portSpec string) (*port.Spec, error)`
    - Parses format: `<parent IP>:<parent port>[:<child IP>]:<child port>/<proto>`.
    - Accepts IPv6 only when bracketed (`[::1]` style).
    - Extracts proto via last `/`, child port via last `:`, then token-scans prefix.
  - `ValidatePortSpec(spec port.Spec, existingPorts map[int]*port.Status) error`
    - Validates protocol, IP syntax, port ranges (`1..65535`), and parent bind conflicts against existing mappings.
  - `validateProto(proto string) error`
    - Allowlist: `tcp/tcp4/tcp6`, `udp/udp4/udp6`, `sctp/sctp4/sctp6`.

- **Dependencies**
  - Stdlib: `fmt`, `net`, `strconv`, `strings`, `text/scanner`.
  - Internal package: `github.com/rootless-containers/rootlesskit/v2/pkg/port` for `Spec` and `Status` types.

- **Integration Role**
  - Acts as boundary sanitation for user/CLI/API-provided port mappings before they become active RootlessKit forwarding rules.
  - Conflict detection is keyed on `(proto, parentIP, parentPort)`, which defines host-side uniqueness.

- **Risks / Edge Cases**
  - Error-label mixups in `ParsePortSpec`:
    - Invalid `childIP` reports `"unexpected ParentIP..."`.
    - `ParentPort`/`ChildPort` conversion errors are text-swapped.
    - Operational impact is mainly debugging confusion.
  - Parsing relies on delimiter/state scanning; malformed bracket/colon combinations may produce generic `"unexpected PortSpec string"` errors with limited diagnostics.
  - Parent IP empty string is allowed and treated distinctly in conflict checks; behavior depends on caller conventions for wildcard binds.

- **Study Notes**
  - Parser strategy is “parse from the end first” (proto and child port), reducing ambiguity in middle segments.
  - IPv6 handling is manual via `[`/`]` delimiter switching rather than full URI parser.
  - `ValidatePortSpec` should be considered mandatory after parse, since parse accepts integers but range checks happen later.

