# Research: sources/arch-packaging/archinstall/archinstall/locales/es/LC_MESSAGES/base.po

## Purpose
Human-editable Spanish gettext catalog for Archinstall. It defines Spanish translations for installer prompts, menu labels, warnings, post-install options, and help text that are compiled into `base.mo`.

## Important Symbols / Config
- Header metadata:
  - `Language: es`
  - `Last-Translator: esbendev <bsmith@scnctech.com>`
  - `Content-Type: text/plain; charset=UTF-8`
  - `X-Generator: Poedit 3.8`
- Scope/size:
  - `2223` lines
  - `677` `msgid` entries (including header entry)
  - `31` `python-brace-format` flagged entries
  - `6` obsolete (`#~`) entries retained as history
- Validation:
  - `msgfmt --statistics`: `676 translated messages`
  - `msgfmt -c`: passes format checks (`ok`)

## Dependencies
- Source-of-truth relationship with:
  - `archinstall/locales/base.pot` (upstream template / active message universe)
  - `archinstall/locales/es/LC_MESSAGES/base.mo` (compiled runtime artifact)
- Runtime loading path is handled by `archinstall/lib/translationhandler.py` through gettext domain `base`.
- Coverage percentage shown in UI is derived from translation catalog size vs `base.pot` message count.

## Integration Role
- Provides end-user Spanish text across nearly all installer subsystems: disk partitioning, encryption, network, package selection, profiles, bootloader, mirrors, authentication, and TUI help keybindings.
- Contains many operationally sensitive confirmations (wipe/format/encrypt/reset), so translation clarity directly affects destructive action safety.
- Supports modern feature prompts already present in this snapshot (LVM variants, HSM/FIDO2/U2F, UKI, Bluetooth, print service, snapshot/compression choices).

## Risks
- Terminology consistency risk: mixed wording appears across repeated concepts (e.g., `distribución` vs `diseño`, variations around network manager naming/capitalization).
- Typographic/orthographic quality risk: several visible misspellings or accents inconsistencies (example classes: `sincronización/syncronization` variants, `algorimto`, `conección`, etc.) that can reduce trust/readability.
- Duplicate/near-duplicate string risk from upstream msgid churn: multiple semantically similar entries exist (with/without punctuation/newlines/casing), increasing maintenance burden.
- Obsolete entry accumulation (`#~`) can hide stale terminology and increase reviewer noise.

## Study Notes
- Formatting integrity currently passes strict gettext checks; keep `python-brace-format` placeholders unchanged during edits.
- When updating, prioritize normalization of repeated critical prompts (formatting/boot/encryption warnings) before cosmetic wording.
- After edits, regenerate `base.mo` and rerun `msgfmt -c --statistics` to catch regressions early.
- For translation QA, diff against `base.pot` and scan for repeated English-source variants that should be consolidated upstream.
