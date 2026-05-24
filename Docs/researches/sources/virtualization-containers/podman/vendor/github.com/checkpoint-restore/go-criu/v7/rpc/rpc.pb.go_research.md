# Research: sources/virtualization-containers/podman/vendor/github.com/checkpoint-restore/go-criu/v7/rpc/rpc.pb.go

Source group: `group-035129-cdb10a0e49f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/checkpoint-restore/go-criu/v7/rpc/rpc.pb.go`

**Purpose**
- Generated Go bindings for CRIU RPC (`rpc.proto`) used by vendored `go-criu` client code.
- Provides Go enums/messages, getters, defaults, reflection metadata, and wire-type mapping for protobuf serialization.

**Important symbols/configuration**
- Enums: `CriuCgMode`, `CriuNetworkLockMethod`, `CriuPreDumpMode`, `CriuReqType`.
- Core messages: `CriuOpts`, `CriuReq`, `CriuResp`, `CriuFeatures`, `CriuVersion`, plus helper structs (`CriuPageServerInfo`, `JoinNamespace`, `InheritFd`, etc.).
- Default constants in generated code are operationally important:
  - `Default_CriuOpts_ImagesDirFd = -1`
  - `Default_CriuOpts_LogLevel = 2`
  - `Default_CriuOpts_CpuCap = 0xffffffff`
  - `Default_CriuOpts_GhostLimit = 0x100000`
  - `Default_CriuOpts_PreDumpMode = SPLICE`
  - `Default_CriuOpts_NetworkLock = IPTABLES`
- Proto2 optional/required fields are represented as pointers (`*bool`, `*int32`, etc.), with `Get*()` methods applying protobuf defaults.

**Dependencies**
- `google.golang.org/protobuf/reflect/protoreflect`
- `google.golang.org/protobuf/runtime/protoimpl`
- Go runtime `reflect`, `sync`

**Integration role**
- Runtime contract layer between Podman’s vendored CRIU client and CRIU RPC daemon wire format.
- `file_rpc_rpc_proto_depIdxs`/descriptor tables define message linkage and are used by protobuf reflection and marshaling.

**Risks**
- Generated file: manual edits are brittle and will be overwritten.
- Proto2 `required` fields are easy to miss in Go construction; unset required fields can fail at serialization/interoperability boundaries.
- Deprecated fields (`veths`, `ext_mnt`, `unix_sk_ino`) remain present for compatibility; accidental use can lock code to legacy behavior.
- Option-heavy `CriuOpts` increases misconfiguration risk (security/network/namespace/cgroup options are sensitive).

**Study notes**
- Treat this as compiled ABI glue; read/write behavior should be reasoned from `rpc.proto`.
- For schema changes: edit `.proto`, regenerate, then validate CRIU version compatibility.

---

### FILE: `sources/virtualization-containers/podman/vendor/github.com/checkpoint-restore/go-criu/v7/rpc/rpc.proto`

**Purpose**
- Source-of-truth CRIU RPC schema (proto2) for request/response protocol and checkpoint/restore option surface.

**Important symbols/configuration**
- Request/response envelope:
  - `criu_req` with `type`, `opts`, `keep_open`, feature query fields.
  - `criu_resp` with `success`, typed payloads (`dump`, `restore`, `notify`, `version`), and CRIU error fields (`cr_errno`, `cr_errmsg`, `status`).
- Major option carrier: `criu_opts` (large configuration matrix across process, fs, network, cgroup, TLS, namespaces, lazy pages, unprivileged mode).
- Enums define behavior switches:
  - `criu_req_type` (operation opcode)
  - `criu_cg_mode`, `criu_network_lock_method`, `criu_pre_dump_mode`
- Compatibility markers:
  - Explicit defaults on key fields
  - Deprecated comments (`veths`, `ext_mnt`, `unix_sk_ino`)
  - Sparse field numbering (e.g., `images_dir = 68`, reserved-style growth pattern)

**Dependencies**
- No imports; standalone schema, but semantically coupled to CRIU daemon’s expected RPC contract and feature set.

**Integration role**
- Canonical contract that generated language bindings consume.
- Controls how container runtime code negotiates CRIU operations, feature detection, and error handling across versions.

**Risks**
- Proto2 `required` fields and defaults make schema evolution delicate; changing/removing tags breaks compatibility.
- Many low-level knobs (`join_ns`, `inherit_fd`, TLS params, `network_lock`, `unprivileged`) can create security or runtime instability if set incorrectly.
- `keep_open` note explicitly says not valid for all request types; callers must gate usage per operation.

**Study notes**
- Use this file first for semantic understanding; generated files are implementation artifacts.
- Preserve field numbers/defaults when evolving schema; add fields rather than repurposing existing tags.
- Validate option usage against CRIU runtime support (especially feature-gated fields like lazy pages/pidfd store).

