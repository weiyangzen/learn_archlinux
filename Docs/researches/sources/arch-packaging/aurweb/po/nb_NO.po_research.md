# Research: sources/arch-packaging/aurweb/po/nb_NO.po

## Purpose
Norwegian Bokmål (Norway) regional gettext catalog (`nb_NO`) for `aurweb`. It targets the same product surface as `nb` but with region-specific locale code.

## Important symbols/config
- File type: GNU gettext PO.
- Header config:
  - `Project-Id-Version: aurweb`
  - `Language: nb_NO`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
  - `Last-Translator: Kim Nordmo <kim.nordmo@gmail.com>, 2017,2019`
- Structure/volume:
  - ~527 translation entries.
  - 5 pluralized msgids.
  - `msgctxt`: none.
  - `msgfmt --statistics`: `144 translated`, `382 untranslated`.

## Dependencies
- Consumed by aurweb gettext locale resolution for `nb_NO` users.
- References map to broad app surfaces (`html/*.php`, `template/*.php`, `lib/*.inc.php`, `scripts/notify.py`).
- Semantically coupled with upstream POT and neighboring `nb.po`; drift between the two affects user consistency.

## Integration role
Acts as a locale-specific fallback/selection target when runtime locale explicitly resolves to `nb_NO`. In practice it currently provides partial localization with large English fallback behavior.

## Risks
- Major completeness risk: 382 untranslated entries means most interface text is not localized.
- Locale duplication risk: maintaining both `nb` and `nb_NO` with highly uneven coverage can produce inconsistent experience for closely related locale settings.
- Terminology consistency risk where translated and untranslated governance/moderation terms mix within same flow.

## Study notes
- Early portion of file already shows many empty `msgstr` values (e.g., 404 note/clone guidance and several form terms).
- Plural rules match `nb`, so functional plural behavior is consistent; the bottleneck is translation coverage, not grammar config.
- For maintenance strategy, `nb_NO` likely benefits most from sync/merge workflow against `nb` plus focused review of region-specific terminology.
