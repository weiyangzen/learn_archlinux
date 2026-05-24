# Research: sources/virtualization-containers/podman/vendor/github.com/docker/go-connections/nat/parse.go

Source group: `group-035230-804b1579171d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/github.com/docker/go-connections/nat/nat.go`
- **Purpose:** Core NAT model + parsing layer for Docker-style port specs (`ip:host:container/proto`), producing normalized `Port`, `PortBinding`, and `PortMapping` values.
- **Important symbols/config:**
  - `type Port string` with helpers: `Proto()`, `Port()`, `Int()`, `Range()`.
  - `NewPort(proto, portOrRange)` normalizes `"start-end/proto"` or `"port/proto"`.
  - `SplitProtoPort()` defaults protocol to `"tcp"` when omitted.
  - `validateProto()` allows only `tcp`, `udp`, `sctp`.
  - `ParsePortSpec()` expands ranges into multiple `PortMapping` entries; supports IPv6 bracket stripping.
  - `ParsePortSpecs()` aggregates to `PortSet` + `PortMap`.
- **Dependencies:** stdlib `net`, `strconv`, `strings`, `fmt`, `errors`; internal `parsePortRange`/`parsePortNumber` from `parse.go`.
- **Integration role:** Main entrypoint for user/API port mapping strings before downstream networking/rule setup; also provides JSON-facing binding shape (`HostIp`, `HostPort`).
- **Risks/edge cases:**
  - Empty-handling is inconsistent by API: `ParsePort("")` and `ParsePortRangeToInt("")` return zero values without error, while lower-level parsers error.
  - `Port.Int()` silently returns `0` on parse failure by design, which can mask invalid `Port` values if constructed outside `NewPort`.
  - Uses `for i := range count` (requires Go 1.22+ integer range loop).
  - Host range + container range mismatch is rejected except single-container-port dynamic-host-range special case.
- **Study notes:** Trace flow `ParsePortSpec -> splitParts -> SplitProtoPort -> parsePortRange`; verify how single container port + host range serializes `HostPort` as `"start-end"`.

## `sources/virtualization-containers/podman/vendor/github.com/docker/go-connections/nat/parse.go`
- **Purpose:** Validation/parsing primitives for single ports and port ranges.
- **Important symbols/config:**
  - `ParsePortRange(string) (uint64,uint64,error)` public wrapper.
  - `parsePortRange(string) (int,int,error)` internal canonical parser.
  - `parsePortNumber(string)` enforces integer + bounds `0..65535`.
- **Dependencies:** stdlib `strconv`, `strings`, `fmt`, `errors`.
- **Integration role:** Shared validator used by construction (`NewPort`), parsing (`ParsePortSpec`), and sorting helpers (`toInt` in `sort.go`).
- **Risks/edge cases:**
  - `start == end` is treated as single port, so strings like `"80-80"` normalize to non-range behavior.
  - Error normalization unwraps `strconv.NumError`; callers get cleaner but less detailed parse context.
  - Public `uint64` wrapper is type-wider than actual valid domain (still effectively 16-bit range).
- **Study notes:** This file defines canonical validity rules; any behavior disagreement elsewhere should be treated as caller policy, not parser policy.

## `sources/virtualization-containers/podman/vendor/github.com/docker/go-connections/nat/sort.go`
- **Purpose:** Sorting utilities for `[]Port` and `Port`+`PortBinding` maps.
- **Important symbols/config:**
  - `Sort(ports, predicate)` generic sorter wrapper.
  - `SortPortMap(ports, bindings)` reorders ports and per-port bindings.
  - `portMapSorter.Less()` intends priority: explicit/larger host binding first, then larger container port, then `tcp`.
  - `toInt()` parses host port/range using `parsePortRange` (range => start port).
- **Dependencies:** stdlib `sort`, `strings`; internal parser via `toInt`.
- **Integration role:** Produces deterministic-ish ordering for presentation/processing of published ports and bindings.
- **Risks/edge cases:**
  - `Less()` uses `||` across criteria instead of strict lexicographic comparison; this can violate strict weak ordering (possible inconsistent comparisons).
  - Sorting is descending by numeric value (larger ports first), which may surprise consumers expecting ascending order.
  - Host port ranges compare only by range start via `toInt`.
- **Study notes:** If debugging odd ordering, inspect comparator logic first; this is the highest-leverage place for behavioral anomalies.

