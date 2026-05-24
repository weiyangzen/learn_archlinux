# Research: sources/desktop/gnome-shell/subprojects/jasmine-gjs.wrap

Source group: `group-010317-045155fe251e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/subprojects/gi-docgen.wrap`

**Purpose**
- Meson wrap definition to fetch `gi-docgen` as a git subproject for the GNOME Shell build.
- Exposes an executable provider so Meson can satisfy a `gi-docgen` tool dependency from this subproject.

**Important symbols/configuration**
- `[wrap-git]`:
  - `directory=gi-docgen`
  - `url=https://gitlab.gnome.org/GNOME/gi-docgen.git`
  - `push-url=ssh://git@gitlab.gnome.org:GNOME/gi-docgen.git`
  - `revision=main` (tracks branch tip, not pinned commit)
  - `depth=1` (shallow clone)
- `[provide] program_names = gi-docgen`

**Dependencies**
- Depends on network access to GNOME GitLab and Meson wrap/subproject machinery.
- Tool-level dependency: documentation generation workflows that invoke `gi-docgen`.

**Integration role**
- Lets the build system resolve `gi-docgen` from `subprojects/` when not installed system-wide.
- `program_names` indicates this subproject can satisfy `find_program('gi-docgen')`-style requirements.

**Risks**
- `revision=main` introduces non-reproducibility and possible breakage from upstream changes.
- Shallow clone may complicate debugging/bisecting subproject issues.

**Study notes**
- Check parent `meson.build` for whether this is required always vs optional docs path.
- For reproducible builds, consider pinning to a commit/tag instead of `main`.

---

## `sources/desktop/gnome-shell/subprojects/gvc.wrap`

**Purpose**
- Pins and fetches `libgnome-volume-control` (`gvc`) as a Meson git subproject.

**Important symbols/configuration**
- `[wrap-git]`:
  - `directory=gvc`
  - `url=https://gitlab.gnome.org/GNOME/libgnome-volume-control.git`
  - `push-url=ssh://git@gitlab.gnome.org:GNOME/libgnome-volume-control.git`
  - `revision=0a4eda0cdc2deb352bebc70ec697c42af46094e4` (pinned commit)
  - `depth=1`

**Dependencies**
- Requires GNOME GitLab availability and Meson subproject support.
- Downstream code likely links against GVC APIs for volume/audio control UI behavior.

**Integration role**
- Provides a fixed subproject snapshot, improving determinism relative to branch-based tracking.
- `directory=gvc` suggests local subproject path expectations in build scripts.

**Risks**
- Pinned commit may lag security/bug fixes upstream.
- With `depth=1`, updating or auditing history requires refetching deeper history manually.

**Study notes**
- Locate where `dependency('gvc', fallback: ...)` or equivalent is declared in GNOME Shell meson files.
- Track update cadence for this commit pin versus GNOME Shell release branches.

---

## `sources/desktop/gnome-shell/subprojects/jasmine-gjs.wrap`

**Purpose**
- Fetches `jasmine-gjs` test framework integration as a Meson subproject.
- Declares provided executable name `jasmine` for test invocation.

**Important symbols/configuration**
- `[wrap-git]`:
  - `directory=jasmine-gjs`
  - `url=https://github.com/ptomato/jasmine-gjs.git`
  - `revision=856465dddbd92e82e574891e1ebc79e17d7b708a` (pinned commit)
- `[provide] program_names = jasmine`

**Dependencies**
- External dependency source is GitHub (different host from GNOME GitLab wraps).
- Test infrastructure dependency for JS/GJS test runs using Jasmine CLI/program name.

**Integration role**
- Supplies `jasmine` program fallback via subproject, reducing reliance on host-installed test tools.
- Likely used only in test/developer workflows, not core runtime path.

**Risks**
- Single pinned commit may become stale with new GJS/runtime changes.
- Cross-host sourcing (GitHub vs GNOME infra) can affect availability/reproducibility policies.

**Study notes**
- Verify whether CI/test targets require this unconditionally or behind a `tests` option.
- Check if GNOME Shell expects specific `jasmine-gjs` behavior tied to this commit.

---

## `sources/desktop/gnome-shell/subprojects/libshew.wrap`

**Purpose**
- Wrap for fetching `libshew` as a Meson subproject dependency.

**Important symbols/configuration**
- `[wrap-git]`:
  - `url=https://gitlab.gnome.org/GNOME/libshew.git`
  - `revision=d16afc40412b565d2bbecf80335f54a19a978009` (pinned commit)
  - `depth=1`
- No explicit `directory` or `[provide]` section shown.

**Dependencies**
- Requires GNOME GitLab access and Meson wrap resolution.
- Dependency consumers are determined by parent meson files (not shown here).

**Integration role**
- Commit pin implies intent for stable, deterministic dependency snapshot.
- Absence of `[provide]` suggests integration may rely on normal subproject dependency objects rather than `program_names`.

**Risks**
- Missing explicit `directory` depends on Meson wrap defaults; verify expected checkout path to avoid path assumptions.
- Pinned revision may diverge from upstream fixes/features.

**Study notes**
- Confirm resolved subproject directory name in actual build tree.
- Inspect GNOME Shell `meson.build` for exact fallback/dependency wiring to `libshew`.

