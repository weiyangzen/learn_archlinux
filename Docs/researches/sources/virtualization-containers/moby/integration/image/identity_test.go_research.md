# Research: sources/virtualization-containers/moby/integration/image/identity_test.go

Source group: `group-032719-32e9bbf1faaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/integration/image/commit_test.go`
- **Purpose:** Validates `ContainerCommit` behavior for env inheritance/expansion and userns ownership persistence across commit.
- **Important symbols/config:** `TestCommitInheritsEnv`, `TestUsernsCommit`; `ContainerCommitOptions{Changes, Reference}`; userns daemon via `daemon.WithUserNsRemap("default")`; Linux-only and non-rootless guards.
- **Dependencies:** `client`, integration `container` helpers (`Create`, `Run`, `RunAttach`, `IsStopped`), `daemon` test harness, `poll`.
- **Integration role:** Protects image metadata correctness (`Config.Env`) and filesystem UID/GID semantics after commit in remapped namespace setups.
- **Risks:** Platform-conditional skips reduce coverage (Windows/rootless/remote); relies on `busybox` and `stat -c` behavior.
- **Study notes:** Good regression surface for commit pipeline: config mutation, shell `$PATH` expansion, and layer ownership continuity.

## `sources/virtualization-containers/moby/integration/image/history_test.go`
- **Purpose:** Verifies image history API basics and cross-platform history stability (regression for non-native snapshot lookup failure).
- **Important symbols/config:** `TestAPIImagesHistory`, `TestAPIImageHistoryCrossPlatform`, helper `pullImageForPlatform`; BuildKit build (`BuilderBuildKit`), `ImageHistoryWithPlatform`.
- **Dependencies:** `build` helper, `fakecontext`, `ocispec.Platform`, raw `ImageBuild` response parsing (`GetImageIDFromBody`).
- **Integration role:** Ensures history works by ID/tag and with/without explicit platform selection for non-native images.
- **Risks:** Assumes `alpine` multi-platform availability; fixed expected history length (`3`) may be sensitive to build changes.
- **Study notes:** Useful reference for cross-platform API contract and expected non-negative layer sizes.

## `sources/virtualization-containers/moby/integration/image/identity_test.go`
- **Purpose:** Validates new identity metadata exposure rules across image list/inspect API versions.
- **Important symbols/config:** API gates `1.53`/`1.54`; query flags `identity=1`, `manifests=1`; helpers `imageListRaw`, `imageInspectRaw`; negative case enforces `identity requires manifests=1`.
- **Dependencies:** low-level `request.Get` JSON endpoint calls, `versions` package for daemon API checks.
- **Integration role:** Confirms backward-compatible shape changes and conditional field presence for identity-enabled responses.
- **Risks:** Environment-dependent skips when no images contain identity metadata; dynamic JSON map assertions are schema-fragile.
- **Study notes:** Clear contract: list identity is opt-in and manifest-scoped; inspect may expose identity in newer API.

## `sources/virtualization-containers/moby/integration/image/import_test.go`
- **Purpose:** Tests import robustness, platform assignment/rejection semantics, and malformed source handling.
- **Important symbols/config:** `TestImportExtremelyLargeImageWorks` (CVE regression), `ImageImportOptions{Platform}`, invalid platform matrix, bad source URL/path cases.
- **Dependencies:** `testutil.DevZero`, `daemon` sub-daemon startup, `containerd/errdefs`, `platforms`, `httptest`.
- **Integration role:** Guards import path against resource-exhaustion regressions and validates argument parsing/normalization.
- **Risks:** Very large stream test can be slow/flaky (arch-specific skip); behavior differs with snapshotter vs graphdriver.
- **Study notes:** Good map of accepted/rejected platform inputs and expected typed errors (`InvalidArgument`, `NotFound`).

## `sources/virtualization-containers/moby/integration/image/inspect_test.go`
- **Purpose:** Covers inspect response correctness for tags/digests, descriptor behavior, platform targeting, and manifest inclusion.
- **Important symbols/config:** regressions `#45556`, `#48747`, `#51566`; `ImageInspectWithRawResponse`, `ImageInspectWithPlatform`, `ImageInspectWithManifests`; snapshotter-vs-graphdriver branches.
- **Dependencies:** `specialimage` builders (`Dangling`, `MultiPlatform`, `LegacyManifest`), integration `iimage.Load`.
- **Integration role:** Validates inspect API shape and platform resolution logic in multi-platform stores.
- **Risks:** One key scenario currently `t.Skip` (missing minimal repro images); descriptor/manifests expectations depend on storage backend.
- **Study notes:** Central file for understanding inspect contract drift across storage backends and multi-platform images.

## `sources/virtualization-containers/moby/integration/image/list_test.go`
- **Purpose:** Exercises image listing filters, timestamp/range behavior, shared-size calculation, and manifests payload behavior by API/storage mode.
- **Important symbols/config:** filters `reference/since/until/before`, `SharedSize`, `Manifests`; API 1.46 vs 1.47 behavior checks.
- **Dependencies:** `container` commit/create helpers, `daemon` sub-daemon, `specialimage.MultiPlatform`, `cmpopts.SortSlices`.
- **Integration role:** Verifies list endpoint query semantics and compatibility boundaries.
- **Risks:** Millisecond sleeps + 1s API timestamp precision lead to order instability (explicitly handled); regex-like reference filter expectations may be subtle.
- **Study notes:** Important for consumer tooling relying on list filters and platform manifest reporting.

## `sources/virtualization-containers/moby/integration/image/load_test.go`
- **Purpose:** Ensures replacing a tagged image leaves previous image reachable as dangling.
- **Important symbols/config:** `TestLoadDanglingImages`; helper searches by tag and ID using `slices.IndexFunc`.
- **Dependencies:** `iimage.Load`, `specialimage.MultiLayerCustom`, `cerrdefs.ErrNotFound`.
- **Integration role:** Protects image-store consistency when retagging/reloading same repo tag to new content.
- **Risks:** Linux-only; asserts list visibility semantics that may vary if list defaults change.
- **Study notes:** Minimal but high-signal for tag move/dangling lifecycle.

## `sources/virtualization-containers/moby/integration/image/main_test.go`
- **Purpose:** Shared test harness setup for image integration suite.
- **Important symbols/config:** globals `testEnv`, `baseContext`; `TestMain` initializes tracing/env and ensures frozen Linux images; `setupTest` applies environment protections and cleanup.
- **Dependencies:** `internal/testutil`, `environment`, OpenTelemetry.
- **Integration role:** Establishes stable daemon/client context and cleanup guarantees across all tests.
- **Risks:** hard `panic` on env init failures; dependency on frozen image provisioning.
- **Study notes:** Key entry point for understanding per-test context lifecycle and cleanup behavior.

## `sources/virtualization-containers/moby/integration/image/prune_test.go`
- **Purpose:** Validates prune safety rules: do not delete used images (including dangling), prune ordering/tag handling, and negative label filters.
- **Important symbols/config:** regressions `#45732`, `#48063`, `#52334`; `ImagePruneOptions{Filters}` with `dangling`, `label!`; varied image reference forms (ID, truncated, digest refs).
- **Dependencies:** sub-daemon lifecycle, `container` run/create helpers, `specialimage` labeled/dangling generators, `cerrdefs`.
- **Integration role:** Protects GC behavior under active container references and filter-driven pruning.
- **Risks:** Heavy matrix can be time-consuming; snapshotter-specific cases skipped in graphdriver mode.
- **Study notes:** Strong reference for prune eligibility rules and expected delete/untag report semantics.

## `sources/virtualization-containers/moby/integration/image/pull_test.go`
- **Purpose:** Covers pull-time platform validation, digest/repo verification against remote, non-existing image error semantics, and dangling-preservation on retag/pull flow.
- **Important symbols/config:** `TestImagePullPlatformInvalid`, `TestImagePullStoredDigestForOtherRepo`, `TestImagePullNonExisting`, `TestImagePullKeepOldAsDangling`; helper `createTestImage`.
- **Dependencies:** containerd content store APIs, local registry harness, OCI manifest/config assembly, `cerrdefs`.
- **Integration role:** Ensures pull path enforces correct remote lookup and returns consistent errors.
- **Risks:** Local registry/sub-daemon requirements (non-Windows/non-remote); manual content creation complexity can hide subtle assumptions.
- **Study notes:** Valuable for understanding digest pinning security checks and pull error UX.

## `sources/virtualization-containers/moby/integration/image/remove_test.go`
- **Purpose:** Tests remove semantics across tag reassignment/orphaning, digest-based removal, platform-scoped deletion, and conflict/not-found behavior.
- **Important symbols/config:** `TestRemoveImageOrphaning`, `TestRemoveByDigest`, `TestRemoveWithPlatform`, `TestAPIImagesDelete`; `ImageRemoveOptions{Platforms, Force}`; helper `checkPlatformDeleted`.
- **Dependencies:** build/fakecontext for custom images, `specialimage.MultiPlatform`, `stringid.TruncateID`, `containerd/platforms`.
- **Integration role:** Guards deletion correctness in single- and multi-platform image stores.
- **Risks:** Snapshotter-only behavior for digest/platform cases; TODO indicates incomplete delete-report granularity expectations.
- **Study notes:** Good map of delete API response items (`Deleted` vs `Untagged`) and conflict contract.

## `sources/virtualization-containers/moby/integration/image/save_test.go`
- **Purpose:** Verifies image export correctness: timestamps, OCI layout content/annotations, multi-platform save/load selection, multi-image repo save, and preserved directory entries.
- **Important symbols/config:** helper `tarIndexFS`, `imageSaveManifestEntry`, `listTar`; tests for API gate `1.44`, `ImageSaveWithPlatforms`, `ImageLoadWithPlatforms`.
- **Dependencies:** tar/index tooling (`tar2go`), OCI spec parsing, compression handling, build/container helpers, `specialimage`.
- **Integration role:** High-coverage validation of archive format fidelity and platform-aware transport behavior.
- **Risks:** Large matrix and repeated pull/save/load cycles can be slow/flaky; expectations differ snapshotter vs graphdriver.
- **Study notes:** Core reference for save/load archive internals (`index.json`, `manifest.json`, blob digests, annotations).

## `sources/virtualization-containers/moby/integration/image/size_test.go`
- **Purpose:** Compatibility regression ensuring image sizes are never negative across API versions.
- **Important symbols/config:** tests latest vs `client.MinAPIVersion`.
- **Dependencies:** direct `client.New` with env config and API override.
- **Integration role:** Protects cross-version client/daemon contract for `ImageList` size fields.
- **Risks:** Minimal assertions beyond non-negativity; no backend-specific branching.
- **Study notes:** Small but important legacy compatibility check.

## `sources/virtualization-containers/moby/integration/image/tag_test.go`
- **Purpose:** Validates tag acceptance/rejection rules for repo names, official name normalization, and digest-like targets.
- **Important symbols/config:** tests for unprefixed/prefixed/official names, ambiguous digest-algorithm name rejection, digest-reference target rejection.
- **Dependencies:** `ImageTag`, `ImageInspect`, `assert/cmp` helpers.
- **Integration role:** Enforces tag parsing/normalization safety and prevents ambiguous digest/tag forms.
- **Risks:** One test includes TODO questioning utility (`TestTagOfficialNames`), so intent may be partially stale.
- **Study notes:** Useful for registry/name canonicalization and invalid-tag policy behavior.

