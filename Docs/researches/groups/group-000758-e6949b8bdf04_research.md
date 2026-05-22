# Group Research: group-000758-e6949b8bdf04 (worker slot 70)

## Scope summary
Reviewed 25 manifest files under `sources/base-system/bluez`, covering:
- contributor workflow and repo policy config,
- licensing/provenance metadata,
- release/history and roadmap docs,
- and autotools build orchestration for core daemon, OBEX, mesh, plugins, tools, and tests.

## Group-level observations
- BlueZ build logic is heavily feature-flagged and split across `Makefile.am` plus included `Makefile.plugins`, `Makefile.tools`, `Makefile.obexd`, and `Makefile.mesh`.
- Contribution flow is explicitly mailing-list driven and kernel-adjacent, but with BlueZ-specific policy differences (notably no sign-off usage).
- `ChangeLog` is the effective release-history source; `NEWS` is currently empty.
- Legal surface mixes GPLv2 and LGPLv2.1, requiring careful downstream packaging/compliance mapping.

## Per-file research docs written
- `Docs/researches/sources/base-system/bluez/.b4-config_research.md`
- `Docs/researches/sources/base-system/bluez/.checkpatch.conf_research.md`
- `Docs/researches/sources/base-system/bluez/.clang-format_research.md`
- `Docs/researches/sources/base-system/bluez/.editorconfig_research.md`
- `Docs/researches/sources/base-system/bluez/.git_research.md`
- `Docs/researches/sources/base-system/bluez/.gitignore_research.md`
- `Docs/researches/sources/base-system/bluez/.gitlint_research.md`
- `Docs/researches/sources/base-system/bluez/.mailmap_research.md`
- `Docs/researches/sources/base-system/bluez/AUTHORS_research.md`
- `Docs/researches/sources/base-system/bluez/COPYING_research.md`
- `Docs/researches/sources/base-system/bluez/COPYING.LIB_research.md`
- `Docs/researches/sources/base-system/bluez/ChangeLog_research.md`
- `Docs/researches/sources/base-system/bluez/HACKING_research.md`
- `Docs/researches/sources/base-system/bluez/INSTALL_research.md`
- `Docs/researches/sources/base-system/bluez/Makefile.am_research.md`
- `Docs/researches/sources/base-system/bluez/Makefile.mesh_research.md`
- `Docs/researches/sources/base-system/bluez/Makefile.obexd_research.md`
- `Docs/researches/sources/base-system/bluez/Makefile.plugins_research.md`
- `Docs/researches/sources/base-system/bluez/Makefile.tools_research.md`
- `Docs/researches/sources/base-system/bluez/NEWS_research.md`
- `Docs/researches/sources/base-system/bluez/README_research.md`
- `Docs/researches/sources/base-system/bluez/TODO_research.md`
- `Docs/researches/sources/base-system/bluez/acinclude.m4_research.md`
- `Docs/researches/sources/base-system/bluez/bootstrap_research.md`
- `Docs/researches/sources/base-system/bluez/bootstrap-configure_research.md`
