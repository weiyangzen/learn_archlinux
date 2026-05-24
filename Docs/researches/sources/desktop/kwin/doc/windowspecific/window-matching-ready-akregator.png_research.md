# Research: sources/desktop/kwin/doc/windowspecific/window-matching-ready-akregator.png

Source group: `group-010936-927e89f94cfb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/doc/windowspecific/window-matching-kopete-chat.png`

**Purpose**
- Screenshot used in the “Kopete Chat Rule” flow after detection/OK, showing back-filled **Window Matching** fields plus manual description entry (`index.docbook:668-679`).

**Important symbols/config**
- Encodes the “chat-only” rule context from prior step where `Window role` is checked (`index.docbook:656-657`).
- Supports restrictive matching strategy for child chat windows before broader Kopete rule.

**Dependencies**
- Consumed by DocBook `<imagedata fileref="window-matching-kopete-chat.png" format="PNG"/>`.
- Depends semantically on previous detect-dialog screenshot (`kopete-chat-info.png`) and later attribute screenshot (`kopete-chat-attribute.png`).

**Integration role**
- One step in a two-rule sequence (“Kopete Chat” + “Kopete”), where chat rule must be ordered first due to rule evaluation (`index.docbook:650-651`, `741-742`).

**Risks**
- UI drift risk: labels/layout can desync from text instructions.
- High semantic risk if screenshot no longer clearly indicates chat-specific matching (role restriction).

**Study notes**
- PNG, RGB, non-interlaced, `713x764`, ~`50K`.
- SHA256: `8c1358c78efee3e4a878fbfee7dc25f7bd32e0e2bd450004577ca88bd1279c97`.

---

## FILE: `sources/desktop/kwin/doc/windowspecific/window-matching-kopete.png`

**Purpose**
- Screenshot for the generic “Kopete Rule” back-filled **Window Matching** step with description (`index.docbook:713-724`).

**Important symbols/config**
- Represents looser criteria: match by primary class name (prior step leaves checkboxes unchecked, `index.docbook:701-702`).
- Complements chat-specific rule by covering non-chat Kopete windows.

**Dependencies**
- Referenced by DocBook `<imagedata ... window-matching-kopete.png ...>`.
- Semantically paired with `kopete-info.png` and `kopete-attribute-2.png`.

**Integration role**
- Second rule in the Kopete pair; correctness depends on ordering behind chat rule (`index.docbook:650-651`, `741-742`).

**Risks**
- If this screenshot appears too similar to chat one, readers may miss why two rules exist.
- Any mismatch in visible class/description fields weakens tutorial reliability.

**Study notes**
- PNG, RGB, non-interlaced, `713x764`, ~`49K`.
- SHA256: `053e0cedfa9657361bfd2787e06f4cf3cc1d52e738770b0f13f68b9a4751a809`.

---

## FILE: `sources/desktop/kwin/doc/windowspecific/window-matching-ready-akregator.png`

**Purpose**
- Screenshot in Akregator example showing post-detect back-fill in **Window Matching** and description input (`index.docbook:599-610`).

**Important symbols/config**
- Encodes “match only by primary class name” pattern (from previous step with checkboxes left unchecked, `index.docbook:587`).
- Marks transition from detection to attribute enabling (`Position`, `Size`, `Desktop` next).

**Dependencies**
- Referenced via `<imagedata fileref="window-matching-ready-akregator.png"...>`.
- Linked to `akgregator-info.png` before and `akregator-attributes.png` after.

**Integration role**
- Core handoff screenshot proving detect-dialog values propagated into rule editor.

**Risks**
- Typo consistency risk already visible nearby (`akgregator-info.png` naming in source text); screenshot/file name mismatches are easy to introduce.
- UI refreshes can invalidate field placement and user click path.

**Study notes**
- PNG, RGB, non-interlaced, `713x764`, ~`48K`.
- SHA256: `9b4b3a89b59031d9082a0915d4170a5de5799aceb1ac8f7fe89f42b9ce4b66d2`.

---

## FILE: `sources/desktop/kwin/doc/windowspecific/window-matching-tbird-compose.png`

**Purpose**
- Thunderbird composer rule screenshot for back-filled **Window Matching** + description (`index.docbook:885-896`).

**Important symbols/config**
- Composer criteria are intentionally restrictive (prior detect step checks `Window role` and `Window type`, `index.docbook:873-874`).
- Supports behavior goal: composer can appear on any desktop, forced focus/top (defined in section intro).

**Dependencies**
- DocBook `<imagedata fileref="window-matching-tbird-compose.png"...>`.
- Depends on `tbird-compose-info.png` and `tbird-compose-attribute.png` narrative continuity.

**Integration role**
- One of three Thunderbird rules (main/compose/reminder) where order is not critical due to restrictive matching (`index.docbook:824`).

**Risks**
- If screenshot does not clearly reflect role/type constraints, the “order not important” claim becomes less trustworthy.
- Legacy Thunderbird UI screenshots may age faster than KWin UI text.

**Study notes**
- PNG, RGB, non-interlaced, `713x764`, ~`49K`.
- SHA256: `172e367e99c5151c6c1757d8fa60e5205a9c75569bb73b8d51304febe2649218`.

---

## FILE: `sources/desktop/kwin/doc/windowspecific/window-matching-tbird-main.png`

**Purpose**
- Thunderbird main-window rule screenshot at back-fill/description step (`index.docbook:842-853`).

**Important symbols/config**
- Semantically tied to prior detect step where `Window role` is checked to isolate main window (`index.docbook:830`).
- Supports goal: pin main Thunderbird window to virtual desktop 1 with fixed size/position.

**Dependencies**
- DocBook `<imagedata fileref="window-matching-tbird-main.png"...>`.
- Connected to `tbird-main-info.png` and `tbird-main-attribute.png`.

**Integration role**
- Baseline rule in the 3-rule Thunderbird scenario; complements compose/reminder rules with distinct match scopes.

**Risks**
- If role indicator is unclear in screenshot chain, readers may accidentally create over-broad rule affecting compose/reminder windows.
- Different resolution (`739x780`) from some sibling images can cause inconsistent rendering/layout in generated docs.

**Study notes**
- PNG, RGB, non-interlaced, `739x780`, ~`53K`.
- SHA256: `0f94d88745f43977b0d0ca1b151621a0408a2bf9e4d08a756118a20d712a33d3`.

