# Research: sources/virtualization-containers/containerd/vendor/github.com/checkpoint-restore/go-criu/v7/rpc/rpc.proto

Source group: `group-028701-e3464e764398`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/checkpoint-restore/go-criu/v7/rpc/rpc.pb.go`

- **Purpose:** Generated Go bindings for CRIU RPC `proto2` schema. Defines Go enums/messages, getters with default handling, descriptor metadata, and protobuf reflection plumbing used at runtime for marshal/unmarshal.
- **Important symbols/configuration:**
  - Enums: `CriuCgMode`, `CriuNetworkLockMethod`, `CriuPreDumpMode`, `CriuReqType`.
  - Core messages: `CriuOpts` (large option surface), `CriuReq`, `CriuResp`, `CriuFeatures`, `CriuVersion`.
  - Defaults encoded as constants (for example `Default_CriuOpts_ImagesDirFd=-1`, `Default_CriuOpts_PreDumpMode=SPLICE`, `Default_CriuOpts_NetworkLock=IPTABLES`).
  - Proto2 optional/required modeled with pointers; getters apply defaults or zero values.
  - Raw descriptor + `TypeBuilder` setup (`file_rpc_rpc_proto_init`) builds runtime type metadata.
- **Dependencies:** `google.golang.org/protobuf/reflect/protoreflect`, `google.golang.org/protobuf/runtime/protoimpl`, plus `reflect` and `sync`.
- **Integration role:** This is the concrete API containerd vendored code uses to build CRIU RPC requests/responses and decode replies, preserving wire compatibility with CRIU field numbers/defaults.
- **Risks:**
  - Generated file: manual edits will be lost on regen.
  - Proto2 pointer semantics can hide “unset vs false/0” mistakes if callers rely only on getters.
  - Deprecated fields (`veths`, `ext_mnt`, `unix_sk_ino`) still exist; accidental reuse can conflict with newer `external`-style configuration.
  - Very large `CriuOpts` surface increases mismatch risk across CRIU versions/kernels.
- **Study notes:** Focus first on `CriuReq.Type`/`CriuResp.Type` flow and `CriuOpts` defaults; then inspect how callers set pointer fields (not just getter reads) to control explicit wire behavior.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/checkpoint-restore/go-criu/v7/rpc/rpc.proto`

- **Purpose:** Authoritative CRIU RPC schema (`proto2`) defining request/response contract, option matrix, enum values, and field numbers for compatibility.
- **Important symbols/configuration:**
  - Request/response envelope: `criu_req` and `criu_resp`.
  - Operation selector: `criu_req_type` (`DUMP`, `RESTORE`, `PRE_DUMP`, `FEATURE_CHECK`, `VERSION`, `WAIT_PID`, etc.).
  - Main tuning object: `criu_opts` with many runtime knobs (filesystem, cgroups, networking, TLS, lazy pages, unprivileged mode).
  - Capability probing: `criu_features`.
  - Version query response: `criu_version`.
  - Explicit defaults and compatibility comments embedded in schema.
- **Dependencies:** No imported proto files; self-contained schema consumed by protobuf code generators.
- **Integration role:** Serves as single source of truth for all generated language bindings (including `rpc.pb.go`) and for wire-level compatibility between container runtime code and CRIU service.
- **Risks:**
  - `proto2` `required` fields make malformed builders fail at serialization/runtime if missing.
  - Field-number stability is critical; renumber/removal would break compatibility.
  - Deprecated fields retained for backward compatibility can confuse new integrations.
  - Option richness can cause unsupported-combination failures depending on CRIU/kernel capabilities.
- **Study notes:** Treat this file as canonical when debugging RPC mismatches; verify field numbers/defaults/comments here before trusting generated bindings or caller assumptions.

