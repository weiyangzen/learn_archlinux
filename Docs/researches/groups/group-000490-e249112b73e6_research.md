# Group Research Trace: group-000490-e249112b73e6

## Scope Summary
This group covers the Arch Linux `pambase` packaging subtree, including package metadata (`PKGBUILD`, `.SRCINFO`), compliance/provenance files (`LICENSE`, `REUSE.toml`, `.git`, `.nvchecker.toml`), and the shipped PAM baseline policy files (`other`, `system-auth`, `system-login`, `system-local-login`, `system-remote-login`, `system-services`). The set defines how baseline authentication and session policy is packaged and distributed into `/etc/pam.d`.

## Group-Level Observations
- Packaging is configuration-only (no compile/build artifacts) with checksum-verified static source files.
- Authentication policy centers on `system-auth` + `system-login`, with local/remote wrappers as indirection.
- Safety defaults include deny-all fallback via `other` and faillock-driven auth hardening in `system-auth`.
- Provenance/legal metadata is split between package license declaration and repository REUSE/0BSD annotations.

## Per-File Research Docs
- `Docs/researches/sources/arch-packaging/packages/pambase/.SRCINFO_research.md`
- `Docs/researches/sources/arch-packaging/packages/pambase/.git_research.md`
- `Docs/researches/sources/arch-packaging/packages/pambase/.nvchecker.toml_research.md`
- `Docs/researches/sources/arch-packaging/packages/pambase/LICENSE_research.md`
- `Docs/researches/sources/arch-packaging/packages/pambase/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/packages/pambase/REUSE.toml_research.md`
- `Docs/researches/sources/arch-packaging/packages/pambase/other_research.md`
- `Docs/researches/sources/arch-packaging/packages/pambase/system-auth_research.md`
- `Docs/researches/sources/arch-packaging/packages/pambase/system-local-login_research.md`
- `Docs/researches/sources/arch-packaging/packages/pambase/system-login_research.md`
- `Docs/researches/sources/arch-packaging/packages/pambase/system-remote-login_research.md`
- `Docs/researches/sources/arch-packaging/packages/pambase/system-services_research.md`
