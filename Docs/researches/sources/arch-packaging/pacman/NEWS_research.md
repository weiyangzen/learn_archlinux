# Research: sources/arch-packaging/pacman/NEWS

## Purpose
Chronological release history and change log spanning pacman versions `1.0` through `7.1.0`.

## Important Symbols / Config
- Structured as version-to-feature/fix bullets.
- Recent major themes (6.x/7.x):
- Downloader sandbox hardening (`DownloadUser`, sandbox toggles, syscall/filesystem controls, `NO_NEW_PRIVS`, Landlock fixes).
- Security and signature handling improvements (GPG/WKD behavior, key import robustness, CVE fixes).
- Build system modernization (Meson-first, autotools removal).
- makepkg/repo-add feature growth (debug package handling, reproducibility, package metadata `xdata`, checksum/signing behavior).
- Long historical record includes API-affecting and CLI behavior changes, deprecations/removals, and portability fixes.

## Dependencies
- Informational dependency for release management, packaging migration, and behavior regression triage.

## Integration Role
Primary historical source for:
- upgrade-impact assessment,
- compatibility expectations,
- feature provenance,
- operational/security change tracking.

## Risks
- Very large manual changelog can become difficult to mine quickly.
- Some older wording contains typos/legacy terminology, requiring cross-check with code for exact behavior.

## Study Notes
- Strongly paired with `README` API-change sections and `RELEASE` process checklist.
- Highlights long-term shift from monolithic scripting toward modular libmakepkg and hardened downloader model.
