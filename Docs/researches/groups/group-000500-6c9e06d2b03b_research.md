# Group Research Trace: group-000500-6c9e06d2b03b

## Scope summary
This group covers Arch packaging assets for `sources/arch-packaging/packages/systemd`, including package metadata (`PKGBUILD`, `.SRCINFO`), update tracking (`.nvchecker.toml`), Arch-specific patching, ALPM hooks, hook dispatcher script, PAM override, install scriptlet, and licensing/reuse metadata.

## Cross-file integration highlights
- `PKGBUILD` is the control plane: it fetches upstream systemd, applies the Arch group-name patch, installs hooks/scriptlets/PAM configs, and splits outputs into six packages.
- `.hook` files are declarative triggers; all operational behavior is centralized in `systemd-hook`.
- `systemd.install` handles package lifecycle mutations and coordinates restart markers consumed by `35-systemd-enqueue-marked.hook`.
- `REUSE.toml` + `LICENSE` define licensing provenance for Arch-authored packaging files and upstream-derived patch content.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/packages/systemd/.SRCINFO_research.md`
- `Docs/researches/sources/arch-packaging/packages/systemd/.git_research.md`
- `Docs/researches/sources/arch-packaging/packages/systemd/.nvchecker.toml_research.md`
- `Docs/researches/sources/arch-packaging/packages/systemd/0001-Use-Arch-Linux-device-access-groups.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/systemd/20-systemd-sysusers.hook_research.md`
- `Docs/researches/sources/arch-packaging/packages/systemd/21-systemd-tmpfiles.hook_research.md`
- `Docs/researches/sources/arch-packaging/packages/systemd/25-systemd-binfmt.hook_research.md`
- `Docs/researches/sources/arch-packaging/packages/systemd/25-systemd-catalog.hook_research.md`
- `Docs/researches/sources/arch-packaging/packages/systemd/25-systemd-hwdb.hook_research.md`
- `Docs/researches/sources/arch-packaging/packages/systemd/25-systemd-sysctl.hook_research.md`
- `Docs/researches/sources/arch-packaging/packages/systemd/30-systemd-daemon-reload-system.hook_research.md`
- `Docs/researches/sources/arch-packaging/packages/systemd/30-systemd-daemon-reload-user.hook_research.md`
- `Docs/researches/sources/arch-packaging/packages/systemd/35-systemd-enqueue-marked.hook_research.md`
- `Docs/researches/sources/arch-packaging/packages/systemd/35-systemd-udev-reload.hook_research.md`
- `Docs/researches/sources/arch-packaging/packages/systemd/35-systemd-update.hook_research.md`
- `Docs/researches/sources/arch-packaging/packages/systemd/LICENSE_research.md`
- `Docs/researches/sources/arch-packaging/packages/systemd/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/packages/systemd/REUSE.toml_research.md`
- `Docs/researches/sources/arch-packaging/packages/systemd/arch.conf_research.md`
- `Docs/researches/sources/arch-packaging/packages/systemd/loader.conf_research.md`
- `Docs/researches/sources/arch-packaging/packages/systemd/systemd-hook_research.md`
- `Docs/researches/sources/arch-packaging/packages/systemd/systemd-user.pam_research.md`
- `Docs/researches/sources/arch-packaging/packages/systemd/systemd.install_research.md`
