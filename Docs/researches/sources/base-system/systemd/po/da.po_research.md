# Research: sources/base-system/systemd/po/da.po

Source group: `group-008557-2e7c8472c529`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/po/bo.po`

- **Purpose**
  - Tibetan (`bo`) gettext catalog for systemd user-facing/auth prompts (polkit actions, PAM/home flows, login1/hostname1/network1/resolve1/etc.).
  - Localizes security-relevant strings shown during privileged operations.

- **Important symbols/configuration**
  - Standard PO header fields: `POT-Creation-Date: 2026-05-18`, `PO-Revision-Date: 2026-03-16`, `Language: bo`, `Plural-Forms: nplurals=1; plural=0;`.
  - Uses `#, c-format` entries with `%s`; includes runtime placeholders like `$(unit)` in dbus-unit messages.
  - Source references (`#:`) map strings to systemd policy/C files for traceability.
  - Has translator guidance comment on **seat** terminology.

- **Dependencies**
  - GNU gettext PO/MO pipeline.
  - Upstream systemd message IDs from `.policy` and C sources (`pam_systemd_home.c`, `dbus-unit.c`, etc.).
  - Polkit/logind/systemd components consuming localized messages.

- **Integration role**
  - Provides Tibetan localization for authorization dialogs and authentication prompts across core systemd subsystems.

- **Risks**
  - Some strings remain untranslated (e.g., `Inspect local virtual machines and containers` + auth line; `Inspect local virtual machine and container images` + auth line).
  - Placeholder integrity (`%s`, `$(unit)`) is critical; any corruption breaks runtime formatting.
  - Terminology consistency risk across security/auth contexts (seat/session/token wording).

- **Study notes**
  - Prioritize filling the 4 untranslated machine-related entries.
  - Validate all `c-format` entries with `msgfmt --check-format`.
  - Keep glossary consistency for seat/session/token and policy wording.

---

### FILE: `sources/base-system/systemd/po/ca.po`

- **Purpose**
  - Catalan (`ca`) translation catalog for the same systemd policy/auth/system prompts.

- **Important symbols/configuration**
  - Header indicates active maintenance: `PO-Revision-Date: 2026-03-10`, `X-Generator: Weblate 5.16.2`.
  - `Plural-Forms: nplurals=2; plural=n != 1;`.
  - Includes `c-format` `%s` entries and `$(unit)` placeholders.
  - Contains obsolete (`#~`) historical messages at end.

- **Dependencies**
  - Gettext tooling and systemd POT extraction.
  - Weblate workflow for updates and review.

- **Integration role**
  - Supplies Catalan text for privileged actions and login/auth UX in systemd-managed components.

- **Risks**
  - Same untranslated machine-inspection pairs as `bo.po` (4 empty `msgstr` entries).
  - Minor quality issue: typo-like punctuation (`"usuari.."`) in one home-area auth string.
  - Placeholder mistakes would impact polkit/PAM/runtime prompt rendering.

- **Study notes**
  - Complete untranslated machine-inspection strings first.
  - Run QA pass for punctuation/style consistency and placeholder checks.
  - Review obsolete entries only if pruning policy requires cleanup.

---

### FILE: `sources/base-system/systemd/po/cs.po`

- **Purpose**
  - Czech (`cs`) localization for systemd administrative/authentication prompts.

- **Important symbols/configuration**
  - Maintained recently: `PO-Revision-Date: 2026-03-27`, `X-Generator: Weblate 5.16.2`.
  - Czech plural rule present: `nplurals=3` with full expression.
  - Uses `c-format` strings (`%s`) and systemd placeholders (`$(unit)`).

- **Dependencies**
  - Gettext + systemd source string extraction.
  - Translation platform workflow (Weblate).

- **Integration role**
  - Delivers Czech messages for polkit checks, home/login/network/resolve/sysupdate/timedate interactions.

- **Risks**
  - Same untranslated machine inspection entries (4 empty `msgstr` values).
  - Some wording consistency issues possible (e.g., mixed “sezení/stanoviště” style), worth glossary review.
  - Formatting placeholders must remain exact.

- **Study notes**
  - Fill the 4 missing machine-inspection translations.
  - Validate with `msgfmt -c` and style review for consistent terminology.
  - Cross-check security-sensitive prompts (password/token/lockout) for clarity.

---

### FILE: `sources/base-system/systemd/po/da.po`

- **Purpose**
  - Danish (`da`) systemd localization file, but notably stale/incomplete versus current POT.

- **Important symbols/configuration**
  - Old revision metadata: `PO-Revision-Date: 2021-06-02`, `X-Generator: Weblate 4.6.2`; POT is 2026.
  - Many `#, fuzzy` markers and many empty `msgstr` entries.
  - Contains `c-format` and `$(unit)` placeholders; several translations appear semantically mismatched to msgid.

- **Dependencies**
  - Same gettext/systemd extraction path; depends on regular sync with updated POT (currently lagging heavily).

- **Integration role**
  - Intended to localize Danish prompts, but current state likely causes widespread English fallback or incorrect strings.

- **Risks**
  - High localization quality risk:
    - Numerous untranslated entries (especially newer subsystems/messages).
    - Fuzzy entries may be excluded from compiled catalogs (or be low-confidence if forced), producing fallback text.
    - Several apparent mis-mapped translations in security-critical messages (e.g., UNIX signal/delete/freeze texts mapped to unrelated wording).
  - Elevated user confusion risk in auth/privilege flows.

- **Study notes**
  - Treat as remediation priority:
    1. Sync with latest POT and clear fuzzy backlog.
    2. Fill empty `msgstr` entries.
    3. Audit mismatched translations in `dbus-unit.c` section first (security/action semantics).
    4. Run strict checks (`msgfmt -c --check-format`) and human review.

