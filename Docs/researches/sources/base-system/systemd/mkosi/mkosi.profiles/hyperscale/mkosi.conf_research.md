# Research: sources/base-system/systemd/mkosi/mkosi.profiles/hyperscale/mkosi.conf

Source group: `group-008539-5c53848ca429`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/mkosi/mkosi.profiles/hyperscale/mkosi.conf`

**Purpose**
- Defines a mkosi profile fragment that applies only to CentOS builds and switches/enables a specific repository set for hyperscale packaging.

**Important symbols / configuration**
- `[Match]`
  - `Distribution=centos`: gates this profile so it is active only when the mkosi distribution target is CentOS.
- `[Distribution]`
  - `Repositories=hyperscale-packages-main`: sets the repository list to `hyperscale-packages-main` for matching builds.

**Dependencies**
- mkosi config parser and profile-loading behavior.
- A valid repository definition named `hyperscale-packages-main` available in the broader mkosi/repo configuration context.
- CentOS distribution selection upstream in the mkosi build config.

**Integration role**
- Acts as a distribution-conditional override/addition in the `mkosi.profiles/hyperscale` profile tree.
- Likely used to ensure CentOS images in this profile consume hyperscale package sources instead of (or in addition to) defaults.

**Risks / caveats**
- If `hyperscale-packages-main` is missing or misconfigured elsewhere, CentOS builds may fail dependency resolution.
- If `Repositories=` replaces (not merges with) defaults in this mkosi mode, required base repos could be unintentionally dropped.
- Narrow match (`centos` only) means behavior divergence across distributions; portability assumptions may fail.

**Study notes**
- Verify how mkosi handles `Repositories=` semantics (override vs append) in this repo’s mkosi version.
- Trace where `hyperscale-packages-main` is declared to confirm URL, signing keys, and priority.
- Compare with sibling profile files to understand whether this is part of a layered profile strategy for hyperscale images.

