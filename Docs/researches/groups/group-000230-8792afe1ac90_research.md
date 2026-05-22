# Group Research Trace: group-000230-8792afe1ac90

- Scope: `sources/arch-packaging/devtools/src/lib/repo/*.sh` subset focused on repository lifecycle commands (`clean`, `clone`, `configure`, `create`, `switch`, `web`) used by `pkgctl repo`.
- Group summary: These scripts compose a cohesive workflow around Arch packaging GitLab repos: provision/create (`create`), fetch (`clone`), normalize policy and identity (`configure`), move between refs (`switch`), clean local artifacts (`clean`), and jump to web pages (`web`). `configure.sh` is the policy hub and is reused by clone/create flows.
- Cross-cutting dependencies: shared `lib/common.sh`; GitLab path helpers/API wrappers; makepkg message/config loaders; Git CLI; optional GNU `parallel` and `xdg-open`.
- Cross-cutting risks: destructive operations (`git clean -x -d --force`, forced checkout), heavy reliance on external environment/tooling, and partial-success behavior in multi-target loops/parallel runs.
- Per-file research docs written:
- `Docs/researches/sources/arch-packaging/devtools/src/lib/repo/clean.sh_research.md`
- `Docs/researches/sources/arch-packaging/devtools/src/lib/repo/clone.sh_research.md`
- `Docs/researches/sources/arch-packaging/devtools/src/lib/repo/configure.sh_research.md`
- `Docs/researches/sources/arch-packaging/devtools/src/lib/repo/create.sh_research.md`
- `Docs/researches/sources/arch-packaging/devtools/src/lib/repo/switch.sh_research.md`
- `Docs/researches/sources/arch-packaging/devtools/src/lib/repo/web.sh_research.md`
