# Research: sources/base-system/systemd/mkosi/mkosi.tools.conf/mkosi.conf.d/ubuntu/mkosi.conf.d/non-x86.conf

Source group: `group-008552-c64deef57cf3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/mkosi/mkosi.tools.conf/mkosi.conf.d/ubuntu/mkosi.conf.d/non-x86.conf`

**Purpose**
- Applies Ubuntu `noble` mkosi build customization for non-`x86`/`x86-64` architectures.
- Ensures the build uses a ports-specific backports source file.

**Important symbols/config**
- `[Match]`
  - `Architecture=!x86-64`
  - `Architecture=!x86`
  - `Release=noble`
- `[Build]`
  - `SandboxTrees=%D/.../noble-backports-ports.sources:/etc/apt/sources.list.d/noble-backports-ports.sources`
- The `!` architecture matches indicate exclusion of x86 families, so this config is selected for other arches.

**Dependencies**
- Depends on mkosi config matching semantics (`[Match]` evaluation and architecture naming).
- Requires source file at:
  - `%D/mkosi/mkosi.conf.d/ubuntu/noble-backports-ports.sources`
- Depends on Ubuntu APT behavior for `/etc/apt/sources.list.d/*.sources`.

**Integration role**
- Part of arch-specific split between standard Ubuntu archive and Ubuntu ports archive.
- Injects the correct `.sources` file into sandboxed build root so APT resolves package metadata from the intended archive.

**Risks**
- Architecture naming mismatch (e.g., arm64 vs aarch64 mapping) could prevent match.
- Missing/renamed `noble-backports-ports.sources` breaks backports availability.
- If both x86 and non-x86 files accidentally match due to syntax misuse elsewhere, source-list conflicts could occur.

**Study notes**
- Verify mkosi match logic for multiple `Architecture=` lines (AND/OR behavior with `!`).
- Confirm `%D` expansion source and whether path is stable across tooling invocations.
- Check resulting in-image `/etc/apt/sources.list.d/` contents during CI builds for non-x86 targets.

---

## `sources/base-system/systemd/mkosi/mkosi.tools.conf/mkosi.conf.d/ubuntu/mkosi.conf.d/x86.conf`

**Purpose**
- Applies Ubuntu `noble` mkosi build customization for `x86` and `x86-64`.
- Uses the main-archive backports source file (non-ports).

**Important symbols/config**
- `[Match]`
  - `Architecture=|x86-64`
  - `Architecture=|x86`
  - `Release=noble`
- `[Build]`
  - `SandboxTrees=%D/.../noble-backports.sources:/etc/apt/sources.list.d/noble-backports.sources`
- The `|` architecture matches indicate inclusion of x86 families.

**Dependencies**
- Depends on mkosi parser handling `|` architecture match syntax correctly.
- Requires source file at:
  - `%D/mkosi/mkosi.conf.d/ubuntu/noble-backports.sources`
- Depends on Ubuntu `noble` repository layout and `.sources` file format compatibility.

**Integration role**
- Counterpart to `non-x86.conf`; together they route apt source selection by architecture.
- Keeps x86 builds pointed at the main Ubuntu archive instead of ports.

**Risks**
- Wrong architecture token could skip this config and fall back to incorrect defaults.
- Missing `noble-backports.sources` reduces package/version coverage in builds.
- Drift between x86/non-x86 configs can create inconsistent package resolution across architectures.

**Study notes**
- Validate mkosi matching precedence when both release and architecture filters are present.
- Compare generated APT source entries between x86 and non-x86 build artifacts to ensure intended divergence.
- Audit whether future Ubuntu release transitions require synchronized updates to both files.

