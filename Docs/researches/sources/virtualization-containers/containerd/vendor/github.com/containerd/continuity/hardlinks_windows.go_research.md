# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/hardlinks_windows.go

Source group: `group-028748-cd4a21b50cf1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/.gitignore](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/.gitignore)
- Purpose: Excludes Go build/test artifacts and temp outputs from VCS.
- Important symbols/configuration: Patterns for objects/libs (`*.o`, `*.a`, `*.so`), Go test/build outputs (`*.test`, `*.prof`, `_testmain.go`), and temp dirs (`_obj`, `_test`, `bin`).
- Dependencies: Implicitly tied to Go toolchain output naming.
- Integration role: Keeps vendored continuity subtree clean when developed standalone.
- Risks: Missing modern artifact patterns could let new generated files leak into commits.
- Study notes: Old architecture globs (`*.[568vq]`) suggest long-lived compatibility history.

## [sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/.golangci.yml](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/.golangci.yml)
- Purpose: Lint policy for continuity.
- Important symbols/configuration: Enables `gofmt/goimports/govet/staticcheck/revive` etc; disables `errcheck`; excludes revive `unused-parameter`; `timeout: 3m`.
- Dependencies: `golangci-lint` plus enabled linters.
- Integration role: Referenced by `Makefile` lint targets, including CLI subdir lint.
- Risks: `errcheck` disabled can hide unchecked errors; revive exclusion can hide API hygiene issues.
- Study notes: Policy favors practicality over strict error handling.

## [sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/.mailmap](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/.mailmap)
- Purpose: Canonicalizes contributor identities across historical emails.
- Important symbols/configuration: Maps multiple email aliases to one canonical name/email.
- Dependencies: Git tooling (`git shortlog`, `git log`) honoring `.mailmap`.
- Integration role: Feeds deterministic `AUTHORS` generation in `Makefile`.
- Risks: Incomplete mappings can fragment attribution.
- Study notes: Useful for provenance tracking in long-lived OSS projects.

## [sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/AUTHORS](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/AUTHORS)
- Purpose: Human-readable contributor list.
- Important symbols/configuration: Plain `Name <email>` entries.
- Dependencies: Generated/maintained from git history and `.mailmap`.
- Integration role: Included in `make all` workflow.
- Risks: Can drift from actual history if not regenerated.
- Study notes: Contains duplicate real-world identities under normalized or historical forms.

## [sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/LICENSE](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/LICENSE)
- Purpose: Defines legal terms (Apache License 2.0).
- Important symbols/configuration: Patent grant, redistribution conditions, warranty disclaimer.
- Dependencies: None runtime; legal dependency for redistribution/compliance.
- Integration role: Governs vendored use inside containerd.
- Risks: Downstream modifications must preserve notices/conditions.
- Study notes: Standard Apache-2.0 text plus containerd copyright footer.

## [sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/Makefile](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/Makefile)
- Purpose: Build/lint/test automation for library and `cmd/continuity`.
- Important symbols/configuration: `PACKAGES` via `go list -mod=vendor`; `root-test` computes packages using `testutil.RequiresRoot`; binary output at `${PREFIX}/bin/continuity`.
- Dependencies: Go toolchain, git, golangci-lint, optional sudo for root tests.
- Integration role: Primary developer entrypoint (`make`, CI-like local flow).
- Risks: Root-test discovery relies on grep heuristics; mixed `-mod=vendor` and `-mod=mod` behavior can surprise reproducibility.
- Study notes: `all` target regenerates `AUTHORS`, then clean/lint/build/test/binaries.

## [sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/README.md](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/README.md)
- Purpose: High-level project description and CLI usage.
- Important symbols/configuration: Manifest protobuf concept; `build/ls/verify/apply` command examples; Linux-first platform note.
- Dependencies: References proto schema and containerd governance docs.
- Integration role: Onboarding doc for contributors/users of manifest tooling.
- Risks: Examples may drift from current CLI behavior if commands evolve.
- Study notes: Positions continuity as transport-agnostic filesystem metadata layer.

## [sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/context.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/context.go)
- Purpose: Core filesystem context abstraction for resource discovery, verify, and apply.
- Important symbols/configuration: `Context` interface, `ContextOptions`, `NewContextWithOptions`, `Resource`, `Verify`, `Apply`, `Walk`, `resolveXAttrs`.
- Dependencies: Internal `driver`, `pathdriver`, `devices`; external `opencontainers/go-digest`.
- Integration role: Execution engine used by manifest build/verify/apply flows.
- Risks: Path containment uses `strings.HasPrefix` (boundary-sensitive); UID mismatch error message prints `resource.GID()` (likely typo); symlink/device/xattr support depends on driver capabilities.
- Study notes: Supports content checkout via `ContentProvider` digests, enabling metadata+content restoration.

## [sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/digests.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/digests.go)
- Purpose: Digest abstraction and digest-set reconciliation helpers.
- Important symbols/configuration: `Digester`, `ContentProvider`, `simpleDigester`, `uniqifyDigests`, `digestsMatch`.
- Dependencies: `opencontainers/go-digest`.
- Integration role: Used in file hashing, manifest verification, and merge of hardlinked resources.
- Risks: `digestsMatch` only needs overlap (not strict equality), so weaker than full digest-set equivalence.
- Study notes: Stable sort + per-algorithm conflict detection prevents contradictory digests.

## [sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/groups_unix.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/groups_unix.go)
- Purpose: Unix `/etc/group` parsing utilities (currently unused/deadcode).
- Important symbols/configuration: `groupIndex`, `parseGroups`, `getGroupName`.
- Dependencies: Host `/etc/group`.
- Integration role: Ancillary identity helper; not in main manifest path.
- Risks: Parsing assumes strict 4-field lines; empty member list parsing yields `[""]`; host-specific behavior.
- Study notes: `//nolint:unused,deadcode` and TODO indicate incomplete/experimental status.

## [sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/hardlinks.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/hardlinks.go)
- Purpose: Tracks candidate hardlinked resources and merges them.
- Important symbols/configuration: `hardlinkManager`, `Add`, `Merge`, `errNotAHardLink`.
- Dependencies: `newHardlinkKey` platform impl + `Merge` resource merger.
- Integration role: Called from `BuildManifest` to coalesce same inode/dev entries.
- Risks: Error text typo (“entrys”); correctness depends on platform key reliability.
- Study notes: Stores raw resources first, canonicalizes later.

## [sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/hardlinks_unix.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/hardlinks_unix.go)
- Purpose: Unix hardlink identity keying.
- Important symbols/configuration: `hardlinkKey{dev,inode}`, `newHardlinkKey` using `syscall.Stat_t` and `Nlink`.
- Dependencies: Unix stat metadata.
- Integration role: Enables dedup/merge of hardlinked resources during manifest build/verify.
- Risks: Filesystems with unreliable link counts can under-detect hardlinks (noted by TODO).
- Study notes: Explicitly non-Windows build.

## [sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/hardlinks_windows.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/hardlinks_windows.go)
- Purpose: Windows placeholder hardlink handling.
- Important symbols/configuration: `newHardlinkKey` always returns `errNotAHardLink`.
- Dependencies: None substantial yet.
- Integration role: Disables hardlink merge logic on Windows.
- Risks: Hardlink relationships are not represented on Windows manifests.
- Study notes: Comment points to potential future implementation from Go internals.

## [sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/ioutils.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/ioutils.go)
- Purpose: Atomic file write helper.
- Important symbols/configuration: `AtomicWriteFile`, internal `atomicWriteFile` using temp file + `Sync` + `Rename`.
- Dependencies: OS filesystem semantics for atomic rename in same directory.
- Integration role: Used by context checkout to safely materialize file contents.
- Risks: Atomicity guarantees are filesystem/OS dependent; no explicit cleanup on rename failure.
- Study notes: Enforces size check (`io.ErrShortWrite`) and sets permissions before write completion.

## [sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/manifest.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/manifest.go)
- Purpose: Manifest model plus protobuf/text marshal, build, verify, apply orchestration.
- Important symbols/configuration: `Manifest{Resources}`, `Unmarshal/Marshal/MarshalText`, `BuildManifest`, `VerifyManifest`, `ApplyManifest`.
- Dependencies: `proto` package types (`pb.Manifest`), protobuf runtime, `Context` + hardlink manager.
- Integration role: Central API surface for consumers of continuity metadata.
- Risks: `VerifyManifest/ApplyManifest` fail fast on first error (no aggregated reporting).
- Study notes: `BuildManifest` skips root and unknown resources (`ErrNotFound`) intentionally.

## [sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/resource.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/resource.go)
- Purpose: Core resource type system, merging semantics, and proto conversion.
- Important symbols/configuration: Interfaces (`Resource`, `RegularFile`, `Directory`, `SymLink`, `Device`, `NamedPipe`, `Hardlinkable`, `XAttrer`), `Merge`, `toProto`, `fromProto`.
- Dependencies: Proto schema package and digest library.
- Integration role: Canonical in-memory representation used by context and manifest logic.
- Risks: `fromProto` does not validate digest strings; merge equality uses strict xattr equality (can reject semantically equivalent-but-ordered-different byte slices only if bytes differ, which is fine); hardlink semantics extend to devices/pipes, which is niche.
- Study notes: Defensive copying of slices/maps reduces aliasing bugs.

## [sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/resource_unix.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/resource_unix.go)
- Purpose: Unix base resource extraction (mode/uid/gid/path).
- Important symbols/configuration: `newBaseResource` reads `syscall.Stat_t` for UID/GID.
- Dependencies: Unix stat structures.
- Integration role: Called by `context.Resource` before type-specific augmentation.
- Risks: UID/GID are host values; TODO notes portability/mapping gap for container contexts.
- Study notes: Hard-fails if `fi.Sys()` is not `*syscall.Stat_t`.

## [sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/resource_windows.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/resource_windows.go)
- Purpose: Windows base resource extraction fallback.
- Important symbols/configuration: `newBaseResource` sets path+mode only.
- Dependencies: Windows `os.FileInfo` mode.
- Integration role: Enables cross-platform compile while omitting UID/GID semantics.
- Risks: No UID/GID population can reduce fidelity versus Unix manifests.
- Study notes: Minimal implementation matches platform differences in ownership modeling.

