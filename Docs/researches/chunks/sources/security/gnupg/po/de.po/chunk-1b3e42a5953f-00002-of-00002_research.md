## `sources/security/gnupg/po/de.po` (chunk `...00002-of-00002`)

- **Purpose**
  - German localization catalog (`msgid` → `msgstr`) for GnuPG user-facing CLI/daemon messages.
  - This chunk is the tail portion and mixes active translations with many obsolete entries (`#~`), including historical help text and diagnostics.

- **Important symbols / configuration cues**
  - `#, c-format` marks format-sensitive strings; placeholder parity (e.g., `%s`, `%d`, `%lu`) must stay exact.
  - Active messages here center on certificate validation and IPC: OCSP/CRL status, Assuan failures, dirmngr/keyboxd/connect-agent/gpgconf command help.
  - Obsolete blocks (`#~`, some `#, fuzzy`) are retained translation history and typically excluded from runtime catalogs.

- **Dependencies**
  - GNU gettext PO workflow (`msgid`, `msgstr`, comments/flags).
  - Runtime emitters across GnuPG components inferred from strings: `gpg`, `gpgsm`, `dirmngr`, `gpg-agent`, `scdaemon`, `gpgconf`, `gpg-connect-agent`.
  - Assuan IPC and X.509 validation terms (OCSP, CRL) indicate coupling to certificate/network trust paths.

- **Integration role**
  - Not executable logic; provides localized text for error handling, prompts, usage/help, and security-state reporting.
  - Supports operator understanding during crypto/network failures and configuration tasks.

- **Risks**
  - Format-string mismatch risk in translated `c-format` entries can break output or diagnostics.
  - Security UX risk if translations are ambiguous for trust/validation outcomes (e.g., revoked vs non-current OCSP status).
  - Quality drift risk in old/fuzzy/obsolete entries; contributors may accidentally edit wrong (`#~`) entries.
  - Potential wording inconsistencies/typos in some strings can reduce clarity during incident handling.

- **Study notes**
  - Separate analysis of **active** vs **obsolete** entries before drawing conclusions about current behavior.
  - Prioritize review of active OCSP/CRL/Assuan strings because they appear in security-critical troubleshooting paths.
  - If maintaining this file, run gettext validation and placeholder checks after edits to catch `%`-token regressions.
