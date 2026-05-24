# Research: sources/virtualization-containers/moby/vendor/github.com/moby/ipvs/constants_linux.go

Source group: `group-033723-93823a56191a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/ipvs/.gitignore`
- **Purpose:** Excludes local build/test/editor artifacts for the vendored `ipvs` Go module.
- **Important config:** Ignores Go/CGo outputs (`*.test`, `*.prof`, `_cgo_*`, `*.cgo*`), object/libs (`*.o`, `*.a`, `*.so`), legacy architecture outputs (`*.[568vq]`, `[568vq].out`), coverage files (`*.coverprofile`), and IDE metadata (`.idea/`, `.settings/`).
- **Dependencies:** None at runtime; developer tooling hygiene only.
- **Integration role:** Keeps vendor tree clean when module is built/tested directly.
- **Risks:** Pattern breadth is standard but could hide unexpected generated files during manual debugging.
- **Study notes:** Reflects older Go toolchain artifact patterns plus modern IDE ignores.

## `sources/virtualization-containers/moby/vendor/github.com/moby/ipvs/.golangci.yml`
- **Purpose:** Minimal lint policy for this module.
- **Important config:** `disable-all: true` then enables only `gofmt`, `govet`, `ineffassign`, `misspell`, `revive`.
- **Dependencies:** `golangci-lint` plus those linters.
- **Integration role:** Enforces basic correctness/style without heavy lint surface (useful for vendor compatibility).
- **Risks:** Many classes of issues are intentionally unchecked (no staticcheck, errcheck, etc.).
- **Study notes:** Conservative lint set suggests preference for low-noise CI in infrastructure code.

## `sources/virtualization-containers/moby/vendor/github.com/moby/ipvs/LICENSE`
- **Purpose:** Apache License 2.0 grant and obligations for `moby/ipvs`.
- **Important config/terms:** Redistribution requires preserving license/attribution; patent grant with termination on patent suit; “AS IS” warranty disclaimer.
- **Dependencies:** Legal dependency for downstream distribution/compliance.
- **Integration role:** Governs Moby’s vendoring and reuse rights.
- **Risks:** Compliance risk if NOTICE/license propagation is mishandled in redistributed derivatives.
- **Study notes:** Standard Apache-2.0 text, no project-specific amendments shown.

## `sources/virtualization-containers/moby/vendor/github.com/moby/ipvs/README.md`
- **Purpose:** High-level module intro and quick usage (`ipvs.New("")`, `GetServices()`).
- **Important symbols/config:** `ipvs.New(path)` (namespace path), `Handle.GetServices`.
- **Dependencies:** Indicates netlink-based kernel IPVS interaction (expanded in code).
- **Integration role:** Entry documentation for consumers of this vendor module.
- **Risks:** Example omits `defer handle.Close()`, so readers may overlook socket lifecycle.
- **Study notes:** Mentions Docker contribution policy linkage and Apache-2.0 licensing.

## `sources/virtualization-containers/moby/vendor/github.com/moby/ipvs/constants_linux.go`
- **Purpose:** Central constants for Generic Netlink/IPVS commands, attributes, schedulers, forwarding flags.
- **Important symbols/config:**
  - Generic netlink control IDs/attrs (`genlCtrlID`, `genlCtrlCmd*`, `genlCtrlAttr*`).
  - IPVS command IDs (`ipvsCmdNewService`, `ipvsCmdGetDest`, `ipvsCmdFlush`, etc.).
  - Nested attribute IDs for service/destination/stats.
  - Scheduler names (`rr`, `lc`, `dh`, `sh`, `wrr`, `wlc`).
  - Forwarding masks/flags (`ConnectionFlag*` and `ConnFwd*` families).
- **Dependencies:** Must stay aligned with kernel IPVS UAPI numeric constants.
- **Integration role:** Protocol contract used by request/response encoding and parsing.
- **Risks:** Duplicate-looking forwarding constants (`ConnectionFlag*` vs `ConnFwd*`) can diverge semantically if edited inconsistently.
- **Study notes:** This file is the quickest map of module-kernel wire vocabulary.

## `sources/virtualization-containers/moby/vendor/github.com/moby/ipvs/doc.go`
- **Purpose:** Package doc anchor (`package ipvs`) for Go documentation tooling.
- **Important symbols/config:** None beyond package declaration.
- **Dependencies:** Go doc generation conventions.
- **Integration role:** Enables package-level docs even if empty here.
- **Risks:** No explanatory package comment; discoverability relies on README/source.
- **Study notes:** Placeholder-style `doc.go`.

## `sources/virtualization-containers/moby/vendor/github.com/moby/ipvs/ipvs_linux.go`
- **Purpose:** Public API layer: core types (`Service`, `Destination`, `Config`, stats) and `Handle` methods for CRUD/query/config operations.
- **Important symbols/config:**
  - Timeouts: recv `3s`, send `30s`.
  - `New(path)` opens generic netlink socket in optional network namespace.
  - High-level methods: `NewService`, `UpdateService`, `DelService`, `Flush`, destination CRUD, `GetServices/GetService/GetDestinations`, `GetConfig/SetConfig`.
- **Dependencies:** `github.com/vishvananda/netlink/nl`, `github.com/vishvananda/netns`, `golang.org/x/sys/unix`, and lower-level helpers in `netlink_linux.go`.
- **Integration role:** Stable interface used by higher networking layers in container stacks.
- **Risks:**
  - `GetService` hard-fails if kernel returns 0 or >1 entries.
  - Namespace/socket setup failures propagate directly; callers need robust error handling.
- **Study notes:** This file is API-first; serialization/parsing details are delegated.

## `sources/virtualization-containers/moby/vendor/github.com/moby/ipvs/netlink_linux.go`
- **Purpose:** Netlink protocol engine: module setup, request encoding, socket execution loop, response parsing for services/destinations/config/stats.
- **Important symbols/config:**
  - Globals: `native` endianness, cached `ipvsFamily`, `sync.Once` setup.
  - `setup()` runs `modprobe -va ip_vs`, resolves Generic Netlink family `"IPVS"`.
  - Wire helpers: `genlMsgHdr`, `ipvsFlags`, `fillService`, `fillDestination`, `newGenlRequest`, `execute`.
  - Parsers: `assembleStats`, `assembleService`, `assembleDestination`, `parseService`, `parseDestination`, `parseConfig`.
  - Compatibility logic: `getIPFamily` fallback for older kernels missing destination AF attr.
- **Dependencies:** `netlink/nl`, `netns`, `logrus`, `syscall`, `unsafe`, `encoding/binary`, and kernel IPVS generic-netlink interface.
- **Integration role:** Implements all actual kernel communication beneath `ipvs_linux.go` API methods.
- **Risks:**
  - `doGetConfigCmd` indexes `msg[0]` without explicit empty-check (panic risk on unexpected empty response).
  - `execute` retries on `EAGAIN` indefinitely; if peer never responds, loop can spin until external interruption.
  - Destination weight encode/decode width mismatch (`Uint32` on write vs `Uint16` on parse) can truncate large values.
  - Heavy reliance on `unsafe` struct casting and kernel ABI stability.
- **Study notes:** End-of-file protocol diagram is valuable for understanding nested netlink attribute layout and parser flow.

