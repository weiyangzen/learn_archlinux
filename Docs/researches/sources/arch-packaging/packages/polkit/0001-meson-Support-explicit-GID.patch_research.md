# Research: sources/arch-packaging/packages/polkit/0001-meson-Support-explicit-GID.patch

## Purpose
Adds explicit `polkitd_gid` support to upstream Meson build/post-install flow so packaging can use numeric ownership without requiring pre-existing `polkitd` user/group.

## Important symbols/config
- New Meson option: `polkitd_gid` in `meson_options.txt`.
- `data/meson.build`: injects `polkitd_gid` into service config and chooses `polkit.conf.with-gid` template when GID provided.
- New file `data/polkit.conf.with-gid`: emits both group and user sysusers entries with fixed gid.
- `meson_post_install.py`: prefers explicit gid argument over runtime user lookup.
- Summary output in `meson.build` now prints configured GID.

## Dependencies
Touches upstream files `meson.build`, `data/meson.build`, `meson_post_install.py`, `meson_options.txt`, plus new sysusers template.

## Integration role
First foundational Arch patch enabling deterministic uid/gid behavior under packaging constraints.

## Risks
- Divergence from upstream Meson interfaces can cause future patch conflicts.
- Wrong explicit GID may create ownership/security mismatches at install time.

## Study notes
This patch introduces the capability; subsequent patch `0002` decides Arch-specific defaults.
