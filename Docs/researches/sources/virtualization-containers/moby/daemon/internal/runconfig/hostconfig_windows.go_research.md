# Research: sources/virtualization-containers/moby/daemon/internal/runconfig/hostconfig_windows.go

Source group: `group-032489-73175d3e4228`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/internal/runconfig/config.go`
- **Purpose:** Entry point for daemon-side decoding and validation of `container.CreateRequest` JSON payloads (`DecodeCreateRequest`).
- **Important symbols/config:**
  - `DecodeCreateRequest`: orchestration (`decodeCreateRequest` + `validateCreateRequest`).
  - `decodeCreateRequest`: applies defaults and required field checks (`Config` required; initializes `Volumes`, `HostConfig`, `PortBindings`, `NetworkingConfig`, `EndpointsConfig`; Unix-only default `NetworkMode=default` when empty).
  - `validateCreateRequest`: ordered validation chain (`validateNetMode`, `validateIsolation`, `validateQoS`, `validateResources`, `validatePrivileged`, `validateReadonlyRootfs`).
  - `loadJSON`: strict single-document decode; wraps decode errors in `invalidJSONError`; rejects trailing content.
- **Dependencies:** `api/types/container`, `api/types/network`, `pkg/sysinfo`, Go `encoding/json`, `runtime`.
- **Integration role:** Central normalization/guardrail layer before container creation proceeds deeper into daemon runtime logic.
- **Risks/edge cases:**
  - `loadJSON` decodes via `dec.Decode(&out)` where `out` is `any`; worth reviewing pointer semantics behavior carefully.
  - `dec.More()` is used to detect extra content; behavior around whitespace/multiple top-level documents should be validated against API expectations.
  - Defaulting `NetworkMode` differs by OS, preserving legacy behavior but can mask client omissions.
- **Study notes:** Track TODOs about replacing with `httputils.ReadJSON` and possible redundant platform checks; these hint at planned consolidation.

## `sources/virtualization-containers/moby/daemon/internal/runconfig/config_test.go`
- **Purpose:** Verifies `DecodeCreateRequest` behavior for fixture-based decoding and platform-specific validation paths.
- **Important symbols/config:**
  - `TestDecodeCreateRequest`: validates fixture decode for Windows/Unix examples; checks `Image`, `Entrypoint`, memory value.
  - `TestDecodeCreateRequestIsolation`: table-driven checks for valid/invalid isolation values with OS-conditional expectations.
  - `TestDecodeCreateRequestPrivileged`: Windows must reject `Privileged`; non-Windows allows it.
- **Dependencies:** fixture JSON files, `sysinfo.New()`, `containerd/errdefs` type checks, `gotest.tools` assertions.
- **Integration role:** Protects API contract and cross-platform validation behavior at request boundary.
- **Risks/coverage gaps:**
  - Test TODO notes reliance on current implementation (inline marshaled JSON vs immutable fixtures for all cases).
  - No direct tests here for trailing JSON or `invalidJSONError` unwrap behavior.
- **Study notes:** Useful as executable spec for expected daemon-visible errors and empty-response-on-error behavior.

## `sources/virtualization-containers/moby/daemon/internal/runconfig/errors.go`
- **Purpose:** Defines standardized invalid-argument error construction and JSON-specific error wrapper.
- **Important symbols/config:**
  - `validationError(msg)`: returns `cerrdefs.ErrInvalidArgument.WithMessage`.
  - `invalidJSONError`: wraps underlying decode error, custom `Error()`, `Unwrap()`, and `InvalidParameter()` marker.
- **Dependencies:** `containerd/errdefs`.
- **Integration role:** Ensures validation failures map to consistent error typing for API consumers and tests.
- **Risks:** Error message text is part of test expectations in multiple files; message changes may be breaking for tests/clients parsing strings.
- **Study notes:** `InvalidParameter()` marker suggests compatibility with typed error classification pipelines.

## `sources/virtualization-containers/moby/daemon/internal/runconfig/hostconfig.go`
- **Purpose:** Validates constraints specific to `network_mode=container:<id|name>` combinations.
- **Important symbols/config:**
  - `validateNetContainerMode`: rejects conflicting options (`Hostname`, `Links`, `DNS`, `ExtraHosts`, port publishing, `ExposedPorts`) when using container network namespace sharing.
  - Special handling: literal `"container"` without colon is treated separately (FIXME notes ambiguity with network name).
- **Dependencies:** `container.Config`, `container.HostConfig`.
- **Integration role:** Shared foundational network-mode rule set called by both Unix and Windows validators.
- **Risks:**
  - FIXME indicates potential false interpretation for a network literally named `"container"`.
  - Strict conflict checks may impact backward compatibility if client payloads include redundant fields.
- **Study notes:** This file is the canonical rule source for container-network-mode incompatibilities across platforms.

## `sources/virtualization-containers/moby/daemon/internal/runconfig/hostconfig_test.go`
- **Purpose:** Unix-only tests for resource validation logic.
- **Important symbols/config:**
  - `TestValidateResources`: table-driven checks for CPU realtime capability gating, rt runtime/period relation, and negative CPU shares handling.
  - Uses synthetic `sysinfo.SysInfo` flags (`CPURealtime`, `CPUShares`) to model kernel feature availability.
- **Dependencies:** build tag `!windows`, `container.Resources`, `sysinfo.SysInfo`, `errdefs` type assertions.
- **Integration role:** Guards platform-specific validation behavior for resource constraints before OCI runtime invocation.
- **Risks/coverage gaps:** Focused set; does not cover non-negative CPU share boundary nuances beyond `-1`.
- **Study notes:** Encodes intentional compatibility choice: only error on invalid `CPUShares` when feature is reported supported.

## `sources/virtualization-containers/moby/daemon/internal/runconfig/hostconfig_unix.go`
- **Purpose:** Unix/Linux-specific validation implementations for host config fields.
- **Important symbols/config:**
  - `validateNetMode`: extends shared container-mode checks with UTS/hostname and host-network+links conflicts.
  - `validateIsolation`: only valid isolation values per `hc.Isolation.IsValid()`; error mentions current `runtime.GOOS`.
  - `validateQoS`: rejects `IOMaximumBandwidth`/`IOMaximumIOps` on Unix.
  - `validateResources`: CPU realtime feature checks, runtime<=period rule, and conditional negative `CPUShares` rejection.
  - `validatePrivileged`, `validateReadonlyRootfs`: no-op (allowed).
- **Dependencies:** `runtime`, `fmt`, `container`, `sysinfo`.
- **Integration role:** Implements non-Windows policy invoked via `validateCreateRequest`.
- **Risks:**
  - Comment notes silent ignoring possibility when CPU shares unsupported; could surprise users.
  - QoS fields hard-rejected, so API clients need clear OS-aware config generation.
- **Study notes:** This is where daemon enforces “Unix supports privileged/readonly-rootfs” implicitly via no-op validators.

## `sources/virtualization-containers/moby/daemon/internal/runconfig/hostconfig_windows.go`
- **Purpose:** Windows-specific validation implementations for host config fields.
- **Important symbols/config:**
  - `validateNetMode`: shared checks + disallow `NetworkMode=container` with Hyper-V isolation.
  - `validateIsolation`: allows `default|process|hyperv` only.
  - `validateResources`: rejects CPU realtime knobs.
  - `validatePrivileged`: rejects privileged mode.
  - `validateReadonlyRootfs`: rejects read-only rootfs mode.
  - `validateQoS`: no-op (accepted by this layer).
- **Dependencies:** `fmt`, `container`, `sysinfo` (unused argument in `validateResources`).
- **Integration role:** Enforces Windows container capability model at request-validation boundary.
- **Risks:** Strong platform divergence; cross-platform tooling must avoid sending Unix-only knobs to Windows daemons.
- **Study notes:** Error strings are explicit and user-facing; tests assert on some of them, so wording stability matters.

