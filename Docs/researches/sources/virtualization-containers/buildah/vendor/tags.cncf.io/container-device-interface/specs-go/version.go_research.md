# Research: sources/virtualization-containers/buildah/vendor/tags.cncf.io/container-device-interface/specs-go/version.go

Source group: `group-028263-9c41a5edc8d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/tags.cncf.io/container-device-interface/specs-go/LICENSE`
- **Purpose**: Declares Apache License 2.0 terms for the vendored `specs-go` package.
- **Important symbols/configuration**: Not code; key legal clauses are copyright grant, patent grant/termination, redistribution conditions (`LICENSE` + `NOTICE` handling), warranty disclaimer, liability limitation.
- **Dependencies**: None at runtime; this is compliance metadata.
- **Integration role**: Governs how Buildah can vendor, modify, and redistribute this CDI spec package.
- **Risks**: Distribution/compliance risk if license text or required attribution/NOTICE handling is omitted in downstream packaging.
- **Study notes**: If this vendor subtree is updated, verify license continuity and whether upstream adds a `NOTICE` file requiring extra attribution flow.

### `sources/virtualization-containers/buildah/vendor/tags.cncf.io/container-device-interface/specs-go/config.go`
- **Purpose**: Defines core CDI spec data model types used for JSON/YAML serialization (`Spec`, `Device`, `ContainerEdits`, and nested structs).
- **Important symbols/configuration**:
  - `Spec`: top-level CDI document (`Version`, `Kind`, `Annotations`, `Devices`, `ContainerEdits`).
  - `Device`: named device entry with per-device edits.
  - `ContainerEdits`: OCI mutation payload (`Env`, `DeviceNodes`, `NetDevices`, `Hooks`, `Mounts`, `IntelRdt`, `AdditionalGIDs`).
  - Version-gated fields are annotated in comments (e.g., annotations v0.6.0, IntelRdt/GIDs v0.7.0, net devices + IntelRdt extensions v1.1.0).
  - `json`/`yaml` tags drive wire format; many fields are `omitempty`.
- **Dependencies**: Standard library `os` for `*os.FileMode`; otherwise pure type declarations.
- **Integration role**: Canonical schema consumed by CDI parsing/validation and by runtime code that translates CDI entries into OCI spec edits.
- **Risks**:
  - No validation in this file; invalid/incomplete objects can be constructed unless checked elsewhere.
  - Pointer-heavy optional fields (`*FileMode`, `*uint32`, etc.) require careful nil handling in consumers.
  - Wire compatibility depends on exact tag names/casing.
- **Study notes**: Cross-read with version checks (`version.go`) and any loader/unmarshal path to see where structural and semantic validation is enforced.

### `sources/virtualization-containers/buildah/vendor/tags.cncf.io/container-device-interface/specs-go/version.go`
- **Purpose**: Implements CDI spec version constants and feature-based minimum-version validation.
- **Important symbols/configuration**:
  - `CurrentVersion = "1.1.0"`, `vEarliest = v0.3.0`.
  - `validSpecVersions` maps known versions to feature detectors (`requiresV040`…`requiresV110`).
  - `ValidateVersion(spec)`:
    1. checks version is known,
    2. computes minimum required version from fields in `spec`,
    3. errors if declared version is too low.
  - `version` wrapper + `newVersion`, `String`, `isGreaterThan` use `golang.org/x/mod/semver`.
  - Feature detectors encode compatibility rules (e.g., mount `Type` => v0.4.0, `HostPath` => v0.5.0, annotations => v0.6.0, Intel RDT/GIDs => v0.7.0, NetDevices/IntelRdt advanced fields => v1.1.0).
- **Dependencies**: `fmt`, `strings`, and external `golang.org/x/mod/semver`.
- **Integration role**: Gatekeeper for accepting CDI specs and for emitting/normalizing version metadata against used fields.
- **Risks**:
  - `requiredVersionMap` methods partially reference global `validSpecVersions` instead of receiver `r`, reducing map-instance isolation and testability.
  - `MinimumRequiredVersion` currently never returns a non-nil error despite signature.
  - Correctness relies on detector coverage; new fields must be added both to structs and detector map.
- **Study notes**: When upgrading CDI version support, update constants, add detector(s), wire into `validSpecVersions`, and add regression tests for boundary cases (declared version lower than inferred minimum).

