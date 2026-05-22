# Research: sources/base-system/bash/ABOUT-NLS

## Purpose
Provides GNU gettext/NLS guidance bundled with Bash: installer/runtime locale behavior, translation-team process, and a historical translation availability matrix.

## Important Symbols / Config
- Install-time controls:
  - `./configure --disable-nls` disables message translation.
  - `--with-libintl-prefix` can force discovery of an installed `libintl`.
  - `LINGUAS` environment variable narrows installed catalogs.
- Runtime controls:
  - `LANG`, `LC_ALL`, `LC_*` control locale selection.
  - `LANGUAGE` defines fallback language priority (GNU gettext behavior).
- Project coordination references:
  - Translation Project site and coordinator email.
  - Matrix section explicitly dated “as of Jun 2014”.

## Dependencies
- Depends on gettext/libintl infrastructure and `po/*.po` translation catalogs.
- Interacts with shell startup environment (locale variables) and Bash translatable string support (`$"..."`, also tied to configure features documented in `INSTALL`).

## Integration Role
- User/admin-facing operational document for internationalization behavior.
- Context for packagers choosing NLS options and for translators contributing locale files.
- Explains why locale settings can alter shell-visible behavior and message language.

## Risks
- Major matrix content is historical (June 2014) and can mislead if read as current project status.
- Locale-sensitive behavior (collation, message fallback) can surprise scripts if environment is uncontrolled.
- Documentation references web resources that may move over time.

## Study Notes
- The file is mostly policy/process documentation, not Bash implementation logic.
- Most actionable content is around `configure` toggles and locale environment precedence.
