# Research: sources/base-system/systemd/po/id.po

Source group: `group-008560-5d7d7560ee04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/po/hi.po`
- **Purpose:** Hindi gettext catalog for systemd UI/authentication text (polkit actions, `pam_systemd_home` prompts, and `dbus-unit` authorization messages).
- **Important symbols/config:** Standard PO header (`Language: hi`, `Plural-Forms: nplurals=2; plural=n > 1;`), many `c-format` entries with `%s`, and unit placeholders like `$(unit)`.
- **Dependencies:** Generated from systemd POT + maintained in Weblate; consumed through gettext by policy files (`org.freedesktop.*.policy`) and C sources.
- **Integration role:** Localizes high-impact admin/auth prompts across core/home/login/network/resolve/timedate/sysupdate paths.
- **Risks observed:** Noticeable `#, fuzzy` entries and some empty `msgstr` for newer strings (for example newer machine/resolve/sysupdate/policy additions), plus older PO revision date than POT date, indicating drift.
- **Study notes:** Prioritize clearing fuzzy/empty entries for security-sensitive auth prompts; validate placeholder fidelity (`%s`, `$(unit)`) during updates.

## `sources/base-system/systemd/po/hr.po`
- **Purpose:** Croatian localization catalog for the same systemd policy/auth/runtime messages.
- **Important symbols/config:** `Plural-Forms` has 3-form Croatian rule; includes many `#, fuzzy` markers and many untranslated (`msgstr ""`) blocks.
- **Dependencies:** gettext + Weblate workflow, tied to policy XML and C source references via `#:` lines.
- **Integration role:** Provides localized polkit dialogs and login/security messaging; affects clarity of privileged operations.
- **Risks observed:** Large coverage gaps (notably many `pam_systemd_home` and newer policy strings untranslated), plus fuzzy carryovers that may show stale wording.
- **Study notes:** This file looks significantly behind template evolution; focus on completing untranslated sections first, then resolve fuzzy accuracy.

## `sources/base-system/systemd/po/hu.po`
- **Purpose:** Hungarian localization for systemd permissions, login/home auth flows, and unit-management prompts.
- **Important symbols/config:** `Plural-Forms: nplurals=2; plural=n != 1;`; broad coverage including newer entries (sysupdate, machine/network/resolve additions), `c-format` placeholders preserved.
- **Dependencies:** gettext/Weblate pipeline; source references map to `org.freedesktop.*.policy`, `pam_systemd_home.c`, `dbus-unit.c`.
- **Integration role:** Appears to be a near-complete, current translation set used across many systemd components.
- **Risks observed:** Low structural risk; mostly linguistic quality risk (minor wording/typo-level issues), not obvious missing-string risk.
- **Study notes:** Good candidate as a reference language when backfilling other locales; keep an eye on terminology consistency for newer actions.

## `sources/base-system/systemd/po/ia.po`
- **Purpose:** Interlingua PO catalog intended to localize systemd operational/authentication text.
- **Important symbols/config:** Header is valid (`Language: ia`, `nplurals=2`), but most entries remain untranslated (`msgstr ""`), with only isolated translated lines.
- **Dependencies:** Same gettext/Weblate + systemd POT linkage.
- **Integration role:** Currently functions mostly as a scaffold; runtime will largely fall back to source language (English).
- **Risks observed:** Very high untranslated coverage means little effective localization; potential user-facing inconsistency if a few strings are translated but most are not.
- **Study notes:** Treat as early-stage locale; translation completeness is the primary work item before terminology refinement.

## `sources/base-system/systemd/po/id.po`
- **Purpose:** Indonesian translation catalog for systemd policy prompts, PAM dialogs, and service/unit authorization text.
- **Important symbols/config:** `Plural-Forms: nplurals=1; plural=0;` (Indonesian), extensive translated coverage, preserved `%s` and `$(unit)` placeholders, includes obsolete historical entries at bottom.
- **Dependencies:** gettext/Weblate, integrated with policy and C-origin strings as in other locales.
- **Integration role:** Production-usable locale coverage across core/home/login/network/resolve/sysupdate/timedate domains.
- **Risks observed:** Mostly copy/terminology quality risks (minor typos/inconsistencies), not major completeness risk.
- **Study notes:** Good operational completeness; next pass should be QA for wording consistency and typo cleanup rather than bulk translation.

