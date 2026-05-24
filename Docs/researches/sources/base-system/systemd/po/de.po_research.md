# Research: sources/base-system/systemd/po/de.po

Source group: `group-008558-398c7eaca3b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/po/de.po`
- **Purpose:** German localization catalog for systemd/polkit actions and runtime auth prompts (`pam_systemd_home.c`, `dbus-unit.c`, multiple `org.freedesktop.*.policy` domains).
- **Important symbols/config:** Standard gettext header; `Plural-Forms: nplurals=2; plural=n != 1;`; placeholders like `%s` and `$(unit)` are preserved; metadata is current (`POT-Creation-Date: 2026-05-18`, `PO-Revision-Date: 2026-04-28`).
- **Dependencies:** Tied to upstream msgids from systemd source/policy files and gettext tooling/Weblate workflow.
- **Integration role:** Feeds German UI/auth text shown by systemd services, polkit prompts, and PAM login/security-token flows.
- **Risks:** A few untranslated entries remain (notably machine inspection actions/images); minor wording/typo inconsistencies (e.g., mixed “Legitimierung/Authentifizierung”, isolated spelling issues) can reduce UX consistency.
- **Study notes:** Coverage is high overall; focus review on untranslated `machine1` inspection entries and consistency pass for terminology.

## `sources/base-system/systemd/po/el.po`
- **Purpose:** Greek localization for the same systemd policy/auth surface.
- **Important symbols/config:** `Plural-Forms: nplurals=2; plural=n != 1;`; updated recently (`PO-Revision-Date: 2026-05-01`); placeholders appear correctly retained.
- **Dependencies:** Same gettext + upstream systemd msgid dependency chain.
- **Integration role:** Provides Greek-facing authorization/login/security-token/system-control messages.
- **Risks:** Untranslated gaps exist in `machine1` inspection strings (empty `msgstr`); one obsolete fuzzy entry indicates minor translation memory drift.
- **Study notes:** Generally strong completeness and consistency; patch remaining empty inspection strings first.

## `sources/base-system/systemd/po/es.po`
- **Purpose:** Spanish localization catalog for systemd policy and runtime prompts.
- **Important symbols/config:** Recent metadata (`PO-Revision-Date: 2026-05-16`); `Plural-Forms: nplurals=2; plural=n != 1;`; placeholders mostly preserved.
- **Dependencies:** gettext/Weblate pipeline + source-linked msgids from policy files and C sources.
- **Integration role:** User-visible Spanish text for privileged operations, login/PIN flows, and service control actions.
- **Risks:** Some semantic mismatches and quality defects despite broad coverage (e.g., “Activate a home area” rendered as creation; some portable-service auth lines appear mismapped to disk-image actions; spelling/grammar inconsistencies). Also empty `machine1` inspection translations.
- **Study notes:** Needs QA beyond completeness: run msg-level semantic validation against English source, especially in `home1`, `portable1`, and resolver subscription/statistics strings.

## `sources/base-system/systemd/po/et.po`
- **Purpose:** Estonian localization for systemd policy/authentication messages.
- **Important symbols/config:** `PO-Revision-Date: 2025-12-17` (older than template date), `Plural-Forms: nplurals=2; plural=n != 1;`; contains fuzzy markers and several empty `msgstr`.
- **Dependencies:** gettext msgid sync with evolving upstream policy/C strings.
- **Integration role:** Supplies Estonian prompts for auth and system management flows where translated.
- **Risks:** Partial translation coverage is significant (multiple empty strings across `login1`, `machine1`, `portable1`, some `pam_systemd_home` token messages); stale revision suggests drift risk and English fallback in many paths.
- **Study notes:** Prioritize untranslated security-sensitive/user-guidance prompts first (token PIN, inhibit/shutdown policy, container/portable actions), then do terminology cleanup.

## `sources/base-system/systemd/po/eu.po`
- **Purpose:** Basque localization file for systemd authorization and runtime prompt strings.
- **Important symbols/config:** Very stale (`PO-Revision-Date: 2023-06-03`) vs template (`2026-05-18`); many `fuzzy` flags and large numbers of empty `msgstr`.
- **Dependencies:** Strongly dependent on gettext merge updates to catch up with newer systemd msgids.
- **Integration role:** Intended Basque translation layer, but currently only partial coverage for core areas.
- **Risks:** High untranslated surface across `home1`, `login1`, `machine1`, `network1`, `resolve1`, `sysupdate1`, `timedate1`, and `dbus-unit` prompts; many operations will likely fall back to English, reducing localization quality and possibly user clarity for privileged actions.
- **Study notes:** This file needs a full refresh cycle (`msgmerge` + translation pass). Start with high-frequency/security prompts and remove fuzzy placeholders with source-accurate translations.

