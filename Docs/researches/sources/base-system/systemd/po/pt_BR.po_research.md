# Research: sources/base-system/systemd/po/pt_BR.po

Source group: `group-008564-14ba1c6938c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/po/pl.po`
- **Purpose**: Polish localization catalog for systemd user-facing auth/policy prompts and runtime PAM/login text.
- **Important symbols/config**: Standard gettext structure (`msgid`/`msgstr`), `c-format` entries with `%s`, `$(unit)` placeholders, header `Plural-Forms: nplurals=3` (Polish plural logic), Weblate metadata (updated 2026-05-19).
- **Dependencies**: Upstream message keys from systemd policy and code paths (`org.freedesktop.*.policy*`, `pam_systemd_home.c`, `dbus-unit.c`).
- **Integration role**: Supplies Polish text in polkit dialogs, login/authentication prompts, and service-management authorization messages.
- **Risks**: Placeholder integrity is critical (`%s`, `$(unit)`); mistranslation in auth/security flows can mislead operators. Contains obsolete `#~` entries (normal, but indicates churn history).
- **Study notes**: Appears largely complete/current; good baseline quality among these files.

## `sources/base-system/systemd/po/pt.po`
- **Purpose**: European Portuguese localization for the same systemd auth/policy/runtime surfaces.
- **Important symbols/config**: `Plural-Forms: nplurals=2; plural=n > 1;`, extensive `c-format` and `$(unit)` templated strings, recent revision (2026-05-19).
- **Dependencies**: Same upstream policy and source modules as other locale files.
- **Integration role**: Portuguese strings shown in polkit and systemd interactive/auth contexts.
- **Risks**: Consistency/terminology drift (e.g., “contentor”, “shell”, “pseudo TTY”) can reduce UX clarity; placeholder preservation remains high-impact.
- **Study notes**: No obvious untranslated blocks in provided content; generally complete.

## `sources/base-system/systemd/po/pt_BR.po`
- **Purpose**: Brazilian Portuguese localization for systemd policies and auth/runtime prompts.
- **Important symbols/config**: `Plural-Forms: nplurals=2; plural=n > 1;`, many `c-format` entries, `$(unit)` templating, older `PO-Revision-Date` (2026-04-22) vs POT date (2026-05-18).
- **Dependencies**: Same systemd policy/message sources.
- **Integration role**: Drives pt_BR text in privilege/auth dialogs and operational prompts.
- **Risks**: **Incomplete coverage** in provided excerpt: empty `msgstr` entries for some `machine1` inspection strings (e.g., “Inspect local virtual machines and containers/images” and corresponding auth messages). This causes fallback to English and uneven locale UX.
- **Study notes**: Likely lagging behind template updates; should prioritize filling empty entries and running placeholder/format checks.

## `sources/base-system/systemd/po/ro.po`
- **Purpose**: Romanian localization catalog for systemd.
- **Important symbols/config**: `Plural-Forms: nplurals=3` (Romanian), many `#, fuzzy` markers, numerous empty `msgstr` entries, `c-format` placeholders across security/auth strings.
- **Dependencies**: Same policy/code-originated keys as other locale files.
- **Integration role**: Romanian output for polkit, login, home-area, network/resolve/sysupdate authorization text.
- **Risks**: **High localization debt**: many untranslated/fuzzy strings, including security-critical PAM/home prompts and newer policy areas. Fuzzy reuse from unrelated strings can create incorrect meaning in auth contexts.
- **Study notes**: This file needs a focused translation pass plus gettext QA (`msgfmt --check`) to catch format/placeholder issues and reduce fallback-to-English behavior.

