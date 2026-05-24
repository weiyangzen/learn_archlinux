# Research: sources/virtualization-containers/runc/vendor/github.com/checkpoint-restore/go-criu/v7/rpc/rpc.proto

Source group: `group-037074-8303bdca44a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/vendor/github.com/checkpoint-restore/go-criu/v7/rpc/rpc.pb.go`

- **Purpose:** Generated Go bindings for `rpc/rpc.proto` (proto2) used by `go-criu` to serialize/deserialize CRIU RPC requests and responses.
- **Important symbols/configuration:**  
  - Enums: `CriuCgMode`, `CriuNetworkLockMethod`, `CriuPreDumpMode`, `CriuReqType`.  
  - Core messages: `CriuReq`, `CriuResp`, `CriuOpts`, plus typed payloads (`CriuDumpResp`, `CriuRestoreResp`, `CriuNotify`, `CriuVersion`, `CriuFeatures`).  
  - Proto2 defaults encoded as Go constants, e.g. `Default_CriuOpts_ImagesDirFd=-1`, `LogLevel=2`, `CpuCap=0xffffffff`, `GhostLimit=0x100000`, `PreDumpMode=SPLICE`, `NetworkLock=IPTABLES`.  
  - `CriuOpts` is the main tuning surface (checkpoint/restore behavior, cgroups, namespaces, networking, TLS, logging, compatibility toggles, deprecated fields).
- **Dependencies:** `google.golang.org/protobuf/reflect/protoreflect` and `google.golang.org/protobuf/runtime/protoimpl`; standard `reflect`/`sync` for descriptor registration and compressed raw descriptor caching.
- **Integration role:** Type-safe wire contract layer between runc’s vendored CRIU client code and CRIU RPC endpoint; higher-level logic should construct `CriuReq`/`CriuOpts` and inspect `CriuResp` fields.
- **Risks:**  
  - Generated file (`DO NOT EDIT`): manual edits will be overwritten.  
  - Proto2 pointer semantics mean unset vs false/zero is significant; misuse can change behavior.  
  - Presence of deprecated fields (`veths`, `ext_mnt`, `unix_sk_ino`) can create compatibility ambiguity if mixed with `external`.
- **Study notes:** Focus on `CriuReqType` dispatch + which `CriuResp` submessage is populated per request type; then map operational flags in `CriuOpts` to checkpoint/restore scenarios.

## `sources/virtualization-containers/runc/vendor/github.com/checkpoint-restore/go-criu/v7/rpc/rpc.proto`

- **Purpose:** Canonical CRIU RPC schema definition (proto2) for request/response messages, enums, and operational options.
- **Important symbols/configuration:**  
  - Request lifecycle: `criu_req` (`type`, `opts`, `notify_success`, `keep_open`, `features`, `pid`) and `criu_resp` (`success`, typed payloads, `cr_errno`, `cr_errmsg`, `status`).  
  - Operation selector: `criu_req_type` enum (`DUMP`, `RESTORE`, `PRE_DUMP`, `FEATURE_CHECK`, `VERSION`, `WAIT_PID`, etc.).  
  - Main option surface: `criu_opts` with many optional/repeated fields and proto defaults; includes legacy/deprecated notes and comments documenting behavior constraints.
- **Dependencies:** Pure schema file; consumed by protoc generators (here producing `rpc.pb.go`). No service block defined, so transport/procedure handling is external.
- **Integration role:** Source-of-truth contract for all CRIU RPC payload compatibility; generated artifacts in vendored code must stay aligned with this file.
- **Risks:**  
  - Proto2 `required` fields (`type`, `success`, `pid`, etc.) must be present or decoding/validation fails.  
  - Field-number stability is critical; changing tags or defaults breaks wire compatibility.  
  - Large `criu_opts` surface increases configuration error risk and option interactions (especially cgroup/ns/network/TLS toggles).
- **Study notes:** Track semantics by field number and comments, not just names; review deprecated-vs-replacement paths (`external` replacing older repeated mappings) and defaults that materially affect runtime behavior.

