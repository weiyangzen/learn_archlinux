# Research: sources/virtualization-containers/podman/vendor/github.com/seccomp/libseccomp-golang/seccomp_internal.go

Source group: `group-035467-a26f25cbeaeb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/github.com/seccomp/libseccomp-golang/.gitignore`
- **Purpose:** Ignore editor/patch artifacts in the vendored library (`*~`, `*.swp`, `*.orig`, `tags`).
- **Important symbols/config:** Pattern-only file; no build/runtime behavior.
- **Dependencies:** None.
- **Integration role:** Keeps upstream repo clean; irrelevant to Podman runtime behavior.
- **Risks:** Minimal; could miss other generated files, but harmless for vendor consumption.
- **Study notes:** Treat as upstream hygiene metadata.

## `sources/virtualization-containers/podman/vendor/github.com/seccomp/libseccomp-golang/.golangci.yml`
- **Purpose:** Lint/format policy for upstream development.
- **Important symbols/config:**
  - `version: "2"` (golangci config schema)
  - Formatter enabled: `gofumpt`
  - Exclusion preset: `std-error-handling`
  - `generated: disable` under exclusions
- **Dependencies:** `golangci-lint`, `gofumpt`.
- **Integration role:** Defines style/CI expectations for contributors; not used directly at Podman runtime.
- **Risks:** Lint exclusions can hide error-handling issues if overused.
- **Study notes:** Useful when syncing vendor updates or patching locally and wanting upstream-compatible style.

## `sources/virtualization-containers/podman/vendor/github.com/seccomp/libseccomp-golang/CHANGELOG`
- **Purpose:** Release history and compatibility/features timeline.
- **Important symbols/config (notable entries):**
  - `0.11.1` (2025-08-05): `"loong64"` alias in `GetArchFromString`.
  - `0.11.0` (2025-04-23): new arches (`LOONGARCH64`, `M68K`, `SH`, `SHEB`), precompute, transactions, `ExportBPFMem`, `WaitKill`.
  - `0.10.0` (2022-06-09): min libseccomp `2.3.1`, userspace notification API, module support.
  - `0.9.1`: security fix for CVE-2017-18367 logic bug.
- **Dependencies:** Tracks libseccomp/kernel API feature dependencies over time.
- **Integration role:** Critical for mapping Podman vendored code to required host libseccomp capabilities.
- **Risks:** If Podman assumes newer APIs than host libseccomp provides, functionality degrades or fails.
- **Study notes:** Use this as a quick compatibility matrix before debugging seccomp behavior on older distros.

## `sources/virtualization-containers/podman/vendor/github.com/seccomp/libseccomp-golang/CONTRIBUTING.md`
- **Purpose:** Upstream contribution workflow and quality requirements.
- **Important symbols/config:**
  - `make check` baseline.
  - DCO sign-off requirement (`git commit -s`).
  - Preferred path: GitHub PRs; email patches supported.
- **Dependencies:** `golangci-lint`, standard patch tooling.
- **Integration role:** Process document for maintaining vendor patches upstream.
- **Risks:** No direct runtime risk; process noncompliance slows/blocks upstreaming fixes.
- **Study notes:** Relevant if Podman carries local seccomp-golang patches and wants long-term maintenance upstream.

## `sources/virtualization-containers/podman/vendor/github.com/seccomp/libseccomp-golang/LICENSE`
- **Purpose:** License terms.
- **Important symbols/config:** BSD-2-Clause-style redistribution terms + warranty disclaimer.
- **Dependencies:** Legal/compliance only.
- **Integration role:** Governs vendoring/distribution rights in Podman artifacts.
- **Risks:** Compliance risk if notices are omitted in binary/source redistribution.
- **Study notes:** Confirm Podman packaging keeps required attribution/disclaimer text.

## `sources/virtualization-containers/podman/vendor/github.com/seccomp/libseccomp-golang/Makefile`
- **Purpose:** Developer/CI entry points for build, lint, test.
- **Important symbols/config:**
  - Targets: `check`, `check-build`, `check-syntax`, `fix-syntax`, `vet`, `test`, `lint`.
  - `TEST_TIMEOUT=10s` to fail quickly on hangs.
- **Dependencies:** Go toolchain, `golangci-lint`.
- **Integration role:** Upstream validation workflow; useful when verifying vendor patches.
- **Risks:** Very short timeout can create false negatives on slow/loaded CI hosts.
- **Study notes:** If reproducing issues locally, run `make check` first; timeout choice signals historical deadlock/hang sensitivity.

## `sources/virtualization-containers/podman/vendor/github.com/seccomp/libseccomp-golang/README.md`
- **Purpose:** Project overview, install instructions, release-signature verification guidance.
- **Important symbols/config:**
  - Package import/install: `go get github.com/seccomp/libseccomp-golang`.
  - Maintainer signing fingerprints for release tag verification.
- **Dependencies:** Go modules, libseccomp C library.
- **Integration role:** Canonical high-level docs for API intent and trust model (signed tags).
- **Risks:** If consumers skip signature checks, supply-chain trust is weaker.
- **Study notes:** Useful for provenance validation during vendor upgrades.

## `sources/virtualization-containers/podman/vendor/github.com/seccomp/libseccomp-golang/SECURITY.md`
- **Purpose:** Coordinated vulnerability disclosure and handling process.
- **Important symbols/config:**
  - Private reporting to maintainers.
  - Typical requested embargo window up to 90 days.
  - Suggests private fix workflow (GitHub Security features).
- **Dependencies:** Maintainer contact process, distro/security mailing lists.
- **Integration role:** Defines escalation path for security issues in vendored seccomp bindings.
- **Risks:** Stale maintainer contacts would delay reporting/mitigation.
- **Study notes:** For discovered seccomp-binding vulnerabilities affecting Podman, follow this process in parallel with Podman’s own security process.

## `sources/virtualization-containers/podman/vendor/github.com/seccomp/libseccomp-golang/seccomp.go`
- **Purpose:** Public Go API for seccomp filter management, syscall resolution, actions/conditions, filter export, notification, and transaction features.
- **Important symbols/config:**
  - Core exported types: `ScmpArch`, `ScmpAction`, `ScmpCompareOp`, `ScmpCondition`, `ScmpFilter`, notification structs.
  - Version/API surface: `VersionError`, `GetLibraryVersion`, `GetAPI`, `SetAPI`.
  - Arch/action/compare enums include newer arches and `ActNotify`, `ActLog`, `ActKillProcess`.
  - Rule APIs: `AddRule*`, `MakeCondition`.
  - Filter attribute APIs: `Get/SetNoNewPrivsBit`, `Get/SetLogBit`, `Get/SetSSB`, `Get/SetOptimize`, `Get/SetRawRC`, `Get/SetWaitKill`.
  - Export APIs: `ExportPFC`, `ExportBPF`, `ExportBPFMem`.
  - Notification APIs: `GetNotifFd`, `NotifReceive`, `NotifRespond`, `NotifIDValid`.
  - Transaction APIs: `TransactionStart/Commit/Reject`.
  - C compatibility stubs in preamble for libseccomp `<2.6.0` return `-EOPNOTSUPP` for new functions.
- **Dependencies:**
  - Heavy cgo dependency on `libseccomp` and Linux syscall semantics.
  - Uses helpers/validation from `seccomp_internal.go`.
  - Uses `sync.Mutex` for per-filter locking and `runtime.SetFinalizer` for release fallback.
- **Integration role:**
  - This is the vendored API Podman (or dependent packages) use to build/load seccomp profiles and interact with advanced libseccomp features.
  - Provides graceful error paths when host library/kernel lacks newer capabilities.
- **Risks:**
  - Behavior is host-version-sensitive; runtime feature availability depends on libseccomp + kernel API level.
  - `Merge` lock order (`f` then `src`) can deadlock in pathological concurrent cross-merge calls.
  - `Release` is not deterministic via finalizer; callers should explicitly release contexts in long-lived processes.
  - Feature setters/getters can return version/API-specific errors that callers must classify correctly.
- **Study notes:**
  - Start from `NewFilter` lifecycle: create -> set attrs/rules -> `Load` -> `Release`.
  - Track action encoding (`SetReturnCode` upper 16 bits) and validation rules.
  - For portability debugging, inspect `checkAPI`/version-gated methods and correlate with host libseccomp version.

## `sources/virtualization-containers/podman/vendor/github.com/seccomp/libseccomp-golang/seccomp_internal.go`
- **Purpose:** Internal cgo bridge and normalization layer between Go API and libseccomp C ABI.
- **Important symbols/config:**
  - Compile guard: hard error if libseccomp `<2.3.1`.
  - C macro fallback shims for missing constants/functions across libseccomp versions.
  - Internal enums/mappings: `scmpFilterAttr`, `toNative`/`fromNative` converters for arch/action/compare/attrs.
  - Central validation: `sanitizeArch`, `sanitizeAction`, `sanitizeCompareOp`.
  - Error translation: `errRc` maps negative rc to `syscall.Errno`.
  - Rule plumbing: `addRuleWrapper`, `addRuleGeneric` with C-side arg array allocation.
  - API/version checks: `checkVersion`, `checkAPI`, `ensureSupportedVersion`.
  - Notification internals: `notifSupported`, `notifReceive`, `notifRespond`, `notifIDValid`, native struct conversion.
- **Dependencies:**
  - cgo + `pkg-config: libseccomp`.
  - Linux errno conventions and seccomp notify structs.
- **Integration role:**
  - Provides compatibility layer enabling a single Go API to run across multiple libseccomp versions.
  - Encapsulates low-level C details so `seccomp.go` can stay mostly idiomatic Go.
- **Risks:**
  - Version-fallback stubs may make unsupported features fail at runtime (expected) but require strong caller error handling.
  - C allocation/interop paths (`make_arg_cmp_array`, notify alloc/free) are memory-safety critical.
  - Any mismatch in native constant mappings can cause subtle policy miscompilation.
  - `checkAPI` intentionally ignores `getAPI` errors and treats as level `0`; callers must interpret resulting `VersionError` correctly.
- **Study notes:**
  - For deep debugging, trace one path end-to-end: public method -> sanitizer -> `toNative` mapping -> C call -> `errRc`.
  - Pay special attention to arch/action conversion tables and fallback `ARCH_BAD` handling when porting to new architectures.

