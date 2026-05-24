# Research: sources/desktop/mutter/subprojects/gi-docgen.wrap

Source group: `group-011725-45bccfc4e577`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/subprojects/gi-docgen.wrap`

**Purpose**  
Meson wrap definition to fetch `gi-docgen` as a git subproject so Mutter can use GNOME’s GI-based documentation generator during build/doc workflows.

**Important symbols / configuration**  
- `[wrap-git]`
- `directory=gi-docgen`
- `url=https://gitlab.gnome.org/GNOME/gi-docgen.git`
- `push-url=ssh://git@gitlab.gnome.org:GNOME/gi-docgen.git`
- `revision=main`
- `depth=1`
- `[provide] program_names = gi-docgen`

**Dependencies and integration role**  
- Provides a **program/tool** (`gi-docgen`), not a linkable library dependency.
- Integrates with Meson’s subproject/provide resolution so build scripts can find `gi-docgen` without global install.

**Risks**  
- Tracking `revision=main` is non-reproducible and can break unexpectedly across time.
- `depth=1` speeds fetches but reduces local history for debugging bisects.
- `push-url` is write-oriented metadata; usually harmless, but unnecessary for read-only CI environments.

**Study notes**  
- Check Mutter `meson.build` for where `find_program('gi-docgen')` or documentation targets consume this.
- If reproducibility matters, pin to a commit hash or stable tag instead of `main`.

---

## `sources/desktop/mutter/subprojects/gvdb.wrap`

**Purpose**  
Pins and fetches `gvdb` as a Meson subproject dependency used by Mutter components needing GVDB functionality.

**Important symbols / configuration**  
- `[wrap-git]`
- `directory = gvdb`
- `url = https://gitlab.gnome.org/GNOME/gvdb.git`
- `revision = b54bc5da25127ef416858a3ad92e57159ff565b3`
- `depth = 1`
- `[provide] dependency_names = gvdb`

**Dependencies and integration role**  
- Provides a **Meson dependency** name (`gvdb`) for `dependency('gvdb')` resolution in parent build files.
- Commit-pinned revision improves deterministic builds versus branch tracking.

**Risks**  
- Exact commit pin can age and miss upstream fixes/security patches.
- `depth=1` still limits troubleshooting history.
- If parent build expects newer API than pinned commit, integration mismatch can occur.

**Study notes**  
- Locate Mutter callsites using `dependency('gvdb')` to confirm required API/features against pinned commit.
- Compare this pin with distro packaging versions if debugging behavior differences.

---

## `sources/desktop/mutter/subprojects/sysprof.wrap`

**Purpose**  
Fetches `sysprof` source as a Meson subproject, likely for profiling/tracing-related build integration in Mutter.

**Important symbols / configuration**  
- `[wrap-git]`
- `directory=sysprof`
- `url=https://gitlab.gnome.org/GNOME/sysprof.git`
- `revision=02e50efa49885a5a20a84a8cd7feda10ae7e7e98`
- No `[provide]` section present in this snippet.

**Dependencies and integration role**  
- Commit-pinned subproject source suggests controlled versioning.
- Absence of `[provide]` implies parent build may reference subproject artifacts directly (or via internal Meson config) rather than wrap-level dependency/program aliasing.

**Risks**  
- Without `[provide]`, integration is more tightly coupled to explicit subproject wiring in `meson.build`; fragile if names/layout change upstream.
- Pin may become stale relative to Mutter expectations over time.

**Study notes**  
- Inspect parent Meson files for `subproject('sysprof')`, fallback deps, or feature options gating sysprof usage.
- Confirm whether sysprof is optional tooling, runtime feature, or developer-only instrumentation path.

