# Research: sources/virtualization-containers/buildah/internal/mkcw/types/workload.go

Source group: `group-027269-5af05d70b01e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/internal/mkcw/types/attest.go`

- **Purpose:** Defines request and policy types used when registering a confidential workload with an attestation service (`RegistrationRequest`) plus TEE policy payload structures (`TeeConfig`, flags, minimum firmware).
- **Important symbols/configuration:**
  - `RegistrationRequest` fields: `workload_id`, `launch_measurement`, `passphrase`, `tee_config`.
  - `TeeConfig` contains runtime policy bits (`flags`) and minimum firmware version (`minfw`).
  - `TeeConfigFlagBits` encodes SEV/SNP policy bits as integers; constants include both SEV and SNP-specific values.
  - `TeeConfigMinFW{Major, Minor}` models minimum boot artifact/firmware version gate.
- **Dependencies:** No imports; depends on JSON tags and agreed external schema/contracts (attestation server + virTEE/libsev semantics in comments).
- **Integration role:** This file is the typed boundary between Buildah’s confidential workload metadata generation and remote attestation registration APIs.
- **Risks/edge cases:**
  - `TeeConfig` is carried as a **string** in `RegistrationRequest` (`tee_config`), implying JSON-in-JSON or opaque encoding; schema mismatch risk is high.
  - Flag constant namespace mixes SEV and SNP in one bit type, with overlapping bit values; correctness depends on tee-type-aware interpretation elsewhere.
  - Comments include uncertainty markers (`?`, `(?)`), signaling potentially incomplete/unstable mapping to upstream semantics.
- **Study notes:** Verify where `TeeConfig` is serialized/deserialized and whether validation enforces tee-specific flag sets and `minfw` requirements before sending requests.

### `sources/virtualization-containers/buildah/internal/mkcw/types/workload.go`

- **Purpose:** Defines image-embedded confidential workload configuration (`WorkloadConfig`) and tee-specific payloads for SEV/SNP.
- **Important symbols/configuration:**
  - `WorkloadConfig` fields: `tee` (`define.TeeType`), opaque `tee_data` string, `workload_id`, CPU/RAM sizing, and `attestation_url`.
  - `SevWorkloadData`: `vendor_chain`, `attestation_server_pubkey`.
  - `SnpWorkloadData`: `gen` CPU generation string (comment maps named generations to numeric eras).
  - `SEV_NO_ES` constant adds explicit tee type value `"sev_no_es"`.
- **Dependencies:** Imports `go.podman.io/buildah/define` for `TeeType`; schema compatibility with libkrun/oci2cw is implied by comments.
- **Integration role:** Acts as the on-disk/on-image contract (`/krun-sev.json`) consumed by runtime tooling to boot and attest confidential VMs/containers.
- **Risks/edge cases:**
  - `TeeData` is a string containing type-dependent JSON; weak type safety and late failure if `Type` and payload schema diverge.
  - `Type` comment mentions “others?” indicating potential unsupported/undefined tee variants.
  - CPU generation in SNP is free-form string; validation rules are not visible here.
- **Study notes:** Trace call sites that construct/parse `WorkloadConfig` to confirm strict validation of `tee`, `tee_data` schema, and required fields per tee type before image creation/runtime launch.

