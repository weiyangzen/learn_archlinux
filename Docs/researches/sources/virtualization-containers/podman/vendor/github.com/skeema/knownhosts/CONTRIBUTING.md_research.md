# Research: sources/virtualization-containers/podman/vendor/github.com/skeema/knownhosts/CONTRIBUTING.md

Source group: `group-035491-42740c088656`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/skeema/knownhosts/CONTRIBUTING.md`
- **Purpose**: Contribution policy for `skeema/knownhosts`; defines PR workflow, testing expectations, compatibility constraints, and design boundaries.
- **Important symbols/configuration**:
  - Requires issue-first discussion before PRs.
  - Test guidance: `go test -cover`; CI reports coverage in GitHub Actions.
  - Enforces doc comments for exported types via linter.
  - Strong backward-compatibility requirement for exported API/signatures (large downstream usage).
  - Architectural rule: remain a thin wrapper over `golang.org/x/crypto/ssh/knownhosts`; avoid reimplementing core parsing/lookup logic.
- **Dependencies**: Process dependency on GitHub Issues/Actions and Go tooling; conceptual dependency on upstream `x/crypto/ssh/knownhosts`.
- **Integration role**: Governs how vendored dependency evolves upstream; relevant when rebasing/updating vendor code or proposing local patches.
- **Risks**:
  - Local modifications that diverge from wrapper philosophy can increase security/parser-drift risk.
  - API changes can break many dependents.
- **Study notes**:
  - Read before patching vendored code; prioritize minimal, compatibility-safe deltas.
  - If feature requires deeper parsing, mirror upstream approach: optional constructor/behavior split.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/skeema/knownhosts/LICENSE`
- **Purpose**: Apache License 2.0 terms for this vendored package.
- **Important symbols/configuration**:
  - Redistribution conditions: preserve license, notices, change markings.
  - Includes patent grant and patent-termination clause.
  - Warranty/liability disclaimers are explicit.
- **Dependencies**: Legal dependency for downstream redistribution/compliance.
- **Integration role**: Controls how Podman vendor tree can distribute/modify this code.
- **Risks**:
  - Compliance failures if license/notice propagation is omitted in derivative distributions.
- **Study notes**:
  - Keep `LICENSE` and attribution artifacts intact during vendor sync or repackaging.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/skeema/knownhosts/NOTICE`
- **Purpose**: Required attribution/notice text accompanying Apache-2.0 distribution.
- **Important symbols/configuration**:
  - Copyright attribution to Skeema LLC and contributors.
  - Repeats Apache-2.0 licensing statement.
- **Dependencies**: Tied to Apache-2.0 section 4(d) notice-handling.
- **Integration role**: Compliance artifact for redistribution of vendored dependency.
- **Risks**:
  - Dropping/altering notice during packaging may create legal/compliance issues.
- **Study notes**:
  - Preserve verbatim in vendor updates and release artifacts that require third-party notices.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/skeema/knownhosts/README.md`
- **Purpose**: High-level package rationale and usage guide for enhanced known_hosts management in Go.
- **Important symbols/configuration**:
  - Core constructors: `New` (no extra parsing) vs `NewDB` (extra parsing enabled).
  - Key APIs: `HostKeyCallback()`, `HostKeyAlgorithms(host)`, `WriteKnownHost(...)`.
  - Documents fixes/workarounds for upstream gaps: Go issues `#29286`, `#52056`; cert-authority + wildcard-port behavior in `v1.3.0`.
  - Advises optional permissive callback pattern for TOFU-like flows (`StrictHostKeyChecking` analogs).
- **Dependencies**:
  - `golang.org/x/crypto/ssh`
  - `golang.org/x/crypto/ssh/knownhosts`
- **Integration role**:
  - Explains how consumers should wire SSH config (`HostKeyAlgorithms` + callback) to avoid algorithm-mismatch failures.
  - Clarifies when extra file read (`NewDB`) is necessary for correctness.
- **Risks**:
  - Using permissive unknown-host acceptance can weaken security if not carefully scoped.
  - Choosing `New` instead of `NewDB` misses cert/wildcard fixes.
- **Study notes**:
  - Treat README examples as intended integration contract; map behavior choices to security posture and performance tolerance.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/skeema/knownhosts/knownhosts.go`
- **Purpose**: Implementation of thin wrapper around `x/crypto/ssh/knownhosts` adding host key lookup, algorithm derivation, CA-awareness, wildcard-port workaround, normalization/write helpers.
- **Important symbols/configuration**:
  - `type HostKeyDB`:
    - `callback ssh.HostKeyCallback`
    - `isCert map[string]bool` keyed by `filename:line`
    - `isWildcard map[string]bool` keyed by `filename:line`
  - `NewDB(files...)`:
    - Builds upstream callback via `xknownhosts.New`.
    - Re-scans files once to mark `@cert-authority` and wildcard host patterns.
  - `HostKeyDB.HostKeyCallback()`:
    - Returns wrapped callback only if wildcard patterns exist.
    - Retry logic for non-22 ports to emulate OpenSSH wildcard behavior; filters `Want` keys to wildcard lines.
  - `HostKeys(hostWithPort)`:
    - Uses bogus key trick (`fakePublicKey`) to force `*KeyError` and inspect `Want` keys.
    - Sorts by filename/line; annotates `Cert` when known.
  - `HostKeyAlgorithms(hostWithPort)`:
    - Deduplicates algorithms.
    - Expands RSA to include SHA-512 and SHA-256 preference entries.
    - Maps CA keys through `keyTypeToCertAlgo`.
  - Backward-compatibility API:
    - `type HostKeyCallback`, `New`, `ToDB`, helper `HostKeyAlgorithms(cb, host)`.
  - Error classifiers:
    - `IsHostKeyChanged(err)`, `IsHostUnknown(err)`.
  - Write/normalize helpers:
    - `Normalize` includes IPv6 fix compatibility behavior.
    - `Line`, `WriteKnownHost`, `WriteKnownHostCA`.
- **Dependencies**:
  - Standard libs: `bufio`, `bytes`, `encoding/base64`, `errors`, `fmt`, `io`, `net`, `os`, `sort`, `strings`.
  - External: `golang.org/x/crypto/ssh`, `golang.org/x/crypto/ssh/knownhosts`.
- **Integration role**:
  - Drop-in enhancement layer for SSH client setup; especially `ssh.ClientConfig.HostKeyAlgorithms` population and known_hosts update flows.
  - Preserves upstream parsing/validation as source of truth; only adds targeted metadata/edge-case handling.
- **Risks**:
  - Extra file read in `NewDB` can fail on file access/scanner errors (startup/runtime path sensitivity).
  - Wildcard retry mutates lookup semantics for nonstandard ports; behavior intentionally differs from upstream for OpenSSH alignment.
  - `WriteKnownHost` intentionally excludes `@cert-authority`; callers must use `WriteKnownHostCA` explicitly.
  - `keyTypeToCertAlgo` returns empty string for unknown types; future key types may require updates.
- **Study notes**:
  - Key design pattern: leverage upstream `KeyError.Want` rather than reimplement host matching.
  - Understand distinction between strict compatibility mode (`New`) and enhanced mode (`NewDB`), as this affects correctness/security behavior in SSH flows.


