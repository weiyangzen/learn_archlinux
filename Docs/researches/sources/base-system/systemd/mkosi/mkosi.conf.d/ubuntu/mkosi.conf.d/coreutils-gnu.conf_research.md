# Research: sources/base-system/systemd/mkosi/mkosi.conf.d/ubuntu/mkosi.conf.d/coreutils-gnu.conf

Source group: `group-008481-5015acd1892b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/mkosi/mkosi.conf.d/ubuntu/mkosi.conf.d/coreutils-gnu.conf`

**Purpose**
- Overrides Ubuntu package selection (except `jammy`/`noble`) to force GNU coreutils and avoid the uutils-based variant.

**Important symbols / configuration**
- `[TriggerMatch]`
  - `Distribution=ubuntu`
  - `Release=!jammy`, `Release=!noble` (applies to Ubuntu releases other than these two)
- `[Content] Packages=`
  - `coreutils-from-gnu` (explicit include)
  - `coreutils-from-uutils-` and `rust-coreutils-` (negative package entries to remove/block those choices)

**Dependencies**
- mkosi config semantics for `TriggerMatch` and package list add/remove behavior.
- Ubuntu package naming and availability for `coreutils-from-gnu` and uutils-related packages.

**Integration role**
- Acts as a release-scoped policy layer in mkosi image builds to keep base userland tools stable/expected.

**Risks**
- Package name drift across Ubuntu releases can break the override.
- Negative package entries assume mkosi/apt handling remains consistent.
- Divergence from distro defaults may require extra maintenance.

**Study notes**
- Compare with `coreutils.conf`: this file is the “non-jammy/non-noble” branch.
- Verify how mkosi resolves conflicting package directives when multiple conf snippets match.

---

### `sources/base-system/systemd/mkosi/mkosi.conf.d/ubuntu/mkosi.conf.d/coreutils.conf`

**Purpose**
- Uses default Ubuntu `coreutils` package specifically for `jammy` and `noble`.

**Important symbols / configuration**
- `[TriggerMatch]`
  - `Distribution=ubuntu`
  - `Release=jammy`, `Release=noble`
- `[Content] Packages= coreutils`

**Dependencies**
- Ubuntu `coreutils` meta/package behavior on jammy and noble.
- Trigger precedence/merge behavior with other mkosi snippets.

**Integration role**
- Complements `coreutils-gnu.conf` by handling the two excluded releases with a simpler/default package path.

**Risks**
- If distro defaults change (e.g., provider behind `coreutils`), behavior could shift silently.
- Overlap with other package snippets could cause non-obvious final package sets.

**Study notes**
- Treat this as the explicit “known-good releases” exception path.
- Useful to inspect final package transaction logs per release for confirmation.

---

### `sources/base-system/systemd/mkosi/mkosi.conf.d/ubuntu/mkosi.conf.d/non-x86.conf`

**Purpose**
- For `noble` on non-x86 architectures, injects a ports-specific backports source into build sandbox.

**Important symbols / configuration**
- `[Match]`
  - `Architecture=!x86-64`, `Architecture=!x86`
  - `Release=noble`
- `[Build] SandboxTrees=`
  - Binds `%D/.../noble-backports-ports.sources` to `/etc/apt/sources.list.d/noble-backports-ports.sources`

**Dependencies**
- Presence of the source file under `%D/mkosi/...`.
- mkosi `SandboxTrees` bind-mount behavior.
- Ubuntu archive split between main and ports for architecture families.

**Integration role**
- Ensures apt repository configuration matches architecture family so package resolution works on non-amd64/i386 targets.

**Risks**
- Wrong architecture matching could cause missing packages or wrong mirror usage.
- If referenced `.sources` file is missing/stale, build fails or loses backports coverage.

**Study notes**
- This is architecture-routing logic; pair with `x86.conf` to understand full matrix.
- Confirm architecture identifiers used by mkosi match expected values in all target environments.

---

### `sources/base-system/systemd/mkosi/mkosi.conf.d/ubuntu/mkosi.conf.d/x86.conf`

**Purpose**
- For `noble` on x86/x86-64, injects the main-archive backports source into build sandbox.

**Important symbols / configuration**
- `[Match]`
  - `Architecture=|x86-64`, `Architecture=|x86`
  - `Release=noble`
- `[Build] SandboxTrees=`
  - Binds `%D/.../noble-backports.sources` to `/etc/apt/sources.list.d/noble-backports.sources`

**Dependencies**
- Source file `%D/mkosi/.../noble-backports.sources`.
- mkosi handling of architecture match expressions and sandbox tree mounts.
- Ubuntu main archive layout for i386/amd64 families.

**Integration role**
- Counterpart to `non-x86.conf`; together they select correct apt backports source by architecture for noble builds.

**Risks**
- Architecture expression syntax (`|x86-64`, `|x86`) is configuration-sensitive; misinterpretation would break matching.
- Repository file drift can impact reproducibility and package availability.

**Study notes**
- Validate that x86 and non-x86 match rules are mutually exclusive and complete for intended targets.
- Check whether release-gating to `noble` is intentional long-term or needs extension for future Ubuntu releases.

