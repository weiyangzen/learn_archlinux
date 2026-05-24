# Research: sources/desktop/sddm/data/translations/sr@ijekavianlatin.ts

Source group: `group-017530-e6aa678e0227`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/sddm/data/translations/CMakeLists.txt`
- **Purpose:** Build/install SDDM greeter translation binaries (`.qm`) from listed `.ts` sources.
- **Important symbols/config:** `TRANSLATION_FILES`, `qt_add_translation(QM_FILES ...)`, `install(... DESTINATION "${COMPONENTS_TRANSLATION_DIR}")`, `components-translation` custom target.
- **Dependencies/integration:** Qt Linguist/CMake translation pipeline; output consumed by greeter runtime locale loading.
- **Risks/study notes:** `hsb.ts` appears in provided sources but is not listed here, so it may never be compiled/installed.

### `sources/desktop/sddm/data/translations/ar.ts`
- **Purpose:** Arabic UI strings for `PictureBox`, `QObject`, `TextConstants`.
- **Important symbols/config:** Placeholder-preserving `%1`, `%1 (Wayland)`; includes newer password-change strings.
- **Dependencies/integration:** Must match source keys from QML/C++ contexts exactly.
- **Risks/study notes:** Several apparent wording/orthography issues and potentially ambiguous `Suspend` translation; worth native review.

### `sources/desktop/sddm/data/translations/bg.ts`
- **Purpose:** Bulgarian localization with broad `TextConstants` coverage.
- **Important symbols/config:** Includes extended auth/password-change entries and power actions.
- **Dependencies/integration:** Standard Qt TS context/key mapping.
- **Risks/study notes:** Mostly complete; check style consistency and punctuation for long status messages.

### `sources/desktop/sddm/data/translations/bn.ts`
- **Purpose:** Bengali localization for core login flow.
- **Important symbols/config:** Translator comments present; `%1 (Wayland)` translation is empty.
- **Dependencies/integration:** Qt fallback behavior applies when translation empty/missing.
- **Risks/study notes:** Partial/outdated set (missing many newer keys like show/hide password, suspend/hibernate).

### `sources/desktop/sddm/data/translations/ca.ts`
- **Purpose:** Catalan translation of common greeter text.
- **Important symbols/config:** Covers base login/power/session strings.
- **Dependencies/integration:** Compiled to `.qm` via CMake list.
- **Risks/study notes:** Appears older subset; missing newer password workflow strings.

### `sources/desktop/sddm/data/translations/cs.ts`
- **Purpose:** Czech localization for base greeter prompts.
- **Important symbols/config:** Standard `%1 (Wayland)` handling and core `TextConstants`.
- **Dependencies/integration:** Exact source-key matching required.
- **Risks/study notes:** Lacks newer optional strings; “Session” wording may be less natural contextually.

### `sources/desktop/sddm/data/translations/da.ts`
- **Purpose:** Danish translation with extended coverage.
- **Important symbols/config:** Includes show/hide password, password-change round, `Unregistered user`.
- **Dependencies/integration:** Fuller parity with newer `TextConstants` set.
- **Risks/study notes:** Good completeness; verify specialized wording for auth failure states.

### `sources/desktop/sddm/data/translations/de.ts`
- **Purpose:** German localization with broad key coverage.
- **Important symbols/config:** Includes modern password management/status entries.
- **Dependencies/integration:** Standard Qt TS pipeline.
- **Risks/study notes:** Some strings are paraphrased (e.g., “Change password”); verify UX intent alignment vs literal source.

### `sources/desktop/sddm/data/translations/es.ts`
- **Purpose:** Spanish translation for login/power basics.
- **Important symbols/config:** Core contexts present; no extended password-change keys.
- **Dependencies/integration:** Uses same context names as other locales.
- **Risks/study notes:** Likely incomplete relative to current source string inventory.

### `sources/desktop/sddm/data/translations/et.ts`
- **Purpose:** Estonian base localization.
- **Important symbols/config:** Core login/session/power keys present.
- **Dependencies/integration:** Standard TS→QM flow.
- **Risks/study notes:** Missing newer keys; likely falls back to source language for newer UI states.

### `sources/desktop/sddm/data/translations/eu.ts`
- **Purpose:** Basque translation for core greeter UI.
- **Important symbols/config:** Contains suspicious trailing `>` characters in two translations.
- **Dependencies/integration:** XML text parsing tolerates `>`, but rendered output may include stray glyphs.
- **Risks/study notes:** High-priority cleanup for `Press to login` and `%1 (Wayland)` strings.

### `sources/desktop/sddm/data/translations/fa.ts`
- **Purpose:** Persian localization for base login text.
- **Important symbols/config:** `%1 (Wayland)` marked `type="unfinished"`.
- **Dependencies/integration:** Unfinished entries commonly fall back to source text.
- **Risks/study notes:** Partial coverage; review RTL rendering and remaining untranslated entries.

### `sources/desktop/sddm/data/translations/fi.ts`
- **Purpose:** Finnish localization.
- **Important symbols/config:** `Press to login` and `%1 (Wayland)` are unfinished.
- **Dependencies/integration:** Other core strings translated; newer password workflow largely absent.
- **Risks/study notes:** Mixed completeness; prioritize finishing unfinished entries first.

### `sources/desktop/sddm/data/translations/fr.ts`
- **Purpose:** French translation with extended auth/power coverage.
- **Important symbols/config:** Includes show/hide password, password-change round and abort messaging.
- **Dependencies/integration:** Good alignment with expanded `TextConstants`.
- **Risks/study notes:** Check consistency of formal/informal phrasing and punctuation spacing norms.

### `sources/desktop/sddm/data/translations/gl.ts`
- **Purpose:** Galician translation for core strings.
- **Important symbols/config:** `<TS>` lacks explicit `version`/`language` attributes in snippet.
- **Dependencies/integration:** Works if metadata inferred, but less robust for tooling/linting.
- **Risks/study notes:** Consider normalizing TS header metadata and adding newer missing keys.

### `sources/desktop/sddm/data/translations/he.ts`
- **Purpose:** Hebrew localization with broad modern coverage.
- **Important symbols/config:** Includes full password workflow, suspend/hibernate, show/hide.
- **Dependencies/integration:** RTL locale; context-key parity looks strong.
- **Risks/study notes:** Validate RTL punctuation/parentheses behavior around `%1 (Wayland)`.

### `sources/desktop/sddm/data/translations/hi_IN.ts`
- **Purpose:** Hindi (India) localization for core login UI.
- **Important symbols/config:** `Press to login` and `%1 (Wayland)` unfinished.
- **Dependencies/integration:** Base keys translated, but advanced ones missing.
- **Risks/study notes:** Partial status; may produce mixed Hindi/English UX.

### `sources/desktop/sddm/data/translations/hsb.ts`
- **Purpose:** Upper Sorbian localization with strong key coverage.
- **Important symbols/config:** Includes extensive modern auth/password entries.
- **Dependencies/integration:** Standard TS structure and context parity.
- **Risks/study notes:** Not listed in provided `CMakeLists.txt`; likely orphaned unless list updated.

### `sources/desktop/sddm/data/translations/hu.ts`
- **Purpose:** Hungarian base localization.
- **Important symbols/config:** Two unfinished entries in `PictureBox`/`QObject`.
- **Dependencies/integration:** Core `TextConstants` present, advanced entries mostly absent.
- **Risks/study notes:** Partial and potentially outdated vocabulary (`Layout` as `Nézet`) needs UX review.

### `sources/desktop/sddm/data/translations/ie.ts`
- **Purpose:** Interlingue localization, apparently tied to older source layout.
- **Important symbols/config:** Contains `<location ...>` metadata and source strings with double spaces (`Enter  username`).
- **Dependencies/integration:** Source-key exactness matters; spacing mismatches can break lookup if not obsolete-handled.
- **Risks/study notes:** High drift risk vs current source texts; likely needs `lupdate` refresh/merge.

### `sources/desktop/sddm/data/translations/is.ts`
- **Purpose:** Icelandic localization for base greeter functionality.
- **Important symbols/config:** Core login/session/power set present.
- **Dependencies/integration:** Standard Qt TS usage.
- **Risks/study notes:** Missing newer password-workflow keys; fallback behavior expected there.

### `sources/desktop/sddm/data/translations/it.ts`
- **Purpose:** Italian localization.
- **Important symbols/config:** Unfinished entries for `Press to login` and `%1 (Wayland)`.
- **Dependencies/integration:** Core translations present; limited extended coverage.
- **Risks/study notes:** Mixed completeness; prioritize finishing unfinished entries and adding newer keys.

### `sources/desktop/sddm/data/translations/ja.ts`
- **Purpose:** Japanese localization with broad feature coverage.
- **Important symbols/config:** Includes full password flow and power state strings.
- **Dependencies/integration:** Good context parity across `PictureBox`, `QObject`, `TextConstants`.
- **Risks/study notes:** Appears robust; only routine terminology consistency checks needed.

### `sources/desktop/sddm/data/translations/ka.ts`
- **Purpose:** Georgian localization with rich metadata and broad key coverage.
- **Important symbols/config:** Extra PO header fields plus complete modern auth/power strings.
- **Dependencies/integration:** Standard TS plus metadata useful for translation provenance.
- **Risks/study notes:** Validate naming consistency (`მომხარებლის` typo appears likely in username phrases).

### `sources/desktop/sddm/data/translations/kk.ts`
- **Purpose:** Kazakh base localization.
- **Important symbols/config:** Core keys translated, no expanded password round-trip strings.
- **Dependencies/integration:** Standard context mapping.
- **Risks/study notes:** Partial set relative to latest UI keys.

### `sources/desktop/sddm/data/translations/ko.ts`
- **Purpose:** Korean localization with broad coverage.
- **Important symbols/config:** Has both `%1` and `%1 (Wayland)` in `QObject`; extensive `TextConstants`.
- **Dependencies/integration:** Good parity with newer source string set.
- **Risks/study notes:** Minor style consistency check (`%1(Wayland)` spacing differs from source formatting).

### `sources/desktop/sddm/data/translations/lt.ts`
- **Purpose:** Lithuanian localization with extended coverage.
- **Important symbols/config:** Includes modern password/status strings and power actions.
- **Dependencies/integration:** Strong mapping coverage.
- **Risks/study notes:** Translation seems complete; verify long warning/status strings fit UI bounds.

### `sources/desktop/sddm/data/translations/lv.ts`
- **Purpose:** Latvian base localization.
- **Important symbols/config:** Unfinished `Press to login` and `%1 (Wayland)`.
- **Dependencies/integration:** Core `TextConstants` present.
- **Risks/study notes:** Incomplete and likely outdated; falls back on source language for unfinished/missing entries.

### `sources/desktop/sddm/data/translations/nb.ts`
- **Purpose:** Norwegian Bokmål localization with extensive coverage.
- **Important symbols/config:** Includes `Unregistered user` and password change round/abort messages.
- **Dependencies/integration:** Close to full modern keyset.
- **Risks/study notes:** Good completeness; minor wording check for “ending av passord” phrasing.

### `sources/desktop/sddm/data/translations/nl.ts`
- **Purpose:** Dutch base localization.
- **Important symbols/config:** Unfinished entries in `PictureBox` and `QObject`.
- **Dependencies/integration:** Core login/session/power keys only.
- **Risks/study notes:** Partial coverage; missing advanced password workflow strings.

### `sources/desktop/sddm/data/translations/nn.ts`
- **Purpose:** Norwegian Nynorsk localization with expanded keyset.
- **Important symbols/config:** Duplicate message blocks for `Enter your username/password` and `Select your user...`.
- **Dependencies/integration:** Duplicate identical source entries in same context can cause maintenance confusion.
- **Risks/study notes:** Clean duplicates and run TS validation; otherwise coverage is broad.

### `sources/desktop/sddm/data/translations/oc.ts`
- **Purpose:** Occitan translation for core greeter strings.
- **Important symbols/config:** Base contexts covered.
- **Dependencies/integration:** Standard TS mapping.
- **Risks/study notes:** Limited to older subset; missing newer auth/password-management entries.

### `sources/desktop/sddm/data/translations/pl.ts`
- **Purpose:** Polish localization with medium-broad coverage.
- **Important symbols/config:** Includes suspend/hibernate; omits some newer password-management entries.
- **Dependencies/integration:** Context mapping intact.
- **Risks/study notes:** “Press to login” translated as hold/press nuance (“Przytrzymaj”) may not match UI interaction.

### `sources/desktop/sddm/data/translations/pt_BR.ts`
- **Purpose:** Brazilian Portuguese base localization.
- **Important symbols/config:** Core login/session/power keys present.
- **Dependencies/integration:** Standard.
- **Risks/study notes:** Missing newer keys and slight agreement issue (“Caps Lock está ligada”) for noun gender.

### `sources/desktop/sddm/data/translations/pt_PT.ts`
- **Purpose:** European Portuguese base localization.
- **Important symbols/config:** Core keys present, no advanced password-change strings.
- **Dependencies/integration:** Standard TS usage.
- **Risks/study notes:** Uses “Senha” (BR-leaning) instead of PT-PT “Palavra-passe”; locale register inconsistency.

### `sources/desktop/sddm/data/translations/ro.ts`
- **Purpose:** Romanian localization with explicit source locations and near-complete keyset.
- **Important symbols/config:** Context includes `SDDM::SessionModel` (not `QObject`) for Wayland label; rich `<location>` metadata.
- **Dependencies/integration:** Strong traceability to QML/C++ files via location tags.
- **Risks/study notes:** Good completeness; ensure context name drift doesn’t break if source switched to `QObject`.

### `sources/desktop/sddm/data/translations/ru.ts`
- **Purpose:** Russian localization with broad modern coverage.
- **Important symbols/config:** Includes password workflow and power states.
- **Dependencies/integration:** Standard TS context mapping.
- **Risks/study notes:** Mostly complete; review punctuation/spacing consistency.

### `sources/desktop/sddm/data/translations/sk.ts`
- **Purpose:** Slovak base localization.
- **Important symbols/config:** Unfinished `Press to login` and `%1 (Wayland)`.
- **Dependencies/integration:** Core keys translated.
- **Risks/study notes:** Missing newer entries; partial localization likely visible in UI.

### `sources/desktop/sddm/data/translations/sr.ts`
- **Purpose:** Serbian (Cyrillic) base localization.
- **Important symbols/config:** Unfinished `PictureBox`/`QObject`; core `TextConstants` translated.
- **Dependencies/integration:** One of multiple Serbian variants.
- **Risks/study notes:** Needs parity sync with variant files and completion of unfinished entries.

### `sources/desktop/sddm/data/translations/sr@ijekavian.ts`
- **Purpose:** Serbian Ijekavian (Cyrillic) variant.
- **Important symbols/config:** Similar to `sr.ts`; unfinished top-level entries remain.
- **Dependencies/integration:** Variant-specific locale key; should track base Serbian updates.
- **Risks/study notes:** Incomplete and likely duplicated maintenance burden across variants.

### `sources/desktop/sddm/data/translations/sr@ijekavianlatin.ts`
- **Purpose:** Serbian Ijekavian Latin variant.
- **Important symbols/config:** Unfinished `Press to login` and `%1 (Wayland)`; core set translated.
- **Dependencies/integration:** Parallel variant to Cyrillic files.
- **Risks/study notes:** Keep glossary and key coverage synchronized with other `sr*` files.

### `sources/desktop/sddm/data/translations/sr@latin.ts`
- **Purpose:** Serbian Latin variant.
- **Important symbols/config:** Same incompleteness pattern in top entries.
- **Dependencies/integration:** Locale variant layering over same source keys.
- **Risks/study notes:** Multi-file drift risk is high; consider shared translation workflow for `sr*`.

### `sources/desktop/sddm/data/translations/sv.ts`
- **Purpose:** Swedish localization with extensive coverage.
- **Important symbols/config:** Includes `<location>` for one message and advanced password-related strings.
- **Dependencies/integration:** Good parity with modern keys.
- **Risks/study notes:** Minor wording issue in `Unregistered user` translation (“Ogiltig användarnamn” grammar).

### `sources/desktop/sddm/data/translations/tr.ts`
- **Purpose:** Turkish base localization.
- **Important symbols/config:** Core strings present; no advanced password workflow keys.
- **Dependencies/integration:** Standard TS mapping.
- **Risks/study notes:** Trailing space in Caps Lock warning translation; otherwise straightforward base coverage.

### `sources/desktop/sddm/data/translations/uk.ts`
- **Purpose:** Ukrainian localization focused only on `TextConstants`.
- **Important symbols/config:** Missing `PictureBox` and `QObject` contexts entirely.
- **Dependencies/integration:** Login button/Wayland suffix may fallback to source language.
- **Risks/study notes:** Incomplete context coverage; likely legacy snapshot.

### `sources/desktop/sddm/data/translations/zh_CN.ts`
- **Purpose:** Simplified Chinese localization with broad modern coverage.
- **Important symbols/config:** Includes `%1` and `%1 (Wayland 会话)` plus full password/power strings.
- **Dependencies/integration:** Strong parity with current keyset.
- **Risks/study notes:** Some long strings are concise paraphrases (e.g., new password round message); verify semantic completeness.

### `sources/desktop/sddm/data/translations/zh_TW.ts`
- **Purpose:** Traditional Chinese localization with broad modern coverage.
- **Important symbols/config:** Includes both `%1` variants and full password/power workflow.
- **Dependencies/integration:** Strong context parity.
- **Risks/study notes:** Good completeness; verify terminology consistency across Taiwan locale conventions.

**Cross-file study notes (group-level):**
- Run a TS completeness audit for `type="unfinished"`, missing contexts, duplicate source keys, and stale source text variants.
- Reconcile manifest/build list vs actual files (`hsb.ts` mismatch risk).
- Prioritize high-impact UI strings: login CTA, Wayland label, password workflows, and power actions.

