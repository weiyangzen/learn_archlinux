# Research: sources/base-system/sudo/po/ja.mo

Source group: `group-008387-fb8c4c71fd76`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/po/it.po`
- **Purpose:** Italian gettext catalog (`msgid` → `msgstr`) for sudo user-facing/runtime messages.
- **Important symbols/config:** Standard PO header fields are present and current (`Project-Id-Version: sudo-1.9.18b1`, `POT-Creation-Date: 2025-10-05`, `PO-Revision-Date: 2025-10-08`, `Plural-Forms: nplurals=2; plural=(n!=1);`). Heavy use of `#, c-format` entries means placeholder integrity matters.
- **Dependencies:** Generated from sudo source message extraction; compiled by `msgfmt` into `it.mo`; consumed at runtime via locale resolution (`LANG/LC_MESSAGES`).
- **Integration role:** Localizes sudo diagnostics/help text across core subsystems (policy/plugin loading, SELinux/AppArmor, exec, sudoedit, I/O logging).
- **Risks:** Any `%` placeholder/order mismatch can break formatting at runtime; translation drift if POT updates outpace PO maintenance.
- **Study notes:** Broad coverage suggests this locale tracks upstream closely; verify with `msgfmt -c` and msgmerge status against current POT.

## FILE: `sources/base-system/sudo/po/ja.mo`
- **Purpose:** Compiled Japanese message catalog (binary `.mo`) used directly by sudo at runtime.
- **Important symbols/config:** Embedded metadata shows `Project-Id-Version: sudo 1.9.18b1`, `PO-Revision-Date: 2025-10-08`, `Plural-Forms: nplurals=1; plural=0;`.
- **Dependencies:** Built from `ja.po` via gettext toolchain; loaded by libc/gettext message lookup.
- **Integration role:** Production runtime artifact for Japanese localization.
- **Risks:** Binary format is not review-friendly in raw dumps; hard to diff semantically without decompiling (`msgunfmt`). Any compile-time mismatch from source PO is opaque here.
- **Study notes:** Strings align with sudo surface area (policy, audit, SELinux, sudoedit, CLI help). Prefer validating against `ja.po` and regenerating from source of truth.

## FILE: `sources/base-system/sudo/po/ja.po`
- **Purpose:** Source Japanese translations for sudo messages.
- **Important symbols/config:** Header is current for 1.9.18b1 (`POT-Creation-Date: 2025-10-05`, `PO-Revision-Date: 2025-10-08`); plural rule fixed to single-form Japanese (`nplurals=1`); includes many `c-format` entries.
- **Dependencies:** Feeds `ja.mo`; depends on upstream msgids staying synchronized.
- **Integration role:** Canonical editable Japanese localization source in this tree.
- **Risks:** Numerous security/privilege/error strings mean translation ambiguity can mislead operators; placeholder safety remains critical.
- **Study notes:** Coverage appears comprehensive and coherent; includes obsolete (`#~`) history useful for migration/regression checks.

## FILE: `sources/base-system/sudo/po/ka.mo`
- **Purpose:** Compiled Georgian runtime catalog.
- **Important symbols/config:** Embedded header indicates older base (`Project-Id-Version: sudo 1.9.17rc1`, `POT-Creation-Date: 2025-06-08`, `PO-Revision-Date: 2025-09-20`, `nplurals=2`).
- **Dependencies:** Compiled from `ka.po`; runtime-loaded by gettext.
- **Integration role:** Georgian localization artifact shipped/consumed by sudo runtime.
- **Risks:** Version lag versus 1.9.18b1 locales suggests potential missing/new msgids; binary dump already exposes suspicious broken text fragments, implying quality/consistency issues may ship directly.
- **Study notes:** Should be regenerated after PO cleanup and merge with newer POT to avoid stale or malformed runtime strings.

## FILE: `sources/base-system/sudo/po/ka.po`
- **Purpose:** Georgian translation source catalog.
- **Important symbols/config:** Header tracks older upstream template (`sudo 1.9.17rc1`, POT date 2025-06-08). Contains full sudo message domains with `c-format` usage.
- **Dependencies:** Source for `ka.mo`; relies on msgmerge/msgfmt validation.
- **Integration role:** Editable localization source for Georgian in sudo packaging.
- **Risks:** Visible translation defects: truncated/incomplete msgstr (e.g., execute-command banner), likely option-letter mistakes (`-I` vs `-i`/`-l`), and some incomplete error messages. These can confuse users and degrade CLI help reliability.
- **Study notes:** High-priority QA target: run `msgfmt -c`, diff against latest POT, fix malformed entries, then rebuild `ka.mo`.

## FILE: `sources/base-system/sudo/po/ko.mo`
- **Purpose:** Compiled Korean runtime catalog.
- **Important symbols/config:** Embedded metadata shows current track (`Project-Id-Version: sudo 1.9.18b1`, `PO-Revision-Date: 2025-10-13`, `nplurals=1`).
- **Dependencies:** Built from Korean PO via gettext; consumed by sudo runtime localization path.
- **Integration role:** Runtime Korean user-facing messages/help.
- **Risks:** As a binary artifact, direct review is limited; translation nuance issues are harder to audit here than in PO source.
- **Study notes:** Message inventory appears complete and aligned with modern sudo features (approval plugins, intercept mode, RBAC warnings); validate by regenerating from PO and checking for placeholder consistency.

