# Research: sources/base-system/systemd/po/POTFILES.skip

Source group: `group-008556-ca0f12db461b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/po/.gitattributes`
- Purpose: marks localization metadata behavior for Git.
- Important symbols/configuration: `/LINGUAS  generated` marks `LINGUAS` as generated content (tool-maintained rather than hand-edited).
- Dependencies: Git attributes handling; upstream tooling that regenerates `LINGUAS`.
- Integration role: helps contributor workflow and diff/review expectations for translation language lists.
- Risks: manual edits to `LINGUAS` may be overwritten; reviewers may miss intended changes if they assume generated files are always safe.
- Study notes: confirm in build/CI where `LINGUAS` is regenerated and whether updates are deterministic.

### FILE: `sources/base-system/systemd/po/LINGUAS`
- Purpose: declares enabled translation locales for the `po` catalog set.
- Important symbols/configuration: one locale per line (e.g., `be@latin`, `pt_BR`, `zh_CN`, `zh_TW`, `lo`), including script/region variants.
- Dependencies: gettext packaging/build steps read this list to decide which `.po` files are processed/distributed.
- Integration role: acts as the language inclusion gate for compiled message catalogs.
- Risks: missing locale here can silently exclude a valid `.po`; stale/extra locale entries can break or no-op depending on file presence.
- Study notes: cross-check every listed locale against actual `.po` files and release artifacts.

### FILE: `sources/base-system/systemd/po/POTFILES.in`
- Purpose: defines source files scanned to build the translation template (`.pot`).
- Important symbols/configuration: explicit list of policy XML/policy files and C sources (notably `src/home/pam_systemd_home.c` and `src/core/dbus-unit.c`); SPDX header present.
- Dependencies: gettext extraction pipeline (`xgettext`/equivalent), plus listed source paths.
- Integration role: controls which strings become translatable and propagated to all locale `.po` files.
- Risks: omitted files cause untranslated runtime strings; moved/renamed paths can silently drop messages if list is not updated.
- Study notes: compare this list with actual user-facing string locations and with `POTFILES.skip` behavior in project tooling.

### FILE: `sources/base-system/systemd/po/POTFILES.skip`
- Purpose: exclusion list for files that should not be auto-collected for translation extraction.
- Important symbols/configuration: skips many core/login/boot/unit files; includes `src/core/dbus-unit.c` and policy files also seen elsewhere.
- Dependencies: gettext helper scripts that merge auto-discovery with skip filters.
- Integration role: reduces noisy/undesired extraction input and prevents duplicate/incorrect sources from entering POT generation.
- Risks: accidental exclusion can hide translatable strings; overlap with `POTFILES.in` is a maintenance hazard unless tooling precedence is clear.
- Study notes: verify extraction precedence rules (`POTFILES.in` explicit include vs skip) in systemd’s localization scripts.

### FILE: `sources/base-system/systemd/po/ar.po`
- Purpose: Arabic translations for policy/authentication and PAM/system messages.
- Important symbols/configuration: modern header (`POT-Creation-Date: 2026-05-18`, `PO-Revision-Date: 2026-05-21`), Arabic `Plural-Forms` (6 forms), many `c-format` entries with `%s`, placeholders like `$(unit)`.
- Dependencies: strings from policy files and C sources listed in `POTFILES.in`; gettext/msgfmt validation.
- Integration role: provides runtime Arabic prompts for Polkit actions, login/session/power management, network/resolve/sysupdate, and home-directory auth flows.
- Risks: placeholder integrity is critical (`%s`, `$(unit)`); translation consistency/grammar issues can impact security prompts clarity.
- Study notes: run format-placeholder QA and fuzzy/untranslated checks before release.

### FILE: `sources/base-system/systemd/po/be.po`
- Purpose: Belarusian (Cyrillic) translation catalog.
- Important symbols/configuration: `PO-Revision-Date: 2023-05-13` (older than POT date), many `#, fuzzy` markers and many empty `msgstr ""` entries.
- Dependencies: same gettext inputs; merge quality depends on `msgmerge` and translator updates.
- Integration role: partial localization coverage for Belarusian users.
- Risks: significant untranslated/fuzzy surface likely falls back to English; fuzzy text can be semantically outdated for authorization messages.
- Study notes: prioritize filling empty `msgstr`, resolving fuzzy entries, and syncing with latest POT to reduce fallback behavior.

### FILE: `sources/base-system/systemd/po/be@latin.po`
- Purpose: Belarusian Latin-script translation catalog.
- Important symbols/configuration: very old `PO-Revision-Date: 2016-06-09`, large untranslated/fuzzy footprint, older generator metadata.
- Dependencies: gettext merge/compile pipeline; locale variant handling via `LINGUAS`.
- Integration role: optional script-variant localization path (`be@latin`) when selected.
- Risks: high staleness and low completeness; likely heavy fallback to English and potential mismatch with current policy wording.
- Study notes: treat as backlog candidate for major refresh or temporarily de-prioritize if maintainer capacity is limited.

### FILE: `sources/base-system/systemd/po/bg.po`
- Purpose: Bulgarian translation catalog for the same policy/PAM/runtime strings.
- Important symbols/configuration: `PO-Revision-Date: 2025-02-11`; largely translated but includes some empty/fuzzy new entries (e.g., newer machine/network/home-related strings).
- Dependencies: gettext source extraction and translator updates from current POT.
- Integration role: near-complete Bulgarian UX for auth prompts and system management actions.
- Risks: partial gaps around newly introduced strings can create mixed-language prompts; fuzzy entries may weaken precision in privileged-action messaging.
- Study notes: run targeted update for new msgids from 2026 POT and clear fuzzy flags after review.

