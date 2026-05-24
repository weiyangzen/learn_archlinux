# Research: sources/base-system/systemd/po/sr@latin.po

Source group: `group-008566-81abe494ed38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/po/sr@latin.po`
- **Purpose:** Serbian Latin localization catalog for systemd user-facing auth/policy prompts.
- **Important symbols/configuration:** `Language: sr@latin`; `Plural-Forms: nplurals=3` (Serbian plural logic); metadata shows `POT-Creation-Date: 2026-05-18` vs `PO-Revision-Date: 2026-04-12`.
- **Dependencies:** Generated/maintained via GNU gettext flow against `systemd.pot`; strings sourced from polkit policy files and C sources (`pam_systemd_home.c`, `dbus-unit.c`).
- **Integration role:** Runtime/UI localization for privilege prompts, login/auth failures, and service-management actions.
- **Risks:** Noticeable untranslated `msgstr ""` blocks (notably many `pam_systemd_home.c`, `dbus-unit.c`, and some `machine1.policy` entries) likely cause English fallback and inconsistent UX.
- **Study notes:** Good coverage of older policy strings; likely behind template updates due to revision date lag.

## `sources/base-system/systemd/po/sv.po`
- **Purpose:** Swedish localization catalog for the same systemd message domain.
- **Important symbols/configuration:** `Language: sv`; `Plural-Forms: nplurals=2; plural=n != 1;`; recent revision (`2026-05-19`) and Weblate-managed metadata.
- **Dependencies:** gettext template sync (`systemd.pot`), same source refs from policy/C files.
- **Integration role:** Provides near-complete Swedish text for policykit prompts and PAM/auth flows.
- **Risks:** Contains `#~` obsolete translations (not harmful at runtime but maintenance noise); minor terminology consistency issues may remain.
- **Study notes:** Appears substantially complete, including newer `dbus-unit.c` strings.

## `sources/base-system/systemd/po/systemd.pot`
- **Purpose:** Canonical gettext template for systemd translatable strings.
- **Important symbols/configuration:** Empty `msgstr`; template metadata (`POT-Creation-Date: 2026-05-18`); `#, fuzzy` marker in header; dense source references (`#: ...`).
- **Dependencies:** Produced by extraction from source/policy files; consumed by `msgmerge` to update language `.po` files.
- **Integration role:** Contract between upstream source text and all locale catalogs; defines translation scope.
- **Risks:** Any source-string change here invalidates existing translations until catalogs are merged/retranslated; fuzzy state can signal incomplete localization workflows if not cleared downstream.
- **Study notes:** Includes policy and auth strings across core/home/login/network/resolve/sysupdate/timedate and `dbus-unit.c`.

## `sources/base-system/systemd/po/tr.po`
- **Purpose:** Turkish localization catalog for systemd.
- **Important symbols/configuration:** `Language: tr`; `Plural-Forms: nplurals=1; plural=0;`; recent revision (`2026-05-19`), Weblate-managed.
- **Dependencies:** gettext pipeline + source refs identical in structure to other locales.
- **Integration role:** Full Turkish UX coverage for auth/polkit/service-management prompts.
- **Risks:** Mostly complete, but some phrasing quality/grammar anomalies are visible (example around halt-system auth sentence), and obsolete `#~` entries remain.
- **Study notes:** Broadly up to date with template, including `dbus-unit.c` strings.

## `sources/base-system/systemd/po/ug.po`
- **Purpose:** Uyghur localization catalog for systemd.
- **Important symbols/configuration:** `Language: ug`; `Plural-Forms: nplurals=1; plural=0;`; `X-Generator: manual`; revision (`2026-03-16`) predates current POT date.
- **Dependencies:** gettext-compatible PO file tied to same systemd source refs.
- **Integration role:** Supplies Uyghur translations for policy and authentication messaging.
- **Risks:** Some entries remain untranslated (`msgstr ""`, notably `machine1.policy` inspect strings), and mixed untranslated technical terms (`seat`, `shell`, `portable service image`) may reduce consistency/readability.
- **Study notes:** Coverage is extensive but not fully synchronized with latest template additions.

