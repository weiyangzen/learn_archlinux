# Research: sources/desktop/xdg-desktop-portal/subprojects/libglnx.wrap

Source group: `group-017760-7717f419f780`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/xdg-desktop-portal/subprojects/conftest.py`

### Purpose
Disables pytest test collection for this `subprojects/` tree.

### Important symbols / configuration
- `collect_ignore_glob = ["*"]`
  - Pytest hook variable telling collector to ignore all files in this directory scope.

### Dependencies
- Implicit dependency on `pytest` discovery behavior.
- No runtime code dependencies.

### Integration role
Prevents vendored Meson subproject sources from being treated as local Python test targets during repository-wide test runs, reducing noise and accidental failures.

### Risks
- If someone later adds intentional Python tests under `subprojects/`, they will be silently skipped.
- Broad ignore may hide useful validation if this directory ever gains first-party Python tooling.

### Study notes
- Check parent-level pytest config to confirm ignore scope is only for vendored code.
- If selective test enablement is needed later, replace `"*"` with narrower globs.

---

## `sources/desktop/xdg-desktop-portal/subprojects/gvdb.wrap`

### Purpose
Pins Meson WrapDB-style git source for `gvdb` as a vendored subproject dependency.

### Important symbols / configuration
- `[wrap-git]` source type.
- `url = https://gitlab.gnome.org/GNOME/gvdb.git`
- `revision = c6f2359cc1d00f16e0a0e2527fa0bc1882b8b5ab` (exact commit pin for reproducibility).
- `depth = 1` (shallow clone for speed/size).

### Dependencies
- Meson subproject/wrap mechanism.
- Network access to GNOME GitLab unless mirrored/cached.
- `gvdb` consumed by upstream build logic (not shown here).

### Integration role
Supplies a deterministic external source snapshot when system `gvdb` is unavailable or when project enforces bundled dependency resolution.

### Risks
- Pinned commit can become stale (security/bug fixes missed).
- Shallow clone may complicate patching/debugging history.
- Build fragility if upstream URL/revision becomes unreachable.

### Study notes
- Identify in `meson.build` where `subproject('gvdb')` or fallback logic is used.
- Confirm whether distro/system package override is supported to avoid unnecessary vendoring.

---

## `sources/desktop/xdg-desktop-portal/subprojects/libglnx.wrap`

### Purpose
Defines vendored git source for `libglnx` and exposes a dependency alias for Meson consumers.

### Important symbols / configuration
- `[wrap-git]`
  - `url = https://gitlab.gnome.org/GNOME/libglnx.git`
  - `revision = ff64d52116ae74f0d25e24f089db28921ea171ff`
  - `depth = 1`
- `[provide]`
  - `libglnx=libglnx_dep`
  - Maps dependency name requests (`dependency('libglnx')` via wrap fallback path) to subproject-exported variable `libglnx_dep`.

### Dependencies
- Meson wrap/subproject resolver.
- `libglnx` Meson project must export `libglnx_dep`.
- Network access to GNOME GitLab for fetch.

### Integration role
Ensures consistent acquisition and wiring of `libglnx` into the build graph, with the `provide` stanza smoothing dependency lookup from parent project code.

### Risks
- Alias mismatch risk if upstream changes exported dep variable name.
- Same staleness/reachability concerns as other pinned git wraps.
- Shallow fetch limits historical inspection during troubleshooting.

### Study notes
- Verify parent `meson.build` dependency fallback patterns and whether they rely on `dependency('libglnx')`.
- Track revision updates alongside upstream `xdg-desktop-portal` dependency policy to avoid divergence.

