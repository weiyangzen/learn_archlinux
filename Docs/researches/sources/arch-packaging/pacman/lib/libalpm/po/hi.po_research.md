# Research: sources/arch-packaging/pacman/lib/libalpm/po/hi.po

## Purpose
Hindi (`hi`) gettext catalog for `libalpm` messages used by pacman backend operations.

## Important symbols/config
- File type: gettext PO text catalog (UTF-8), 42,119 bytes, 1,228 lines.
- Header highlights:
  - `Language: hi`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Status (`msgfmt --statistics`): 201 translated, 0 fuzzy, 33 untranslated.
- Parse counts: 235 `msgid`, 0 `msgid_plural`, 0 obsolete.
- Largest file in this group by bytes, consistent with script/encoding footprint and longer translated phrases.

## Dependencies
- gettext/libintl runtime lookup by active locale.
- Depends on source msgids emitted from all major `libalpm` modules including sandbox and hook paths.

## Integration role
Provides strong Hindi coverage for day-to-day package operations with no fuzzy backlog. It meaningfully localizes most common transaction output.

## Risks
- 33 untranslated entries remain; notable gaps include modern sandbox/landlock/seccomp messages and download-user directory lifecycle diagnostics.
- Mixed-language output can still appear in advanced conflict-resolution and restricted-environment failures.
- Minor spacing/style inconsistencies (for example around punctuation and embedded placeholders) may affect log readability.

## Study notes
- Keep completion trajectory by targeting untranslated tail `util.c` and `sandbox_*` additions first.
- Validate placeholder/spacing consistency during updates, especially where Devanagari text surrounds `%s` tokens.
- Maintain no-fuzzy state as a quality gate.
