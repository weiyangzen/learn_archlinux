# Research: sources/base-system/systemd/po/kab.po

Source group: `group-008561-e90a235ec2b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/po/it.po`
- **Purpose**: Italian gettext catalog for `systemd` user-facing/auth strings (PolicyKit prompts, `pam_systemd_home` login/token messages, `dbus-unit` auth prompts).
- **Important symbols/config**:
  - Header metadata: `POT-Creation-Date: 2026-05-18`, `PO-Revision-Date: 2026-03-05`, `Language: it`, `Plural-Forms: nplurals=2; plural=n != 1;`.
  - Uses `#, c-format` entries with `%s` and runtime templates like `$(unit)`; these must stay intact.
- **Dependencies**: Generated/consumed by gettext tooling; tied to source keys in `src/*/*.policy`, `src/home/pam_systemd_home.c`, `src/core/dbus-unit.c`.
- **Integration role**: Provides localized strings shown by polkit dialogs, login/auth flows, and unit-management authorization messages.
- **Risks**:
  - Some untranslated entries exist (`msgstr ""` for machine “Inspect …” strings).
  - At least one semantic mismatch: halt-related auth text translated with “ibernare” (hibernate), which can mislead users.
  - Mixed terminology style (`home area`, `dump`, imperative tone) may reduce UX consistency.
- **Study notes**: Prioritize completion/QA around empty entries, action-verb fidelity (halt/reboot/suspend/hibernate), and placeholder safety (`%s`, `$(unit)`).

### `sources/base-system/systemd/po/ja.po`
- **Purpose**: Japanese localization catalog for the same systemd auth/management surfaces.
- **Important symbols/config**:
  - `PO-Revision-Date: 2025-03-17` vs `POT-Creation-Date: 2026-05-18`.
  - `Plural-Forms: nplurals=1; plural=0;` (Japanese singular plural logic).
  - Extensive `c-format` and `$(unit)` entries preserved.
- **Dependencies**: gettext + upstream string extraction from policy files and C sources.
- **Integration role**: Japanese prompts across polkit, login/token auth, DNS/network/time/system update authorization paths.
- **Risks**:
  - Catalog timestamp lag suggests possible drift risk when upstream msgids change.
  - Minor wording quality issues (typos/unnatural phrases) can exist even when coverage is high.
- **Study notes**: Run msgmerge/status checks against current POT and do native-language review for naturalness/terminology consistency.

### `sources/base-system/systemd/po/ka.po`
- **Purpose**: Georgian translation catalog for systemd auth and operational prompts.
- **Important symbols/config**:
  - `PO-Revision-Date: 2026-05-19` (close to POT date), `Plural-Forms: nplurals=2; plural=n != 1;`.
  - Maintains `%s`/`$(unit)` placeholders and policy-linked msgids.
- **Dependencies**: gettext pipeline and source annotations from systemd policy/C files.
- **Integration role**: Localized dialogs/messages for service control, home management, machine/network/resolve/sysupdate/timedate operations.
- **Risks**:
  - A few visible spelling inconsistencies/typos in auth wording can impact polish/trust.
  - Terminology consistency (suspend/hibernate/power actions) should be validated across repeated strings.
- **Study notes**: Good recency; focus on linguistic QA and consistency checks rather than broad missing-translation recovery.

### `sources/base-system/systemd/po/kab.po`
- **Purpose**: Kabyle localization catalog for systemd prompts.
- **Important symbols/config**:
  - `PO-Revision-Date: 2026-03-25` predates `POT-Creation-Date: 2026-05-18`.
  - `Plural-Forms: nplurals=2; plural=n > 1;`.
  - Contains both translated and many empty `msgstr ""` entries.
- **Dependencies**: gettext + systemd source msgids across policy/C files.
- **Integration role**: Intended to localize the same auth/control surfaces, but currently only partial.
- **Risks**:
  - Large untranslated regions (notably many `login1`, `machine1`, `network1`, `resolve1`, `sysupdate1`, `timedate1`, and `dbus-unit` entries) likely cause fallback to English.
  - Incomplete coverage in security-sensitive prompts can create mixed-language UX during privileged operations.
- **Study notes**: Highest-priority file for completion. Start with empty auth-critical strings, then consistency pass for already translated segments and placeholder integrity.

