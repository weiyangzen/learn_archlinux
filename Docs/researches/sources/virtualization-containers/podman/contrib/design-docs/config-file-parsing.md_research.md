# Research: sources/virtualization-containers/podman/contrib/design-docs/config-file-parsing.md

Source group: `group-034598-8deddb309a3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/contrib/design-docs/Conmonv3.md`
- **Purpose:** Proposes “Conmon v3” as a Rust reimplementation of Conmon with near drop-in CLI/API compatibility first, then later evolution; primary goals are pluggable logging, better error propagation, and maintainability.
- **Important symbols/configuration:** Target memory guidance (`~1.2–1.5MB` vs legacy `~600KB`), 1:1 conmon:container model retained, planned event-loop architecture (`epoll`, no Tokio), possible attach-session cap (example `128`), single active log plugin initially, built-in preferred drivers (`passthrough`, `k8s-file`, `journald`, maybe `json-file`), Podman 6.0 target.
- **Dependencies/touchpoints:** Podman/libpod conmon interface compatibility, CRI-O context, systemd/Quadlet constraints, Linux process primitives (`SIGCHLD`, PIDFD discussion), potential C-ABI plugin boundary for Rust FFI, BATS-based conmon E2E test strategy.
- **Integration role:** Foundational runtime-supervisor redesign that tries to avoid immediate Podman interface churn while enabling future features (exec consolidation, healthchecks, logging expansion).
- **Risks:** Resource growth vs edge constraints, plugin architecture complexity (in-proc dynamic linking vs IPC), security surface from untrusted container I/O, lockstep Podman/Conmon version coupling, large up-front testing debt.
- **Study notes:** Strongly emphasizes “compatibility first, architecture second-stage evolution”; explicit rejection rationale for both “patch legacy C conmon only” and “adopt conmon-rs.”

## `sources/virtualization-containers/podman/contrib/design-docs/README.md`
- **Purpose:** Defines process/policy for Podman design docs.
- **Important symbols/configuration:** Requires use of `TEMPLATE.md`; PR should contain only design doc and stay open at least 1 week for comment.
- **Dependencies/touchpoints:** Maintainer review workflow across affected components.
- **Integration role:** Governance gate before major feature implementation; establishes design docs as decision records.
- **Risks:** If not followed, late review churn and architectural rework risk increase.
- **Study notes:** Finalized design raises bar for later changes, but does not forbid changes; implemented-feature docs should be removed from tree (history remains in git).

## `sources/virtualization-containers/podman/contrib/design-docs/TEMPLATE.md`
- **Purpose:** Standard schema for proposing cross-project changes (Podman/Buildah/Skopeo/Netavark/libs).
- **Important symbols/configuration:** Mandatory sections include summary, objective, detailed description, use cases, release target, links, stakeholders, assignees, impacts (`CLI`, `Libpod`, `Others`), testing.
- **Dependencies/touchpoints:** Designed for public, reviewable context via links and stakeholder checklists.
- **Integration role:** Ensures proposals consistently expose scope, compatibility impact, ownership, and validation plan.
- **Risks:** Optional sections can lead to uneven depth if authors under-specify migration/testing details.
- **Study notes:** Good anchor for evaluating completeness of other docs in this directory.

## `sources/virtualization-containers/podman/contrib/design-docs/config-file-parsing.md`
- **Purpose:** Unifies config parsing across containers ecosystem files via new `go.podman.io/storage/pkg/configfile` package; aims for consistent path resolution, precedence, and behavior.
- **Important symbols/configuration:** Defines OS-specific search paths; adopts UAPI-style main-file fallback then layered drop-ins; `.conf`-only drop-ins; filename replacement across tiers plus lexicographic final ordering; env overrides (`CONTAINERS_<name>_CONF`, `_OVERRIDE`, special `CONTAINERS_CONF`); array append syntax via attributed strings.
- **Dependencies/touchpoints:** Container-libs monorepo, Podman/Buildah/Skopeo/c/image consumers, `SystemContext` fields for registries, docs/manpages, podman system service reload logic, trust/certs/policy handling.
- **Integration role:** Cross-cutting configuration substrate; likely major source of Podman 6 compatibility changes and behavior normalization.
- **Risks:** Breaking changes (storage.conf behavior, registries v1 removal, API removals), migration confusion, environment-variable compatibility regressions, concurrency concerns around current reload mechanism, broad blast radius across tools.
- **Study notes:** Very implementation-oriented design with explicit deprecations/removals and strong rationale for removing unsafe/low-value reload paths.

## `sources/virtualization-containers/podman/contrib/design-docs/import-ca-certs.md`
- **Purpose:** Adds automated import of host trusted CA certs into Podman machine guest OS.
- **Important symbols/configuration:** New machine setting/flags `--import-native-ca` on `machine init` and `machine set`; default `false`; host cert bundle exported to `host-ca-certs.pem` in machine data dir; guest install via anchors + `update-ca-trust`; restart required to reflect host cert add/remove.
- **Dependencies/touchpoints:** Go `crypto/x509` (`SystemCertPool`), Windows cert APIs via `x/sys/windows`, machine mount behavior with SCP fallback, machine docs/config updates in container-libs and Podman docs.
- **Integration role:** Improves TLS usability for enterprise/internal services and localhost dev cert scenarios in VM-backed Podman.
- **Risks:** Startup latency increase (provider-dependent), host-store variability by OS, failure paths in fetch/copy/install pipeline (design says warn and continue), default-off may limit adoption initially.
- **Study notes:** Includes measured startup deltas by provider and clear non-fatal error policy.

## `sources/virtualization-containers/podman/contrib/design-docs/podman6hld.md`
- **Purpose:** Portfolio-level high-level design for Podman 6 (Spring 2026), covering deprecations, defaults, subsystem initiatives, and release/branch timing.
- **Important symbols/configuration:** Planned removals/deprecations (`slirp4netns`, CNI code, cgroups v1, BoltDB option, `--network-cmd-path`, Windows 10 support, Intel Mac support); default machine provider shift to `libkrun`; machine provider-obfuscation UX changes; netavark roadmap items; list of `6.0`-labeled issues.
- **Dependencies/touchpoints:** Netavark/aardvark, container-libs config strategy, Podman Desktop alignment, machine image/update flow, Fedora release cadence assumptions.
- **Integration role:** Strategic umbrella tying multiple design-doc tracks (e.g., config parsing, new conmon, machine UX) into a coherent major-release plan.
- **Risks:** High coordination and sequencing risk across repos/projects, migration complexity for users and downstream tooling, platform-support contraction impacts, schedule coupling to Fedora and parallel Podman 5 maintenance.
- **Study notes:** Treat as directional planning document; many sections point to follow-on design docs for implementation-level decisions.

