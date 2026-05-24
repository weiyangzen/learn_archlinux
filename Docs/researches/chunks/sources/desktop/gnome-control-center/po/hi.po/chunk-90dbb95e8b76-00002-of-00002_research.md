## `sources/desktop/gnome-control-center/po/hi.po` (chunk `00002/00002`)

### Purpose
Hindi (`hi`) localization catalog for GNOME Control Center, mapping English UI strings (`msgid`) to Hindi translations (`msgstr`) across many panels.

### Important symbols/configuration seen in this chunk
- Core PO entries: `msgid`, `msgstr`, plus source refs (`#:`) into C/UI/desktop/policy/schema files.
- Contextual translations: `msgctxt` (e.g., `volume`, `Fingerprint enroll state`, `display setting`).
- Plurals: `msgid_plural` with indexed forms (`msgstr[0]`, `msgstr[1]`).
- Format/markup-sensitive entries:
  - C-format placeholders: `%s`, `%d`, `%u`, `%ld`, `%1$u`, `%2$s`
  - Inline markup: `<b>…</b>`
  - Mnemonics/accelerators via `_` markers in labels.
- Includes strings from:
  - Panels: sharing, sound, system (about/datetime/region/remote desktop/ssh/users), universal-access, wacom, wellbeing, wwan
  - Shell metadata (`.desktop`, appdata, gschema, help overlay)
  - `subprojects/gvc` mixer strings

### Dependencies and integration role
- Depends on GNU gettext pipeline used by GNOME (`po` compilation to `.mo`).
- Tightly coupled to GNOME Control Center source/UI definitions referenced in comments.
- Integrates at runtime when locale is Hindi, affecting:
  - Panel labels and toggles
  - Error/auth/policy prompts
  - Search keywords in `.desktop` files
  - Shell help/about/settings metadata

### Risks observed in this chunk
- Placeholder integrity risk: formatted strings must preserve specifiers and ordering exactly.
- Accelerator risk: `_` mnemonic markers can conflict or be dropped.
- Terminology consistency risk across overlapping domains (remote desktop/login/sharing/security).
- Potential translation quality mismatches visible in snippet (examples worth review):
  - `Input Device` translated as “इनपुट आवाज़” (looks semantically off).
  - `_Desktop Sharing` translated as “फाइल साझाकरण (_D)” (possible copy/meaning mismatch).
  - `Unmute` translated as “अमूक” (may be typo/incorrect term).

### Study notes
- Prioritize QA on:
  - `c-format`/plural/context entries
  - Security-sensitive and auth flows (users, domain join, fingerprint, SIM/PIN/PUK, remote access)
  - Search-term strings that must keep semicolon structure
- This chunk is broad and UI-critical: one catalog impacts most of GNOME Settings surface for Hindi users.
