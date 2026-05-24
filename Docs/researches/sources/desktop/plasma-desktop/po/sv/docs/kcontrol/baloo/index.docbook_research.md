# Research: sources/desktop/plasma-desktop/po/sv/docs/kcontrol/baloo/index.docbook

Source group: `group-012306-84653db4ca99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/sv/docs/kcontrol/baloo/index.docbook`

### Purpose
Swedish DocBook help article for Plasma’s **File Search** (Baloo) System Settings module. It explains what Baloo indexing does and how users control indexing scope and behavior in UI.

### Important symbols / configuration described
- Doc metadata: `id="baloo"`, `lang="&language;"`, date `2021-04-06`, release `Plasma 5.20`.
- DocBook/KDE entities and structure: KDE DocBook DTD, `&dolphin;`, `&kde;`, `&plasma;`, `&kfind;`, `$HOME`.
- User-facing toggles:
- `Aktivera filsökning` (enable desktop file search).
- `Indexera också filinnehåll` (index file contents, not only names).
- `Indexera dolda filer och kataloger` (include dotfiles/directories).
- Directory-scope controls:
- Per-directory state: indexed vs not indexed.
- Remove entry via trash button.
- Add directory rule via `Lägg till kataloginställning...` with:
- `Starta indexering av en katalog...`
- `Stoppa indexering av en katalog...`
- Notes default scope: home directory indexed; removable media not indexed unless explicitly included.

### Dependencies
- KDE DocBook toolchain (`dtd/kdedbx45.dtd`) and translation entity handling (`% Swedish "INCLUDE"`).
- Plasma System Settings KCM for Baloo (this text documents that UI).
- Baloo indexing service as runtime backend.
- External reference link: `https://community.kde.org/Baloo/Configuration`.

### Integration role
- Localization artifact in `po/sv`: contributes Swedish end-user documentation for Plasma desktop help.
- Serves as support/documentation layer for Baloo KCM behavior, aligning UI strings and expected indexing workflow.

### Risks
- Version drift: content is tied to Plasma 5.20 (2021); UI/options may differ in newer Plasma.
- External wiki link can change or go stale.
- Translation consistency risk if upstream English doc changes and Swedish text is not refreshed.
- Behavior statements (e.g., removable media indexing defaults) can become inaccurate if backend defaults evolve.

### Study notes
- Compare with upstream/source-language `baloo/index.docbook` to detect translation lag.
- Cross-check listed UI labels against current Swedish UI catalogs for exact string match.
- Validate whether current Baloo KCM still exposes the same add/stop directory flow and defaults.

