# Research: sources/base-system/sudo/po/fur.mo

Source group: `group-008385-ca6355fe8188`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/po/fa.po`
- Purpose: Persian (`fa`) gettext catalog source for sudo UI/error/help strings.
- Important symbols/config: Standard PO header (`Project-Id-Version: sudo 1.9.17rc1`, `POT-Creation-Date: 2025-06-08`, `Plural-Forms: nplurals=2; plural=(n==0 || n==1);`), many `#, c-format` entries, and bidi-control translator notes (LRM/isolate usage).
- Dependencies: gettext toolchain (`msgfmt/msgmerge`), sudo source msgids referenced by `#:` locations, locale loading via `LC_MESSAGES`.
- Integration role: Authoritative editable source that should compile into `fa.mo` for runtime localization.
- Risks: Multiple empty `msgstr` entries indicate incomplete coverage; format-string safety must be preserved (`%s`, `%u`, `%zu`, `%Id`); bidi markers can break display if edited incorrectly.
- Study notes: Prioritize QA on blank translations and `c-format` entries; run `msgfmt --check-format` and compare against current POT for drift.

## `sources/base-system/sudo/po/fi.mo`
- Purpose: Compiled Finnish message catalog (`.mo`) used directly at runtime.
- Important symbols/config: Embedded header shows `sudo 1.9.10b1`, `PO-Revision-Date: 2022-02-14`, `Plural-Forms: nplurals=2; plural=n != 1;`.
- Dependencies: Generated from `fi.po` through gettext compilation.
- Integration role: Runtime artifact loaded by sudo for Finnish translations.
- Risks: Binary-only editing is impractical; appears older than newer locale files, so likely msgid coverage lag versus newer sudo releases.
- Study notes: Treat as generated output; regenerate from updated `fi.po` after msgmerge against latest POT.

## `sources/base-system/sudo/po/fi.po`
- Purpose: Finnish translation source for sudo.
- Important symbols/config: Header tied to `sudo 1.9.10b1` and POT date `2022-02-12`; extensive `c-format` coverage; translator context comments for ambiguous strings.
- Dependencies: gettext workflow and sudo msgid extraction from C sources.
- Integration role: Source of truth for `fi.mo`.
- Risks: Version skew vs newer POTs (newer features/messages may be absent); at least one semantic inconsistency appears in SELinux option help text (type/role wording reuse).
- Study notes: Run `msgmerge` with current POT, then targeted review of security-sensitive/help-option wording and format placeholders.

## `sources/base-system/sudo/po/fr.mo`
- Purpose: Compiled French runtime catalog.
- Important symbols/config: Embedded metadata shows `sudo 1.9.18b1`, `PO-Revision-Date: 2025-10-08`, modern strings for AppArmor/intercept/ptrace/approval plugin paths.
- Dependencies: Built from `fr.po`.
- Integration role: Runtime localization payload for `fr`.
- Risks: Generated binary can become stale if `fr.po` changes without rebuild; hard to audit diffs directly.
- Study notes: Validate reproducibility by rebuilding from `fr.po` and diffing output artifacts in CI.

## `sources/base-system/sudo/po/fr.po`
- Purpose: French translation source aligned to recent sudo (`1.9.18b1`).
- Important symbols/config: Up-to-date POT date (`2025-10-05`), plural rule `nplurals=2; plural=(n >= 2);`, heavy `c-format` usage including positional formats (`%2$s`, `%4$u`).
- Dependencies: gettext compile/merge tooling and sudo source msgids.
- Integration role: Primary editable source feeding `fr.mo`.
- Risks: Human-language issues/typos can slip in even when technically valid; any placeholder drift would cause runtime formatting faults.
- Study notes: Keep format-check lint mandatory; run linguistic QA separately from technical QA.

## `sources/base-system/sudo/po/fur.mo`
- Purpose: Compiled Friulian runtime catalog.
- Important symbols/config: Metadata indicates `sudo-1.9.16b1`, `PO-Revision-Date: 2024-10-03`, plural `n != 1`.
- Dependencies: Built from `fur.po`.
- Integration role: Runtime localization file for `fur`.
- Risks: Potentially behind latest sudo strings; binary format obscures review quality.
- Study notes: Rebuild after merging against newer POT and compare missing/new msgids coverage.

## `sources/base-system/sudo/po/fur.po`
- Purpose: Friulian translation source for sudo.
- Important symbols/config: Header targets `sudo-1.9.16b1`; includes modern subsystems (AppArmor, intercept, ptrace, ttyname); many `c-format` entries.
- Dependencies: gettext toolchain and source-reference synchronization.
- Integration role: Source input for `fur.mo`.
- Risks: Noticeable spelling/consistency issues in some msgstr values; placeholder correctness must remain exact despite linguistic edits.
- Study notes: Run `msgfmt --check-format`; perform terminology/style normalization pass before next release merge.

## `sources/base-system/sudo/po/gl.mo`
- Purpose: Compiled Galician runtime catalog.
- Important symbols/config: Very old embedded metadata (`sudo 1.8.15b1`, `PO-Revision-Date: 2015-09-15`, legacy bug URL), older msgid set and quoting style.
- Dependencies: gettext runtime loading; original `.po` source is not included in this work item chunk.
- Integration role: Legacy runtime localization artifact for `gl`.
- Risks: High version drift vs current sudo msgids; many new strings likely untranslated at runtime (fallback to English); no visible editable source here to maintain.
- Study notes: Locate/add `gl.po`, then run full `msgmerge` from current POT and regenerate `gl.mo`; this file is a prime localization debt target.

