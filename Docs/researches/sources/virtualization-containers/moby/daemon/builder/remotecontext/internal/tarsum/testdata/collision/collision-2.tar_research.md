# Research: sources/virtualization-containers/moby/daemon/builder/remotecontext/internal/tarsum/testdata/collision/collision-2.tar

Source group: `group-032397-b80fdce61f87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/daemon/builder/remotecontext/internal/tarsum/testdata/collision/collision-0.tar`
- **Purpose:** Collision fixture for TarSum duplicate-path handling; contains two `file` entries with identical path, testing order sensitivity.
- **Important symbols/configuration:** USTAR headers (`uname/gname: vbatts`, mode `0644`, size `6`), two different mtimes (`2014-09-05 04:18` and `04:19`), payloads `farts\n` then `HOWDY\n`.
- **Dependencies:** Consumed by `tarsum_test.go` (`testLayers` entry for `collision-0.tar`) and interpreted via `archive/tar` + TarSum logic.
- **Integration role:** Verifies TarSum final digest changes when same-path entries appear multiple times; expected digest is pinned in tests (`tarsum+sha256:7cabb5...f077`).
- **Risks:** Any archive rewrite (different tar tool, metadata normalization, line ending/content edits) will break expected checksum; duplicate-name semantics are easy to accidentally “simplify away.”
- **Study notes:** Standard 10 KiB tar size includes heavy zero padding; meaningful bytes are in the two file headers + two 6-byte bodies.

### FILE: `sources/virtualization-containers/moby/daemon/builder/remotecontext/internal/tarsum/testdata/collision/collision-1.tar`
- **Purpose:** Same logical duplicate-path scenario as `collision-0.tar`, but reversed entry order.
- **Important symbols/configuration:** Two `file` entries with same metadata classes and payload set, but order is `HOWDY\n` first, then `farts\n`.
- **Dependencies:** Referenced directly in `tarsum_test.go` as a paired comparator against `collision-0.tar`.
- **Integration role:** Confirms TarSum includes occurrence order for colliding paths (spec note in `tarsum_spec.md`), yielding a distinct digest (`tarsum+sha256:805fd3...c7f9`).
- **Risks:** If implementation regresses to path-only dedup or path-only sorting, this fixture would stop distinguishing order and miss a security-relevant regression.
- **Study notes:** Archive differs bytewise from `collision-0.tar`; same path name alone is not enough to predict TarSum identity.

### FILE: `sources/virtualization-containers/moby/daemon/builder/remotecontext/internal/tarsum/testdata/collision/collision-2.tar`
- **Purpose:** Single-entry control fixture representing the “newer collider” variant.
- **Important symbols/configuration:** One `file` entry (mtime `2014-09-05 04:19`) with body `HOWDY\n`.
- **Dependencies:** Used in `tarsum_test.go` to compare against duplicate-entry fixtures.
- **Integration role:** Ensures TarSum for a collapsed/single entry is distinct from multi-entry collision archives (`tarsum+sha256:85d2b8...147b`).
- **Risks:** Test intent can be misunderstood as content-only; metadata and archive structure (single vs duplicate) are both part of hash behavior.
- **Study notes:** Helps validate that duplicate-member handling is not equivalent to “last-write-wins filesystem view.”

### FILE: `sources/virtualization-containers/moby/daemon/builder/remotecontext/internal/tarsum/testdata/collision/collision-3.tar`
- **Purpose:** Single-entry control fixture for the other collider member (“older” variant).
- **Important symbols/configuration:** One `file` entry (mtime `2014-09-05 04:18`) with body `farts\n`.
- **Dependencies:** Referenced by `tarsum_test.go` as counterpart to `collision-2.tar` and duplicate fixtures.
- **Integration role:** Confirms distinct checksum for alternate single-entry content/mtime (`tarsum+sha256:cbe4de...eb19`), separating collision-order tests from plain content variants.
- **Risks:** Regeneration with altered timestamp/owner fields can silently invalidate expected hash even if visible payload text is unchanged.
- **Study notes:** Together with `collision-2.tar`, provides baseline “non-duplicate” anchors around the duplicate-path regression tests.

