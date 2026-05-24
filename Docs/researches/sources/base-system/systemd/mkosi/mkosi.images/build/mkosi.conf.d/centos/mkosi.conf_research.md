# Research: sources/base-system/systemd/mkosi/mkosi.images/build/mkosi.conf.d/centos/mkosi.conf

Source group: `group-008507-bcc7017e5f1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/mkosi/mkosi.images/build/mkosi.conf.d/centos/mkosi.conf`

**Purpose**
- CentOS-specific mkosi overlay config that applies extra package selections when building systemd mkosi images for `Distribution=centos`.

**Important symbols / configuration**
- `[Match]`
  - `Distribution=centos`: gates this fragment so it only affects CentOS image builds.
- `[Content]`
  - `Packages=` list adds:
    - `rsync` (annotated temporary dependency: “Drop when CentOS Stream 9 CI is removed.”)
    - `squashfs-tools`

**Dependencies**
- Relies on mkosi’s config-fragment merge behavior and section semantics (`[Match]`, `[Content]`, `Packages`).
- Runtime/package-manager dependency on CentOS repos providing `rsync` and `squashfs-tools`.

**Integration role**
- Acts as a distro override in `mkosi.conf.d/centos/`, extending base image content only for CentOS pipelines.
- `squashfs-tools` likely supports image/artifact generation paths that need SquashFS tooling.
- `rsync` appears CI-compatibility driven, not necessarily a long-term functional requirement.

**Risks**
- Stale technical debt: TODO indicates `rsync` should be removed later; if forgotten, image bloat and unnecessary package surface remain.
- Repo/package drift risk if package names or availability change across CentOS Stream versions.
- Hidden coupling to CI behavior: removal timing tied to CentOS Stream 9 CI lifecycle.

**Study notes**
- Track where `rsync` is actually invoked in CentOS CI/build scripts before removal.
- Verify whether `squashfs-tools` is required at build time only or also needed in produced image runtime.
- When CentOS Stream 9 CI deprecates, validate that deleting `rsync` does not regress build/test jobs.

