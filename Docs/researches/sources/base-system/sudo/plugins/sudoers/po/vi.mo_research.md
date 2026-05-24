# Research: sources/base-system/sudo/plugins/sudoers/po/vi.mo

Source group: `group-008360-62e2a8d6119c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/sudo/plugins/sudoers/po/uk.po`

- **Purpose**
  - Ukrainian gettext catalog for `sudoers` plugin/userland messages (policy, parser, auth, logging, `visudo`, `sudoreplay`, `cvtsudoers`, remote log server/TLS paths).
- **Important symbols/configuration**
  - PO header shows `Project-Id-Version: sudoers 1.9.18b1`, `POT-Creation-Date: 2025-10-05`, `PO-Revision-Date: 2025-10-08`.
  - `Plural-Forms: nplurals=4; ...` (Ukrainian plural logic).
  - Heavy use of format placeholders: `%s`, `%d`, `%u`, `%zu`, `%lld`, `%p`, `%m`; translation correctness must preserve these.
  - Contains obsolete entries (`#~`) preserving removed historical msgids.
- **Dependencies**
  - GNU gettext toolchain (`xgettext/msgfmt/msgmerge`) and runtime `libintl`.
  - Tightly coupled to msgids emitted by many sudo source units (`gram.y`, `toke.l`, `plugins/sudoers/*`, `logsrvd/*`, `lib/eventlog/*`).
- **Integration role**
  - Provides locale text for `sudoers` runtime/CLI diagnostics and help output under Ukrainian locale.
  - Broad coverage indicates this file is a core UX surface for nearly all sudoers subsystems.
- **Risks**
  - Placeholder mismatch risk can cause runtime format issues/crashes in C format calls.
  - Visible translation artifacts suggest QA gaps (e.g., mixed untranslated tails like `...will honor the EDITOR...`, duplicated English fragments), which may degrade UX.
  - Large catalog size increases merge-conflict/staleness risk during upstream msgid churn.
- **Study notes**
  - Prioritize automated checks (`msgfmt --check-format`) and spot-check high-impact security/auth/logging strings.
  - Review msgids around deprecations (`CHROOT`, `runchroot`, `-x`) to ensure wording matches current behavior.

---

### FILE: `sources/base-system/sudo/plugins/sudoers/po/vi.mo`

- **Purpose**
  - Compiled binary GNU MO catalog for Vietnamese translations of sudoers messages (runtime artifact, not source-editable like `.po`).
- **Important symbols/configuration**
  - Embedded metadata indicates older baseline: `Project-Id-Version: sudoers 1.8.26b1`, `PO-Revision-Date: 2018-11-01`, `Language: vi`, `Plural-Forms: nplurals=1; plural=0;`.
  - Contains serialized msgid/msgstr tables plus many C-format strings with `%...` placeholders.
- **Dependencies**
  - Generated from a Vietnamese `.po` via `msgfmt`; consumed by gettext/libintl at runtime.
  - Depends on exact msgid matches from sudo binaries; unmatched/new msgids fall back to source language.
- **Integration role**
  - Runtime localization payload for Vietnamese users; likely installed as `sudoers.mo` under locale path.
  - Serves the same message surface as `.po` but without source references/comments.
- **Risks**
  - **Version staleness**: 1.8-era catalog likely misses newer 1.9+ msgids (partial English fallback at runtime).
  - Binary file is hard to review/diff; provenance and regeneration path can be unclear.
  - Potential format-string drift cannot be safely audited from raw binary dump alone.
- **Study notes**
  - Treat `.mo` as build artifact; audit/maintain corresponding `.po` source instead.
  - Validate with `msgunfmt` + `msgfmt --check-format` against current POT to measure coverage and placeholder safety.

