# Research: sources/virtualization-containers/moby/vendor/tags.cncf.io/container-device-interface/specs-go/version.go

Source group: `group-034551-a1a65b7fcd0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/tags.cncf.io/container-device-interface/specs-go/LICENSE`

**Purpose**
- Declares Apache License 2.0 terms for this vendored CDI Go package.

**Important Clauses / Configuration-Relevant Terms**
- Grants broad copyright and patent rights (Sections 2–3).
- Redistribution conditions require preserving license text, notices, and marking modifications (Section 4).
- Includes patent retaliation termination trigger if patent litigation is initiated (Section 3).
- Disclaims warranty/liability (`AS IS`) (Sections 7–8).

**Dependencies**
- No code/runtime dependency; legal dependency for reuse and redistribution compliance.

**Integration Role**
- Governs how Moby can vendor, modify, and redistribute `specs-go`.
- Implies downstream packaging should retain NOTICE/license obligations where applicable.

**Risks**
- Compliance risk if modified vendored files are redistributed without required notices/change markings.
- Legal risk if patent-litigation clause is ignored in enterprise policy review.

**Study Notes**
- Treat as authoritative license for this subtree; verify repository-level license tooling captures vendored Apache-2.0 components.

---

### FILE: `sources/virtualization-containers/moby/vendor/tags.cncf.io/container-device-interface/specs-go/config.go`

**Purpose**
- Defines core CDI spec data model used for JSON/YAML serialization and runtime edits to OCI container specs.

**Important Symbols / Configuration**
- `Spec`: top-level CDI document (`Version`, `Kind`, `Annotations`, `Devices`, `ContainerEdits`).
- `Device`: named device entry with optional per-device `Annotations` and `ContainerEdits`.
- `ContainerEdits`: mutation payload for OCI runtime config:
  - `Env`, `DeviceNodes`, `NetDevices`, `Hooks`, `Mounts`, `IntelRdt`, `AdditionalGIDs`.
- Supporting structs:
  - `DeviceNode` (path/type/major/minor/mode/uid/gid/hostPath),
  - `Mount` (host path -> container path + options/type),
  - `Hook`,
  - `IntelRdt`,
  - `LinuxNetDevice`.
- Version-gated fields are annotated in comments (v0.4.0, v0.5.0, v0.6.0, v0.7.0, v1.1.0).

**Dependencies**
- Direct import: Go `os` for `*os.FileMode`.
- Serialization contract via struct tags (`json`, `yaml`), consumed by external encoders.
- Logical dependency on version validation logic in `version.go`.

**Integration Role**
- Shared schema layer between CDI spec files and consumers (container runtime/device plugin integration path).
- Serves as canonical typed representation that downstream code validates and translates into OCI spec edits.

**Risks**
- Pointer-heavy optional fields (`*FileMode`, `*uint32`, slices of pointers) can introduce nil-handling bugs.
- Backward-compatibility risk if new fields are added without corresponding version checks.
- Ambiguity risk if both spec-level and device-level edits conflict (resolution behavior not defined in this file).

**Study Notes**
- Map each field to OCI runtime-spec equivalents during deeper trace.
- Track where merge/precedence between spec-level and per-device edits is implemented (not here).

---

### FILE: `sources/virtualization-containers/moby/vendor/tags.cncf.io/container-device-interface/specs-go/version.go`

**Purpose**
- Implements CDI spec version validation and minimum-required-version inference based on feature usage in `Spec`.

**Important Symbols / Configuration**
- Constants:
  - `CurrentVersion = "1.1.0"`,
  - known versions `v010`…`v110`,
  - `vEarliest = v030` (earliest supported).
- `validSpecVersions`: map of known versions to feature-detection functions (`requiredFunc`).
- Public APIs:
  - `ValidateVersion(spec *Spec) error`: validates declared version exists and is >= inferred minimum.
  - `MinimumRequiredVersion(spec *Spec) (string, error)`: returns inferred minimum version string.
- Internal helpers:
  - `newVersion`, `version.String`, `version.isGreaterThan`, `version.isLatest`.
  - `requiredVersionMap.isValidVersion`, `.requiredVersion`.
- Feature gates:
  - `requiresV040`: mount `Type`.
  - `requiresV050`: device name starting with digit, `DeviceNode.HostPath`.
  - `requiresV060`: annotations and dotted class part in `Kind`.
  - `requiresV070`: `IntelRdt`, `AdditionalGIDs`.
  - `requiresV110`: `IntelRdt.Schemata`, `EnableMonitoring`, `NetDevices`.
  - `requiresV080`/`requiresV100`: no data-model feature trigger (return false).

**Dependencies**
- Standard: `fmt`, `strings`.
- External: `golang.org/x/mod/semver` for semantic version comparison.
- Type dependency on `Spec` and nested structs from `config.go`.

**Integration Role**
- Central compatibility gate before accepting CDI specs.
- Protects consumers from declaring too-old version strings for newer fields/features.
- Encodes project policy about supported historical versions (notably v0.1/v0.2 recognized but minimum supported set starts at v0.3 via `vEarliest`).

**Risks**
- `requiredVersion` iterates a map (nondeterministic order), but logic is monotonic max and should still converge; early break at latest is safe only after latest detected.
- Version list and feature checks must be updated together; omission causes under-validation.
- `MinimumRequiredVersion` currently cannot fail yet returns `error`; API suggests future failure modes, but callers may over-assume meaningful errors now.

**Study Notes**
- When adding schema fields in `config.go`, mandatory follow-up is:
  1. add a new version constant,
  2. add detection function,
  3. wire into `validSpecVersions`,
  4. update `CurrentVersion`/tests in upstream package.
- Investigate upstream tests for edge cases around `Kind` parsing and annotation-triggered v0.6 inference.

