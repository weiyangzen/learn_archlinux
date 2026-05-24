# Research: sources/desktop/kwin/doc/windowspecific/kopete-chat-attribute.png

Source group: `group-010932-28d49bd1b72b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/doc/windowspecific/knotes-info.png`
- **Purpose:** Screenshot used in the “Suppress a Window from showing on Pager” walkthrough, specifically the “Detect Window Properties” step for KNotes.
- **Important symbols/config:** Referenced by `<imagedata fileref="knotes-info.png" format="PNG"/>` in `doc/windowspecific/index.docbook` around line 767. PNG, 542×395, RGB, 21,435 bytes.
- **Dependencies/integration role:** Depends on DocBook image resolution (`fileref`) and packaging/install rules that keep this file beside `index.docbook`; also reused by translated docs under `po/*/docs/.../windowspecific/index.docbook`.
- **Risks:** Stale UI screenshot (KNotes/KWin UI drift), broken fileref on renames, and readability loss on high-DPI scaling.
- **Study notes:** This image belongs to the “matching by primary class name” branch, not role-specific matching.

## FILE: `sources/desktop/kwin/doc/windowspecific/kopete-attribute-2.png`
- **Purpose:** Attribute-settings screenshot for the generic Kopete rule (the second rule in the two-rule Kopete example).
- **Important symbols/config:** Referenced at `index.docbook` line ~730 as `kopete-attribute-2.png`. PNG, 713×764, RGB, 48,108 bytes.
- **Dependencies/integration role:** Tied to the “Enable the following attributes” step in `<sect2 id="kopete-rule">`; consumed by DocBook and localized copies.
- **Risks:** Rule semantics in text may stay valid while checkbox layout in screenshot changes; potential mismatch between image and prose.
- **Study notes:** This image is conceptually paired with `kopete-info.png` and should remain consistent with that rule path.

## FILE: `sources/desktop/kwin/doc/windowspecific/kopete-chat-attribute.png`
- **Purpose:** Attribute-settings screenshot for the stricter “Kopete Chat” rule (chat window role case).
- **Important symbols/config:** Referenced at `index.docbook` line ~685. PNG, 713×764, RGB, 49,175 bytes.
- **Dependencies/integration role:** Supports `<sect2 id="kopete-chat-rule">` after role-based matching selection.
- **Risks:** If role logic or UI labels change, this screenshot can contradict text and confuse rule precedence behavior.
- **Study notes:** Should stay synchronized with the note that chat rule is more restrictive and evaluated before generic Kopete rule.

## FILE: `sources/desktop/kwin/doc/windowspecific/kopete-chat-info.png`
- **Purpose:** “Detect Window Properties” screenshot for selecting a Kopete chat window and enabling **Window role** matching.
- **Important symbols/config:** Referenced at `index.docbook` line ~661. PNG, 532×393, RGB, 30,206 bytes.
- **Dependencies/integration role:** Anchors the first step of `<sect2 id="kopete-chat-rule">`.
- **Risks:** UI text/role field naming drift can invalidate tutorial precision.
- **Study notes:** This image is the key visual for why two rules are needed (chat vs non-chat).

## FILE: `sources/desktop/kwin/doc/windowspecific/kopete-info.png`
- **Purpose:** “Detect Window Properties” screenshot for generic Kopete matching (primary class only, no extra checkboxes).
- **Important symbols/config:** Referenced at `index.docbook` line ~706. PNG, 532×393, RGB, 29,123 bytes.
- **Dependencies/integration role:** Used in `<sect2 id="kopete-rule">` and complements `kopete-attribute-2.png`.
- **Risks:** If “class-only” UX changes, this screenshot can mislead about required fields.
- **Study notes:** This one intentionally contrasts with `kopete-chat-info.png` (role-restricted vs class-only).

## FILE: `sources/desktop/kwin/doc/windowspecific/kwin-detect-window.png`
- **Purpose:** Generic screenshot for the “Detect Window Properties” feature explanation.
- **Important symbols/config:** Referenced in `<sect1 id="detect-window-properties">` at `index.docbook` line ~210. PNG, 534×401, RGB, 27,744 bytes.
- **Dependencies/integration role:** Foundational visual for multiple downstream tutorials in the same chapter.
- **Risks:** High impact if stale/broken, because many later steps assume this UX.
- **Study notes:** Treat as core UI baseline image; update first when KWin rules dialog changes.

## FILE: `sources/desktop/kwin/doc/windowspecific/kwin-kopete-rules.png`
- **Purpose:** Screenshot of final KWin rule list showing ordering (chat rule before generic Kopete rule).
- **Important symbols/config:** Referenced at `index.docbook` line ~746 in `<sect2 id="kopete-kwin-rule-list">`. PNG, 798×683, RGB, 46,445 bytes.
- **Dependencies/integration role:** Validates rule-evaluation ordering explained in prose.
- **Risks:** Ordering semantics are subtle; if screenshot ordering differs from text, readers can build incorrect rules.
- **Study notes:** This image is the “result state” checkpoint for the two-rule Kopete scenario.

