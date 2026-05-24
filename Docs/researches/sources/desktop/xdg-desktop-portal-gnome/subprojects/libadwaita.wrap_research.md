# Research: sources/desktop/xdg-desktop-portal-gnome/subprojects/libadwaita.wrap

Source group: `group-017667-53027d00adbb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/xdg-desktop-portal-gnome/subprojects/libadwaita.wrap`

**Purpose**
- Meson wrap file pinning `libadwaita` as a git-fetched subproject dependency for this repository’s `xdg-desktop-portal-gnome` source tree.

**Important symbols / configuration**
- `[wrap-git]`
- `url = https://gitlab.gnome.org/GNOME/libadwaita.git`
- `revision = 1.6.beta`
- `depth = 1` (shallow clone)
- `[provide]`
- `dependency_names = libadwaita-1` (dependency name Meson can satisfy from this wrap)

**Dependencies**
- External upstream: GNOME GitLab `libadwaita`.
- Build-system dependency resolver: Meson subprojects/wrap mechanism.

**Integration role**
- Allows Meson to resolve `dependency('libadwaita-1')` from a vendored/fetched source when system dependency resolution is unavailable or configured to fall back to subprojects.

**Risks**
- `revision` uses a beta tag (`1.6.beta`), which may be less stable than a final release.
- Tag-based pinning can be mutable risk if upstream retags (lower likelihood than branch pinning, higher than immutable commit SHA).
- `depth = 1` improves speed but limits local history for debugging/bisecting.

**Study notes**
- Verify how this project configures Meson fallback (`--wrap-mode` / `dependency(..., fallback: ...)`) to confirm when this wrap is actually used.
- Check compatibility expectations between `xdg-desktop-portal-gnome` and `libadwaita` 1.6 beta APIs.

---

## `sources/desktop/xdg-desktop-portal-gnome/subprojects/libgxdp.wrap`

**Purpose**
- Meson wrap file pinning `libgxdp` as a git subproject dependency for `xdg-desktop-portal-gnome`.

**Important symbols / configuration**
- `[wrap-git]`
- `url = https://gitlab.gnome.org/GNOME/libgxdp.git`
- `revision = d5eca997aa2fea5af54fdd286d5c1e1aa7c76389` (immutable commit pin)
- `depth = 1`
- `[provide]`
- `dependency_names = libgxdp`

**Dependencies**
- External upstream: GNOME GitLab `libgxdp`.
- Meson wrap/subproject resolution.

**Integration role**
- Satisfies `dependency('libgxdp')` through subproject fetch/build, supporting reproducible builds when system package availability/version is unsuitable.

**Risks**
- Pinned commit may lag security or bugfix updates if not periodically reviewed.
- Shallow clone (`depth = 1`) can complicate source-level investigation/history tracing.
- Build behavior may vary across environments depending on Meson wrap mode and whether system `libgxdp` is preferred.

**Study notes**
- Commit SHA pinning is stronger for reproducibility than tag pinning; compare this with other wraps for consistency.
- Inspect parent Meson files to confirm whether `libgxdp` is hard-required, optional, or feature-gated.

