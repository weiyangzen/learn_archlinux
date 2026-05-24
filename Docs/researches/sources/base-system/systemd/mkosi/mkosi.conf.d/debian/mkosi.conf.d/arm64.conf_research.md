# Research: sources/base-system/systemd/mkosi/mkosi.conf.d/debian/mkosi.conf.d/arm64.conf

Source group: `group-008475-0803ddadbb8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/mkosi/mkosi.conf.d/debian/mkosi.conf.d/arm64.conf`

**Purpose**
- Debian mkosi drop-in that applies only to `arm64` builds and adds the architecture-appropriate cloud kernel package.

**Important symbols / configuration**
- `[Match]`
  - `Architecture=arm64`: gates this fragment to arm64 image builds.
- `[Content]`
  - `Packages= linux-image-cloud-arm64`: requests Debian’s cloud kernel flavor for arm64.

**Dependencies**
- mkosi’s config-fragment merging and `[Match]` support.
- Debian package repository containing `linux-image-cloud-arm64`.
- Other base Debian mkosi config files that define shared image settings.

**Integration role**
- Works as one architecture-specific override in a split-config strategy (`arm64` vs `x86-64`).
- Ensures kernel package selection is explicit and correct per target architecture during image composition.

**Risks**
- Package rename/removal in Debian would break image build.
- If another fragment also sets kernel packages, merge behavior could produce duplicates/conflicts.
- Assumes mkosi architecture string is exactly `arm64`; mismatch would skip this file.

**Study notes**
- Verify how mkosi concatenates repeated `Packages=` entries across fragments.
- Confirm whether cloud kernel flavor is required vs generic kernel for the intended image use.

---

### `sources/base-system/systemd/mkosi/mkosi.conf.d/debian/mkosi.conf.d/x86-64.conf`

**Purpose**
- Debian mkosi drop-in for `x86-64` targets, selecting the amd64 cloud kernel package.

**Important symbols / configuration**
- `[Match]`
  - `Architecture=x86-64`: enables this fragment only for x86-64 builds.
- `[Content]`
  - `Packages= linux-image-cloud-amd64`: adds Debian cloud kernel for amd64/x86-64.

**Dependencies**
- mkosi architecture matching and fragment processing.
- Debian package availability for `linux-image-cloud-amd64`.
- Shared Debian mkosi baseline config for non-arch-specific settings.

**Integration role**
- Peer to `arm64.conf`; together they provide per-architecture kernel mapping in a clean, modular way.
- Prevents accidental cross-arch kernel selection in multi-arch build setups.

**Risks**
- Architecture label mismatch (`x86-64` vs possible alternative tokens) could prevent application.
- Debian kernel package naming changes can cause build failures.
- Potential overlap with global package lists may complicate reproducibility if not pinned.

**Study notes**
- Cross-check mkosi’s canonical architecture names used at runtime.
- Review whether kernel pinning/version locking is handled elsewhere for deterministic builds.

