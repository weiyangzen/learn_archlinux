# Research: sources/arch-packaging/pacman/src/pacman/po/pacman.pot

## Purpose
Canonical gettext template (`.pot`) for Pacman. It is the source-of-truth message inventory used to generate/update locale `.po` files.

## Important symbols/config
- Template header contains scaffolding values:
  - `Project-Id-Version: pacman`
  - `#, fuzzy` on header
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
  - Placeholder `Language`, `Plural-Forms`, `Last-Translator`
- Entry structure:
  - `msgid` count: 360
  - `msgid_plural` count: 8
  - `msgstr`/`msgstr[n]` lines: 368 (expected empty in template)
- Formatting markers:
  - 359 entries marked `c-format`.

## Dependencies
- Generated from Pacman sources using gettext extraction tooling.
- Downstream input for translation platforms and `msgmerge` operations across all locale catalogs.

## Integration role
- Defines all translatable strings emitted by Pacman CLI components (`callback`, `sync`, `conf`, `query`, `remove`, `pacman-conf`, etc.).
- Acts as versioned contract between code message changes and translators.

## Risks
- If template changes are not merged into locale files promptly, locale drift appears as untranslated runtime output.
- Placeholder-heavy catalog (`c-format` almost everywhere) means translation synchronization must include format checks.
- Presence/management of volatile header fields (notably POT creation timestamps) can cause noisy diffs unless normalized in release tooling.

## Study notes
- Source reference distribution indicates strongest message surface in `src/pacman/pacman.c` then `util.c`, `callback.c`, `sync.c`, `package.c`, `conf.c`.
- Serves as baseline for comparing locale completeness; template itself intentionally retains empty `msgstr` values.
