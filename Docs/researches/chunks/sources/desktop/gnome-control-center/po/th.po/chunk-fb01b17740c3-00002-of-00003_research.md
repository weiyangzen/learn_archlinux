### `sources/desktop/gnome-control-center/po/th.po` (chunk `262144-524288`)

**Purpose**
- Thai gettext catalog segment for GNOME Control Center UI text.
- Localizes strings across many panels: Privacy/Usage, Search, Sharing, Sound, System (About/Date & Time/Region/Remote Desktop/Users), Accessibility, Wacom, Wellbeing, WWAN, and shell metadata.

**Important symbols / configuration seen**
- Core PO fields: `msgid` (source), `msgstr` (Thai translation), `msgctxt` (disambiguation), `msgid_plural` + `msgstr[0]` (plural).
- Source mapping comments `#:` tie each string to exact UI/code file locations (`.blp`, `.c`, `.desktop.in`, `.gschema.xml`, policy files).
- Flags and workflow markers:
  - `#, fuzzy` indicates translation needs review.
  - `#, c-format` means placeholders like `%s`, `%d`, `%u` must be preserved exactly.
  - `#~` marks obsolete/removed historical entries.
- Keyboard accelerators are encoded with `_` in translated strings and must remain usable.

**Dependencies / integration role**
- Depends on gettext/i18n toolchain and GNOME build/install locale flow.
- Integrates directly with runtime UI rendering, panel search keywords, accessibility labels, dialogs, and policy/auth prompts.
- Cross-file coupling is explicit via `#:` references; translation correctness affects many modules, not just one panel.

**Risks observed in this chunk**
- Untranslated or incomplete items exist (e.g., empty `msgstr` entries like `"F_irst Day of the Week"`, `"Slot %d %s"`).
- Multiple `fuzzy` entries may ship stale wording or fall back to English.
- Placeholder-sensitive strings (`c-format`) are high-risk if token order/count changes.
- Accelerator collisions (`_`) can break mnemonic UX in Thai UI.
- Obsolete `#~` blocks are noisy; manual editing can accidentally revive outdated text.
- Chunk starts mid-stream (partial-byte boundary), so full-file header metadata (charset/plural rule) is not visible here.

**Study notes**
- Prioritize QA pass on: `fuzzy`, empty `msgstr`, and `c-format` lines first.
- Validate accelerator uniqueness within each panel page.
- Compare against referenced source files for recently added UI terms (notably Remote Desktop, Wellbeing, WWAN, Accessibility updates).
- Keep an eye on semantic consistency for status words (`Off/Enabled/Active`, network modes, auth/policy prompts) across panels.
