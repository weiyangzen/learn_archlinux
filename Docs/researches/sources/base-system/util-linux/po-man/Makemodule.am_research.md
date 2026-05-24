# Research: sources/base-system/util-linux/po-man/Makemodule.am

Source group: `group-009288-09391a7dfe88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/po-man/.gitignore`
- **Purpose:** Ignores per-language translation output directories under `po-man/` in git status.
- **Important symbols/config:** Directory entries: `cs/ de/ es/ fr/ ko/ pl/ pt_BR/ ro/ sr/ uk/`.
- **Dependencies:** Operationally tied to `po4a.cfg` language set and translation-generation workflows.
- **Integration role:** Keeps generated/maintained locale trees from being treated as ad-hoc repo noise during translation work.
- **Risks:** Language list is incomplete vs `po4a.cfg` (`ar`, `sv` present there but not here), which can cause inconsistent VCS hygiene when adding/updating locales.
- **Study notes:** Treat this file as a maintenance mirror of enabled locales; update it when language set changes.

## `sources/base-system/util-linux/po-man/Makemodule.am`
- **Purpose:** Autotools module for manpage translation lifecycle (generate, clean, install, uninstall) when docs and po-man support are enabled.
- **Important symbols/config:** `POMAN_PO_FILES`, `PO_STAMPS`, `asciidoc_poman_translate_cmd`, `asciidoc_poman_install_cmd`, `ADOCFILES`, `po4a-gen.stamp`, `gen-poman-dist`, `INSTALL_DATA_HOOKS`, `UNINSTALL_HOOKS`, `CLEAN_LOCALS`.
- **Dependencies:** `ENABLE_ASCIIDOC`, `ENABLE_POMAN`, `PO4A`, shell tools `tools/poman-translate.sh` and `tools/poman-install.sh`, asciidoc manpage source variables (`MANPAGES`, `ADOCFILES_COMMON`).
- **Integration role:** Bridges core manpage sources and locale `.po` files into translated man outputs during build/install; also provides dist-time POT/PO refresh target.
- **Risks:** Conditional build gates can silently disable translation targets; wildcard `.po` discovery may include unintended files; stale stamp behavior can hide partial regeneration issues.
- **Study notes:** Compare this with `meson.build` for parity; this file defines legacy/parallel build-system behavior.

## `sources/base-system/util-linux/po-man/README.md`
- **Purpose:** Contributor instructions for adding new translation languages and regenerating template/translated files with po4a.
- **Important symbols/config:** Mentions `[po4a_langs]` in `po4a.cfg`, running `po4a po4a.cfg`, and updating `.gitignore`.
- **Dependencies:** po4a CLI, correctness of `po4a.cfg`, presence of listed `.po` and manpage mappings.
- **Integration role:** Human-process guardrail to keep language onboarding aligned with build scripts and config.
- **Risks:** Example language list is outdated relative to current `po4a.cfg`; contributors may follow stale snippets and miss newer locales or conventions.
- **Study notes:** Use as workflow intent, not source of truth; `po4a.cfg` and build files are authoritative.

## `sources/base-system/util-linux/po-man/meson.build`
- **Purpose:** Meson-native translation pipeline setup for manpages using po4a and helper scripts.
- **Important symbols/config:** `find_program('po4a')`, option gate `translate-docs` + `asciidoctor` + `po4a`, `awk` extraction of `[po4a_langs]`, `custom_target('translate')`, install script invocation with `poman-install.sh`.
- **Dependencies:** Meson options/environment, `awk`, `po4a`, asciidoctor, `tools/poman-translate.sh`, `tools/poman-install.sh`, `po4a.cfg`, `util-linux-man.pot`, `man_common_adocs`, `manadocs`.
- **Integration role:** Modern build-system equivalent of the autotools logic; dynamically derives locale `.po` dependencies from `po4a.cfg` and installs generated localized manpages.
- **Risks:** Parsing locales with `awk` depends on config format stability; if `[po4a_langs]` layout changes, dependency tracking may break.
- **Study notes:** Good example of single-source locale list reuse; reduces duplication but increases sensitivity to config syntax drift.

## `sources/base-system/util-linux/po-man/po4a.cfg`
- **Purpose:** Central po4a mapping file defining enabled languages and all AsciiDoc source-to-translation targets for util-linux manpages.
- **Important symbols/config:** `[po4a_langs] ar cs de es fr ko pl pt_BR ro sr sv uk`, `[po4a_paths] util-linux-man.pot $lang:$lang.po`, extensive `[type:asciidoc]` mappings with `$lang` destination pattern and occasional `opt:"--keep 0"`.
- **Dependencies:** po4a parser, existence of referenced source `.adoc` files across many util-linux subcomponents, and per-locale `.po` files.
- **Integration role:** Canonical translation manifest used by both autotools/meson workflows and contributor tooling; drives POT updates and localized manpage generation.
- **Risks:** High maintenance surface: missing/new manpages can desync docs from translation pipeline; path moves can silently invalidate mappings; locale additions require coordinated updates (`.po`, `.gitignore`, docs, build artifacts).
- **Study notes:** This is the authoritative inventory for translated man coverage; diff this file first when auditing translation scope changes.

