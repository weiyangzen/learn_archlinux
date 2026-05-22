# Group Research Trace: group-000416-0ef2b8981e38

## Scope
Analyzed 7 manifest files under `sources/arch-packaging/packages/curl` focused on Arch packaging metadata, build orchestration, and licensing/compliance descriptors.

## Group Summary
- The curl package subtree is a packaging-focused git submodule with automation hooks (`.nvchecker.toml`), generated metadata (`.SRCINFO`), and a policy-rich `PKGBUILD`.
- Build outputs are intentionally split into OpenSSL and GnuTLS compatibility libraries, with explicit ABI/linkage controls and runtime SONAME requirements.
- Compliance posture is explicit: packaging files are 0BSD-scoped, while designated upstream-origin artifact(s) remain MIT-scoped via `REUSE.toml`.

## Per-file Research Docs Written
- `Docs/researches/sources/arch-packaging/packages/curl/.SRCINFO_research.md`
- `Docs/researches/sources/arch-packaging/packages/curl/.git_research.md`
- `Docs/researches/sources/arch-packaging/packages/curl/.nvchecker.toml_research.md`
- `Docs/researches/sources/arch-packaging/packages/curl/0000-dummy.keep_research.md`
- `Docs/researches/sources/arch-packaging/packages/curl/LICENSE_research.md`
- `Docs/researches/sources/arch-packaging/packages/curl/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/packages/curl/REUSE.toml_research.md`

## Notes
All outputs were written only under `Docs/researches` and preserve source-tree path shape in filenames.
