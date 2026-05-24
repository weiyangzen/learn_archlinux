# Research: sources/base-system/systemd/po/he.po

Source group: `group-008559-f43ad0ff26dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/po/fi.po`

- **Purpose**: Finnish gettext catalog for systemd user-facing/polkit/PAM strings across core services (`systemd1`, `home1`, `login1`, `network1`, `resolve1`, etc.).
- **Important symbols/config**:
  - Standard PO header fields (`POT-Creation-Date`, `PO-Revision-Date`, `Language: fi`, `Plural-Forms: nplurals=2; plural=n != 1;`).
  - Extensive `#: ...` source references tie each msg to concrete systemd policy/C sources.
  - `c-format` entries include `%s` placeholders from PAM prompts/errors.
- **Dependencies**:
  - GNU gettext PO workflow.
  - Upstream msgids generated from policy files and C sources.
  - Runtime consumers: polkit auth dialogs, `pam_systemd_home`, systemd D-Bus/policy actions.
- **Integration role**: Supplies Finnish localized auth prompts/errors and admin action descriptions shown during system/service/home/network operations.
- **Risks**:
  - Some entries are untranslated (`msgstr ""`) for newer machine inspection strings (`Inspect local virtual machines...` and related auth text), causing English fallback.
  - Translation consistency risk in security-sensitive prompts (PIN/password/recovery key phrasing).
- **Study notes**:
  - Mostly complete and current (2026 revision), but check untranslated machine1 inspection entries first.
  - Validate placeholder fidelity (`%s`, `$(unit)`) when updating.

---

### `sources/base-system/systemd/po/fr.po`

- **Purpose**: French localization catalog for the same systemd surface areas as `fi.po`.
- **Important symbols/config**:
  - Header indicates active maintenance (`PO-Revision-Date: 2026-03-07`), `Plural-Forms: nplurals=2; plural=n > 1;`.
  - Contains active entries plus `#~` obsolete translations (historical/deprecated msgids).
  - `c-format` lines for runtime interpolation.
- **Dependencies**:
  - gettext tooling and systemd POT extraction.
  - Source-linked policy/C strings across `src/*`.
- **Integration role**: French UI/auth text for polkit and PAM flows, including shutdown/suspend/reboot privileges and home-area auth.
- **Risks**:
  - Untranslated machine inspection entries (`msgstr ""`) remain in current catalog.
  - Obsolete `#~` entries can add maintenance noise if not periodically pruned.
- **Study notes**:
  - High overall coverage and polished style; prioritize filling remaining empty `machine1` inspection strings.
  - Keep wording consistency between similar policy pairs (inhibit vs delay, suspend vs hibernate).

---

### `sources/base-system/systemd/po/gl.po`

- **Purpose**: Galician localization catalog for systemd, but notably stale/incomplete versus the 2026 template.
- **Important symbols/config**:
  - Old metadata (`PO-Revision-Date: 2023-04-14`, `X-Generator: Weblate 4.15.2`).
  - Many `#, fuzzy` markers and many empty `msgstr ""` entries.
  - Plural rule: `nplurals=2; plural=n != 1;`.
- **Dependencies**:
  - Same gettext/systemd POT pipeline.
  - Heavily dependent on translation refresh from newer upstream msgids.
- **Integration role**: Intended Galician localization, but currently partial; many strings likely fall back to English.
- **Risks**:
  - High localization gap: untranslated auth/security prompts in `pam_systemd_home` and multiple policy areas.
  - `fuzzy` entries may be semantically wrong if accepted without review.
  - Security/UX risk: unclear or mixed-language prompts in authentication contexts.
- **Study notes**:
  - This file should be treated as backlog-heavy; triage by user-impact first:
    1) PAM login/security token prompts  
    2) power/session management polkit actions  
    3) network/resolve/sysupdate additions.
  - Run msgfmt checks after updates to catch formatting/placeholder issues.

---

### `sources/base-system/systemd/po/he.po`

- **Purpose**: Hebrew localization catalog for systemd policy and PAM/runtime messages.
- **Important symbols/config**:
  - Header is current (`PO-Revision-Date: 2026-03-12`).
  - Hebrew plural logic defined with 4 forms (`nplurals=4; ...`), important for any pluralized additions.
  - Broad coverage of `c-format` and `$(unit)` template strings.
- **Dependencies**:
  - gettext + systemd POT generation.
  - Runtime rendering in polkit dialogs, PAM prompts, and systemd D-Bus unit actions.
- **Integration role**: Provides RTL localized UX for privileged operations and auth/error messaging.
- **Risks**:
  - New machine inspection entries still untranslated (`msgstr ""`) for both action and auth lines.
  - Terminology consistency risk between “authorization/authentication” wording across similar actions.
  - RTL punctuation/quoting around placeholders (`$(unit)`) should be visually validated in UI.
- **Study notes**:
  - Coverage is otherwise strong; focus updates on the empty `machine1` inspect strings.
  - Verify runtime rendering of mixed LTR tokens (`%s`, `$(unit)`, acronyms like DNSSEC/LLMNR) in RTL contexts.

