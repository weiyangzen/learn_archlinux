# Group Research Trace: group-000660-f5a1665e5842

## Scope Summary
This group covers six Bash startup sample files under `sources/base-system/bash/examples/startup-files`. The set includes two parallel profile/bashrc tracks (Brian Fox uppercase naming and Chet Ramey lowercase naming), plus a README provenance index.

## Group-Level Observations
- The files are educational templates, not production-ready defaults.
- Common integration pattern: login profile sources bashrc; bashrc may source aliases.
- Most configurations target older Unix layouts and include legacy paths/commands.
- Security-relevant historical patterns appear repeatedly (`PATH` including `.`, forceful process commands, broad cleanup aliases).

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/bash/examples/startup-files/Bash_aliases_research.md`
- `Docs/researches/sources/base-system/bash/examples/startup-files/Bash_profile_research.md`
- `Docs/researches/sources/base-system/bash/examples/startup-files/Bashrc.bfox_research.md`
- `Docs/researches/sources/base-system/bash/examples/startup-files/README_research.md`
- `Docs/researches/sources/base-system/bash/examples/startup-files/bash-profile_research.md`
- `Docs/researches/sources/base-system/bash/examples/startup-files/bashrc_research.md`

## Manifest Compliance
All manifest-listed files were read locally and documented exactly once with tree-shaped output paths under `Docs/researches/`.
