# Research: sources/base-system/bash/po/it.gmo

## File identity
- Path: `sources/base-system/bash/po/it.gmo`
- Type: GNU gettext compiled message catalog (`.gmo` / MO), little-endian
- Size: 190,431 bytes
- Mode: `-rw-r--r--`
- Modified: 2026-05-22 12:13:09 (local workspace timestamp)
- SHA-256: `0f8a4709db67ff45cdf3e9c50e96462eff3aa335b9d62051dee634eee3a16afd`

## Purpose
- Provides Italian runtime localization strings for Bash (project header indicates `bash-5.3-rc2`).
- This is a build/runtime artifact consumed by gettext at execution time, not a hand-edited source file.

## Important symbols/config observed
- Catalog header fields recovered via `msgunfmt` include:
- `Project-Id-Version: bash-5.3-rc2`
- `PO-Revision-Date: 2025-06-16 11:00+0000`
- `Last-Translator: Luca Vercelli <luca.vercelli.to@gmail.com>`
- `Language-Team: Italian <tp@lists.linux.it>`
- `Language: it`
- `Plural-Forms: nplurals=2; plural= (n != 1)`
- `X-Generator: Loco https://localise.biz/`
- Approximate catalog counts from extracted text:
- `msgid` entries: 612
- `msgstr` entries: 611
- Representative translated domain: shell options/help, diagnostics, malloc/assertion messages, prompt/error/status strings.

## Dependencies and generation path
- Upstream dependencies:
- Source translation file: `sources/base-system/bash/po/it.po`
- gettext toolchain (`msgfmt` produces `.gmo`; `msgunfmt` can reverse to textual PO form for inspection)
- Bash i18n/NLS runtime (locale selection + gettext lookup) loads this catalog.

## Integration role in repository
- Located under Bash upstream `po/` tree alongside many locale catalogs (`*.po`, `*.gmo`, `bash.pot`, gettext build helper files).
- Supports localization coverage for Italian users when Bash is built/packaged with NLS enabled.
- Not directly executable; indirectly affects user-facing CLI output consistency and clarity.

## Risks and maintenance notes
- Binary artifact drift risk: `.gmo` can become stale relative to `.po` if regeneration is skipped.
- Encoding/escape-sequence hygiene: extraction surfaced warnings for escaped control characters (`\a`, `\r`) in message content; these may be intentional but are worth validating during translation QA.
- Merge-review difficulty: binary format is not diff-friendly; provenance checks should rely on checksum, regeneration reproducibility, and corresponding `.po` diffs.

## Study notes
- For semantic review, inspect `it.po` as primary source-of-truth; treat `it.gmo` as compiled output.
- Fast integrity checks:
- `file sources/base-system/bash/po/it.gmo`
- `msgunfmt sources/base-system/bash/po/it.gmo | head`
- `sha256` comparison for reproducibility in packaging pipelines.
