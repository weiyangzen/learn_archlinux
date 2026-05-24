# Research: sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/mkcw/types/workload.go

Source group: `group-035571-996ca97b821d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/mkcw/types/attest.go`

**Purpose**
Defines wire-format types for workload registration with an attestation/KBS service, plus TEE policy bits used to build `tee_config`.

**Important symbols/config**
- `RegistrationRequest`: JSON body with `workload_id`, `launch_measurement`, `passphrase`, `tee_config`.
- `TeeConfig`: `{flags, minfw}` object embedded as JSON string in `RegistrationRequest.TeeConfig`.
- `TeeConfigFlags` / `TeeConfigFlagBits`: bitmask type and constants.
- `TeeConfigMinFW`: `{major, minor}` minimum firmware version struct.
- Constants split by semantic domain:
- `SEV_CONFIG_*` bits (policy constraints).
- `SNP_CONFIG_*` bits (host/runtime expectations).
- Note: several SEV/SNP constants share numeric bit positions; interpretation depends on TEE type.

**Dependencies**
- No runtime dependencies in this file beyond stdlib JSON tags/types.
- Consumed by `internal/mkcw/attest.go`, which aliases these types and marshals them into outbound HTTP payloads.

**Integration role**
- Data-contract layer between mkcw internals and external attestation API.
- `SendRegistrationRequest` composes a `TeeConfig` (with type-specific bitset), marshals it, then embeds it into `RegistrationRequest`.

**Risks**
- `TeeConfig` is transmitted as a JSON-encoded string field, not a nested object; this double-encoding pattern is easy to break across clients/servers.
- Bit constants for different TEEs reuse values in a shared type; accidental cross-TEE use would silently produce wrong policy.
- `Passphrase` is plain string data in request payload (security depends on transport and endpoint handling, not enforced here).

**Study notes**
- Verify expected `tee_config` schema against referenced KBS implementation.
- Track how measurement and flags are selected in `internal/mkcw/attest.go` to understand effective attestation policy.

---

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/mkcw/types/workload.go`

**Purpose**
Defines the persisted confidential-workload metadata format (`WorkloadConfig`) and per-TEE `tee_data` payload structs used by mkcw image generation.

**Important symbols/config**
- `WorkloadConfig` fields:
- `Type define.TeeType` (`sev`, `snp`, plus local `sev_no_es` extension).
- `TeeData string`: JSON-encoded per-TEE struct as string.
- `WorkloadID`, `CPUs`, `Memory` (`ram_mib`), `AttestationURL`.
- `SevWorkloadData`: `vendor_chain`, `attestation_server_pubkey`.
- `SnpWorkloadData`: `gen` CPU generation string.
- `SEV_NO_ES`: extra `TeeType` constant (`"sev_no_es"`) not in `define` package core constants.

**Dependencies**
- Imports `go.podman.io/buildah/define` for `TeeType`.
- Used by:
- `internal/mkcw/archive.go` (constructs and serializes `WorkloadConfig`, builds `TeeData` by TEE type).
- `internal/mkcw/workload.go` (reads/writes config appended to disk image with KRUN footer).
- `internal/mkcw/attest.go` (reads `Type`, `WorkloadID`, `CPUs`, `Memory`, `AttestationURL` for measurement and registration).
- `pkg/parse/parse.go` (CLI parsing/validation includes `sev_no_es`).

**Integration role**
- Central schema crossing CLI parsing, archive/image creation, runtime metadata embedding, and attestation registration.
- Bridges mkcw internal logic with libkrun-compatible config expectations.

**Risks**
- `TeeData` is a JSON-encoded string rather than typed union/object; weak compile-time guarantees and parsing ambiguity.
- `SnpWorkloadData.Generation` currently defaults to `"milan"` in generator path; may mismatch target hardware if not made configurable.
- `SEV_NO_ES` is a local extension that later gets canonicalized (to `SEV` in archive flow), which can obscure original intent if consumers expect strict type fidelity.

**Study notes**
- For behavior, follow:
- `archive.go` tee-data generation and type canonicalization.
- `workload.go` KRUN footer read/write format and size guards.
- `parse.go` `--cw` option validation path.


