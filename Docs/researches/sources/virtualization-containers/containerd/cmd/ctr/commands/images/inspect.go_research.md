# Research: sources/virtualization-containers/containerd/cmd/ctr/commands/images/inspect.go

Source group: `group-028331-9b63982cdfbd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/cmd/ctr/commands/images/convert.go`
- **Purpose:** Implements `ctr images convert` to rewrite image metadata/layers into new forms (uncompress, OCI media types, EROFS) and store result under a new reference.
- **Important symbols/configuration:** `convertCommand`; flags `--uncompress`, `--oci`, `--erofs`, `--erofs-compressors`, `--erofs-mkfs-options`, `--platform`, `--all-platforms`; option assembly via `[]converter.Opt`.
- **Dependencies:** `core/images/converter`, `converter/uncompress`, `converter/erofs`, `platforms`, `commands.NewClient`.
- **Integration role:** Thin CLI adapter that validates args/flags, builds conversion pipeline, then calls `converter.Convert(...)`; prints resulting target digest.
- **Risks:** `--erofs` accepts only `raw|zstd`; `--all-platforms` bypasses platform filter logic; combined layer conversion options are applied in append order and may conflict semantically if extended later.
- **Study notes:** Good reference for “option-builder” style command wiring and platform-default behavior (`DefaultStrict` when not all-platforms).

## `sources/virtualization-containers/containerd/cmd/ctr/commands/images/export.go`
- **Purpose:** Implements `ctr images export` to write one or more images as OCI tar archive.
- **Important symbols/configuration:** `exportCommand`; dual path via `--local`; archive flags `--skip-manifest-json`, `--skip-non-distributable`, `--platform`, `--all-platforms`.
- **Dependencies:** Local path uses `core/images/archive`; transfer path uses `core/transfer`, `transfer/archive`, `transfer/image`; progress via `ProgressHandler`.
- **Integration role:** Bridges CLI to either transfer API (`client.Transfer`) or direct daemon export (`client.Export`) while mapping equivalent options across two APIs.
- **Risks:** Option parity between local and transfer implementations can drift; output writer is always closed (safe for files, but closes `stdout` path logically via `defer w.Close()`).
- **Study notes:** Useful example of maintaining two execution backends with near-identical UX.

## `sources/virtualization-containers/containerd/cmd/ctr/commands/images/images.go`
- **Purpose:** Defines top-level `ctr images` command and core subcommands (`list`, `label`, `check`, `delete`, `prune` in this file).
- **Important symbols/configuration:** `Command` subcommand registry; `listCommand`, `setLabelsCommand`, `checkCommand`, `removeCommand`, `pruneCommand`.
- **Dependencies:** `core/images`, `pkg/progress`, `platforms`, `errdefs`, `log`, `commands.NewClient`.
- **Integration role:** Central CLI composition point for image lifecycle operations and metadata reporting.
- **Risks:** `prune --all` only protects images referenced by current containers; `check` accumulates partial errors and may return after mixed success; size/platform resolution failures are logged, not fatal.
- **Study notes:** Shows containerd CLI error style: continue per-item where possible, record first significant error for exit code.

## `sources/virtualization-containers/containerd/cmd/ctr/commands/images/import.go`
- **Purpose:** Implements `ctr images import` from tar stream (OCI and Docker variants), with optional unpack and reference rewriting.
- **Important symbols/configuration:** `importCommand`; extensive flags (`--base-name`, `--digests`, `--skip-digest-for-named`, `--index-name`, `--platform`, `--all-platforms`, `--no-unpack`, `--discard-unpacked-layers`, `--compress-blobs`, `--local`, `--sync-fs`).
- **Dependencies:** Transfer path: `transfer`, `transfer/archive`, `transfer/image`; local path: `client.Import` + `archive` translators + `diff.WithSyncFs`; lease handling via `client.WithLease`.
- **Integration role:** Handles backward-compatible local import path plus newer transfer-based path, including unpack behavior and label propagation.
- **Risks:** Flag compatibility differs by path (`--discard-unpacked-layers` requires local); default generated prefix is date-based and may overwrite behavior differs in transfer mode; unpack platform behavior intentionally not fully equivalent between paths.
- **Study notes:** Strong example of command complexity from API migration and compatibility constraints.

## `sources/virtualization-containers/containerd/cmd/ctr/commands/images/inspect.go`
- **Purpose:** Implements `ctr images inspect` and optional content verbosity.
- **Important symbols/configuration:** `inspectCommand`; `--content` toggles `display.Verbose`.
- **Dependencies:** `pkg/display` image tree printer, image/content services from client.
- **Integration role:** Read-only inspection adapter around `display.NewImageTreePrinter(...).PrintImageTree(...)`.
- **Risks:** Minimal logic; primary failures come from missing image or content access errors.
- **Study notes:** Canonical small command showing display subsystem usage.

## `sources/virtualization-containers/containerd/cmd/ctr/commands/images/mount.go`
- **Purpose:** Implements `ctr images mount` to unpack image and mount its rootfs snapshot to a target (or temporary bind mount).
- **Important symbols/configuration:** `mountCommand`; flags `--rw`, `--platform`, `--sync-fs`, `--expiration`; lease ID/key derived from target or random suffix.
- **Dependencies:** Snapshot APIs, mount manager activation, leases, `identity.ChainID`, `containerd.NewImageWithPlatform`.
- **Integration role:** Connects image metadata -> unpack -> chainID -> snapshot prepare/view -> mount activation -> host mount point output.
- **Risks:** `rand.Read` error is ignored; mount behavior differs for explicit vs implicit target; cleanup on mount failure is best-effort; lease reuse (`AlreadyExists`) path can mask stale state.
- **Study notes:** Important for understanding snapshot/lease lifecycle coupling in containerd CLI.

## `sources/virtualization-containers/containerd/cmd/ctr/commands/images/pull.go`
- **Purpose:** Implements `ctr images pull` with two backends: transfer API (default) and legacy local fetch/unpack (`--local`).
- **Important symbols/configuration:** `pullCommand`; platform flags, metadata flags (`--skip-metadata`, deprecated `--all-metadata`), `--print-chainid`, `--max-concurrent-downloads` (local-only), `--sync-fs`; embedded progress tree (`ProgressHandler`, `DisplayHierarchy`).
- **Dependencies:** `transfer/image/registry`, local `content.Fetch`, `images.Platforms`, unpack via `containerd.Image.Unpack`, chain ID via `identity.ChainID`.
- **Integration role:** Major ingress path from registries into content store/snapshots; also exports reusable progress rendering used by import/export/push transfer paths.
- **Risks:** Unsupported flags guarded by mode checks; transfer and local semantics differ (not fully symmetric); progress accounting is acknowledged as approximate; `metadata-only` branch depends on flag defined elsewhere.
- **Study notes:** Key file for understanding containerd’s ongoing migration from direct remote ops to transfer service abstractions.

## `sources/virtualization-containers/containerd/cmd/ctr/commands/images/push.go`
- **Purpose:** Implements `ctr images push` for remote publication, with transfer-mode default and local push fallback.
- **Important symbols/configuration:** `pushCommand`; optional `--manifest`/`--manifest-type`; `--platform`; `--allow-non-distributable-blobs`; `--max-concurrent-uploaded-layers`; `--local`.
- **Dependencies:** Transfer mode via `transfer/image/registry`; local mode via resolver + `client.Push`; progress via `content.Display`; concurrency via `errgroup`; custom `pushjobs` tracker over `docker.StatusTracker`.
- **Integration role:** Egress counterpart to pull; supports platform narrowing and non-distributable policy enforcement.
- **Risks:** Flag support differs by mode; local platform selection logic for manifest lists is heuristic (single-platform special case); progress goroutine timing can lag final state slightly by design.
- **Study notes:** Good example of concurrent push execution + UI loop separated by channels/ticker.

## `sources/virtualization-containers/containerd/cmd/ctr/commands/images/tag.go`
- **Purpose:** Implements `ctr images tag` to create additional references for an existing image.
- **Important symbols/configuration:** `tagCommand`; flags `--force`, `--local`, `--skip-reference-check`; supports multiple target refs in one invocation.
- **Dependencies:** Transfer path uses `client.Transfer(image.NewStore(ref), image.NewStore(target))`; local path uses `ImageService.Get/Create/Delete`; validation via `distribution/reference`.
- **Integration role:** Metadata-level ref management utility; often used after import/build/pull.
- **Risks:** `--force` behavior only in local mode; skipping reference check can permit invalid names until backend rejects; multi-target loop aborts on first error.
- **Study notes:** Shows divergence between transfer-based ref copy and explicit metadata mutation path.

## `sources/virtualization-containers/containerd/cmd/ctr/commands/images/unmount.go`
- **Purpose:** Implements `ctr images unmount` to unmount a previously mounted image rootfs and optionally remove snapshot/lease.
- **Important symbols/configuration:** `unmountCommand`; `--rm` toggles cleanup.
- **Dependencies:** `mount.UnmountAll`, snapshot service remove, lease delete.
- **Integration role:** Complements `mount.go`; ties filesystem unmount to containerd resource cleanup.
- **Risks:** Cleanup keyed by target string; mismatch with mount keying can leave artifacts; ignores not-found errors by design.
- **Study notes:** Important operational command for avoiding leaked snapshots/leases in manual workflows.

## `sources/virtualization-containers/containerd/cmd/ctr/commands/images/usage.go`
- **Purpose:** Implements `ctr images usage` to report per-snapshot disk usage chain for an unpacked image.
- **Important symbols/configuration:** `usageCommand`; snapshotter selection via `commands.SnapshotterFlags`; traverses parent chain from `identity.ChainID(diffIDs)`.
- **Dependencies:** `containerd.NewImage`, snapshot service `Usage` and `Stat`, formatting via `tabwriter` and `progress.Bytes`.
- **Integration role:** Diagnostic tool linking image rootfs lineage to snapshot resource consumption.
- **Risks:** Requires image already unpacked in selected snapshotter; any missing snapshot in parent chain fails the command.
- **Study notes:** Clear example of deriving runtime storage keys from image rootfs diff IDs.

