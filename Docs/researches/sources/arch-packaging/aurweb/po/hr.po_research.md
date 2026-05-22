# Research: `sources/arch-packaging/aurweb/po/hr.po`

## Purpose
Croatian (`hr`) gettext catalog for `aurweb` translations across page text, account/package actions, and system messages.

## Important Symbols / Config
- Header metadata:
  - `Project-Id-Version: aurweb`
  - `Language: hr`
  - `Plural-Forms: nplurals=3; ...`
  - `Last-Translator: Lukas Fleischer ... 2011`
- Translation units:
  - `msgid` entries: 469
  - `msgid_plural` entries: 5
  - `#, php-format` flagged entries: 66
- Completeness signal:
  - `msgstr ""` lines: 378
  - Heuristic untranslated entries: 320 (substantial incompleteness)
  - Early core UI strings (e.g., `Page Not Found`, `Service Unavailable`, `Account`) are still untranslated.

## Dependencies
- aurweb gettext loader and locale negotiation.
- Same referenced producers as peer locale files (`lib/pkgbasefuncs.inc.php`, templates, `html/*`, Python routers, notify scripts).
- Correct plural-path behavior depends on 3-form Croatian rule and corresponding `msgstr[n]` branches.

## Integration Role
Acts as Croatian localization layer but currently functions mostly as partial catalog plus English fallback. It still defines canonical locale metadata and plural behavior for any translated subset.

## Risks
- High untranslated ratio leads to heavily mixed-language interface and inconsistent comprehension.
- Old translator metadata suggests maintenance lag; drift risk versus evolving aurweb terminology.
- Untranslated operational messages can reduce clarity for privileged package/account actions.

## Study Notes
- Structural parity with other locale files indicates extraction is healthy; translation completion is the primary gap.
- Useful candidate for staged localization recovery: prioritize authentication, package actions, and request lifecycle strings.
- Because many entries are empty, automated completeness metrics should be monitored before release packaging.
