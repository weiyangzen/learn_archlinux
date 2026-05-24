# Research: sources/desktop/gtk/gtk/icons/gesture-two-finger-swipe-right-symbolic.svg

Source group: `group-010594-c170dd00ce01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gtk/icons/application-x-executable-symbolic.svg`
- **Purpose:** Symbolic icon for executable/shared-library style artifact.
- **Key symbols/config:** Diamond border (`path0`) plus partial gear strokes (`path2`), `gpa:state-names="outline empty"`, foreground-driven stroke.
- **Dependencies:** GTK symbolic icon recoloring (`gpa:stroke="foreground"`), Grappa state metadata.
- **Integration role:** Used by icon-name lookup in GTK theme.
- **Risks/study notes:** Composite geometry is dense; editing by hand is error-prone.

### `sources/desktop/gtk/gtk/icons/audio-volume-high-symbolic.svg`
- **Purpose:** High-volume speaker icon with two waves.
- **Key symbols/config:** `outline`/`fill` speaker paths, `wave1` + `wave2`, states `outline state1`, automatic animation transitions.
- **Dependencies:** Grappa state/animation attributes.
- **Integration role:** Volume UI/status icon (high level).
- **Risks/study notes:** Hidden `outline` path + state toggling can confuse static SVG tooling.

### `sources/desktop/gtk/gtk/icons/audio-volume-low-symbolic.svg`
- **Purpose:** Low-volume icon (speaker + one wave).
- **Key symbols/config:** `fill`, single `wave1`, hidden `outline`; states `outline state1`.
- **Dependencies:** GTK symbolic foreground color and Grappa states.
- **Integration role:** Volume indicator for low level.
- **Risks/study notes:** Similar structure to high/medium; keep consistency when modifying set.

### `sources/desktop/gtk/gtk/icons/audio-volume-medium-symbolic.svg`
- **Purpose:** Medium-volume icon (speaker + emphasized first wave, faint second wave).
- **Key symbols/config:** `wave1`/`wave2` with fade durations (500ms/1000ms), `wave2` stroke-opacity `0.2`.
- **Dependencies:** Grappa transition metadata.
- **Integration role:** Intermediate volume state.
- **Risks/study notes:** Animation timings differ from `audio-volume-high`; intentional but easy to accidentally normalize away.

### `sources/desktop/gtk/gtk/icons/audio-volume-muted-symbolic.svg`
- **Purpose:** Muted speaker icon.
- **Key symbols/config:** Hidden speaker stroke, visible `x` cross plus speaker `fill`; `outline state1`.
- **Dependencies:** Foreground recolor + state switching.
- **Integration role:** Mute status.
- **Risks/study notes:** Hidden stroke implies alternate rendering mode; verify in runtime state selection.

### `sources/desktop/gtk/gtk/icons/bookmark-new-symbolic.svg`
- **Purpose:** “New bookmark” action icon.
- **Key symbols/config:** Bookmark outline plus plus-sign in same path; state `outline`.
- **Dependencies:** Symbolic stroke recoloring.
- **Integration role:** Bookmark creation command in UI.
- **Risks/study notes:** Single path mixes two semantic elements; partial edits can break visual balance.

### `sources/desktop/gtk/gtk/icons/caps-lock-symbolic.svg`
- **Purpose:** Caps Lock indicator icon.
- **Key symbols/config:** Up-arrow/lock-body path + bottom baseline path.
- **Dependencies:** Foreground symbolic stroke.
- **Integration role:** Keyboard/caps state surfaces.
- **Risks/study notes:** Minimal geometry; alignment changes are noticeable at 16px.

### `sources/desktop/gtk/gtk/icons/changes-allow-symbolic.svg`
- **Purpose:** Unlocked/changes-allowed icon.
- **Key symbols/config:** Open lock shackle + body in one path; `gpa:stroke-width` range.
- **Dependencies:** Grappa stroke scaling metadata.
- **Integration role:** Permissions/editability UI affordance.
- **Risks/study notes:** Uses `stroke="url(#gpa:foreground) rgb(...)"` pattern; ensure parser compatibility.

### `sources/desktop/gtk/gtk/icons/changes-prevent-symbolic.svg`
- **Purpose:** Locked/changes-prevent icon.
- **Key symbols/config:** Separate shackle (`path0`) and body (`path1`), outline state.
- **Dependencies:** Symbolic recolor.
- **Integration role:** Read-only/locked status.
- **Risks/study notes:** Paired with `changes-allow`; keep stroke proportions consistent.

### `sources/desktop/gtk/gtk/icons/color-select-symbolic.svg`
- **Purpose:** Color picker (pipette) icon.
- **Key symbols/config:** `path0` pipette stem, `outline` body, hidden `fill`; states `outline filled`.
- **Dependencies:** Grappa multi-state rendering.
- **Integration role:** Color selection tools.
- **Risks/study notes:** Multiple paths share similar geometry; edits should preserve both outline/filled parity.

### `sources/desktop/gtk/gtk/icons/dialog-error-symbolic.svg`
- **Purpose:** Error dialog symbol (circle + horizontal bar).
- **Key symbols/config:** Filled variant (`path0`) and hidden outline paths; states `outline filled empty`.
- **Dependencies:** State switching between filled/outline icon styles.
- **Integration role:** Error messaging.
- **Risks/study notes:** Hidden outline elements suggest runtime style choice; test both modes.

### `sources/desktop/gtk/gtk/icons/dialog-information-symbolic.svg`
- **Purpose:** Information dialog/category icon (lightbulb form).
- **Key symbols/config:** Single outline path with bulb silhouette and base.
- **Dependencies:** Foreground stroke.
- **Integration role:** Info dialogs and related category mapping.
- **Risks/study notes:** Same geometry appears elsewhere (`emoji-objects-symbolic`); intentional aliasing.

### `sources/desktop/gtk/gtk/icons/dialog-password-symbolic.svg`
- **Purpose:** Password/key dialog icon.
- **Key symbols/config:** `key` main contour, `hole` detail stroke; states `outline state6`.
- **Dependencies:** Grappa state metadata and symbolic recolor.
- **Integration role:** Password/auth prompts.
- **Risks/study notes:** Long path geometry; fragile to manual point edits.

### `sources/desktop/gtk/gtk/icons/dialog-question-symbolic.svg`
- **Purpose:** Question/prompt dialog icon.
- **Key symbols/config:** Diamond border + question-mark strokes.
- **Dependencies:** Foreground stroke themeing.
- **Integration role:** Prompt/confirmation dialogs.
- **Risks/study notes:** Border shape differs from circular warning/error family; keep intentional distinction.

### `sources/desktop/gtk/gtk/icons/dialog-warning-symbolic.svg`
- **Purpose:** Warning dialog icon.
- **Key symbols/config:** Triangle outline + exclamation stroke/dot.
- **Dependencies:** Symbolic foreground stroke.
- **Integration role:** Warning-level messages.
- **Risks/study notes:** Metadata typos (`wanrning`, `explamation`) indicate non-functional but noisy taxonomy.

### `sources/desktop/gtk/gtk/icons/display-brightness-symbolic.svg`
- **Purpose:** Brightness/sun icon.
- **Key symbols/config:** Rays path + circular center path.
- **Dependencies:** Symbolic stroke; no animation.
- **Integration role:** Display brightness controls.
- **Risks/study notes:** Mixed stroke widths (2 and 1.88168); preserve for optical balance.

### `sources/desktop/gtk/gtk/icons/document-open-recent-symbolic.svg`
- **Purpose:** Recent documents/history icon.
- **Key symbols/config:** Circle border + clock hand details.
- **Dependencies:** Foreground stroke scaling metadata.
- **Integration role:** “Open Recent” actions.
- **Risks/study notes:** Shared geometry with `emoji-recent-symbolic`; maintain both in sync if intended alias.

### `sources/desktop/gtk/gtk/icons/document-open-symbolic.svg`
- **Purpose:** Open document/folder icon.
- **Key symbols/config:** Single complex folder-open contour.
- **Dependencies:** Symbolic stroke coloring.
- **Integration role:** File open action.
- **Risks/study notes:** One-path composition couples body/lid/action accent.

### `sources/desktop/gtk/gtk/icons/document-save-as-symbolic.svg`
- **Purpose:** Save-as icon.
- **Key symbols/config:** Download-arrow baseline + three top dots (different from save).
- **Dependencies:** Foreground stroke.
- **Integration role:** Save As command.
- **Risks/study notes:** Semantic differentiation from `document-save` relies on subtle top markers.

### `sources/desktop/gtk/gtk/icons/document-save-symbolic.svg`
- **Purpose:** Save/download icon.
- **Key symbols/config:** Arrow-to-baseline glyph.
- **Dependencies:** Symbolic foreground stroke.
- **Integration role:** Save action across apps.
- **Risks/study notes:** Also reused by `folder-download-symbolic`; alias consistency is important.

### `sources/desktop/gtk/gtk/icons/drive-harddisk-symbolic.svg`
- **Purpose:** Hard disk/storage device icon.
- **Key symbols/config:** Outer chassis (`border`), platter/head (`head`), front edge (`edge`).
- **Dependencies:** Symbolic stroke and width scaling.
- **Integration role:** Storage device representation.
- **Risks/study notes:** Multi-stroke-width layering can blur at tiny rasterization if modified.

### `sources/desktop/gtk/gtk/icons/edit-clear-all-symbolic.svg`
- **Purpose:** Clear all items/content icon.
- **Key symbols/config:** Container/list box + crossed mark.
- **Dependencies:** Foreground stroke scaling.
- **Integration role:** Bulk-clear actions.
- **Risks/study notes:** Dense action metaphor; verify recognizability at 16px.

### `sources/desktop/gtk/gtk/icons/edit-clear-symbolic-rtl.svg`
- **Purpose:** RTL variant of clear-entry icon.
- **Key symbols/config:** Backspace-like shape mirrored for RTL; internal X mark.
- **Dependencies:** Direction-specific icon selection.
- **Integration role:** Text entry clear button in RTL locales.
- **Risks/study notes:** Must stay mirrored counterpart of LTR version to avoid locale UX regressions.

### `sources/desktop/gtk/gtk/icons/edit-clear-symbolic.svg`
- **Purpose:** LTR clear-entry icon.
- **Key symbols/config:** Backspace-like outline with internal X.
- **Dependencies:** Foreground stroke with min/max width metadata.
- **Integration role:** Entry clear affordance.
- **Risks/study notes:** Keep symmetry with RTL file.

### `sources/desktop/gtk/gtk/icons/edit-copy-symbolic.svg`
- **Purpose:** Copy action icon.
- **Key symbols/config:** Two overlapping rounded rectangles.
- **Dependencies:** Symbolic stroke coloring.
- **Integration role:** Clipboard copy action.
- **Risks/study notes:** Geometry implies layering depth; avoid flattening into identical rectangles.

### `sources/desktop/gtk/gtk/icons/edit-cut-symbolic.svg`
- **Purpose:** Cut action icon.
- **Key symbols/config:** Scissors-like circles/blades and crossing lines.
- **Dependencies:** Foreground stroke.
- **Integration role:** Clipboard cut action.
- **Risks/study notes:** Path includes long diagonals; aliasing can appear at small sizes.

### `sources/desktop/gtk/gtk/icons/edit-delete-symbolic.svg`
- **Purpose:** Delete/remove icon.
- **Key symbols/config:** Circle border + X cross.
- **Dependencies:** Symbolic stroke scaling.
- **Integration role:** Destructive actions.
- **Risks/study notes:** Similar to `emblem-important` circle family; relies on inner mark to distinguish.

### `sources/desktop/gtk/gtk/icons/edit-find-symbolic.svg`
- **Purpose:** Find/search icon.
- **Key symbols/config:** Magnifier ring + handle.
- **Dependencies:** Foreground stroke.
- **Integration role:** Search command icon.
- **Risks/study notes:** Duplicated as `system-search-symbolic` and `folder-saved-search-symbolic`.

### `sources/desktop/gtk/gtk/icons/edit-paste-symbolic.svg`
- **Purpose:** Paste action icon (clipboard).
- **Key symbols/config:** `thick` clipboard body + `thin` clip detail.
- **Dependencies:** Symbolic stroke widths (2 + 1).
- **Integration role:** Clipboard paste action.
- **Risks/study notes:** Two-level detail may disappear in low-DPI rasterization if altered.

### `sources/desktop/gtk/gtk/icons/edit-select-all-symbolic.svg`
- **Purpose:** Select-all icon.
- **Key symbols/config:** Dashed/handles-like outer selection and inner boxes.
- **Dependencies:** Foreground stroke scaling.
- **Integration role:** Bulk selection command.
- **Risks/study notes:** Very detailed for 16px; high risk of clutter on theme transformations.

### `sources/desktop/gtk/gtk/icons/emblem-important-symbolic.svg`
- **Purpose:** Important/attention emblem.
- **Key symbols/config:** Circle + exclamation stroke/dot.
- **Dependencies:** Symbolic stroke coloring.
- **Integration role:** Overlay emblem or warning emphasis.
- **Risks/study notes:** Metadata misspellings are harmless but noisy.

### `sources/desktop/gtk/gtk/icons/emblem-system-symbolic.svg`
- **Purpose:** System emblem (gear + dot).
- **Key symbols/config:** Complex gear path and lower-left circular marker.
- **Dependencies:** Symbolic stroke with width scaling.
- **Integration role:** System/run/config contexts.
- **Risks/study notes:** Same geometry as `system-run-symbolic`; avoid divergent edits.

### `sources/desktop/gtk/gtk/icons/emoji-activities-symbolic.svg`
- **Purpose:** Emoji category: activities.
- **Key symbols/config:** Circle boundary + curved seam lines (tennis-ball motif).
- **Dependencies:** Foreground stroke with thin detail paths.
- **Integration role:** Emoji picker category tab.
- **Risks/study notes:** Thin seam strokes (`1`) are sensitive to scaling artifacts.

### `sources/desktop/gtk/gtk/icons/emoji-body-symbolic.svg`
- **Purpose:** Emoji category: body/hand.
- **Key symbols/config:** Thumbs-up-like contour single path.
- **Dependencies:** Symbolic stroke.
- **Integration role:** Emoji picker tab.
- **Risks/study notes:** Complex contour; semantic legibility depends on precise curves.

### `sources/desktop/gtk/gtk/icons/emoji-flags-symbolic.svg`
- **Purpose:** Emoji category: flags.
- **Key symbols/config:** Flag cloth path + pole/base path.
- **Dependencies:** Foreground stroke.
- **Integration role:** Emoji picker category.
- **Risks/study notes:** Two-path split helps editing; preserve pole stroke alignment.

### `sources/desktop/gtk/gtk/icons/emoji-food-symbolic.svg`
- **Purpose:** Emoji category: food (fork/knife).
- **Key symbols/config:** Single long path encoding utensils.
- **Dependencies:** Symbolic stroke scaling.
- **Integration role:** Emoji category tab.
- **Risks/study notes:** Dense combined path is hard to tweak incrementally.

### `sources/desktop/gtk/gtk/icons/emoji-nature-symbolic.svg`
- **Purpose:** Emoji category: nature (leaf).
- **Key symbols/config:** `leaf` outline + `veins` thin detail.
- **Dependencies:** Foreground stroke with min/max widths.
- **Integration role:** Emoji category tab; also power-saver semantics per metadata.
- **Risks/study notes:** Fine vein details can vanish at small render sizes.

### `sources/desktop/gtk/gtk/icons/emoji-objects-symbolic.svg`
- **Purpose:** Emoji category: objects.
- **Key symbols/config:** Lightbulb path (same as dialog-information icon).
- **Dependencies:** Symbolic stroke.
- **Integration role:** Emoji picker category.
- **Risks/study notes:** Intentional duplication; changes should likely propagate to `dialog-information-symbolic`.

### `sources/desktop/gtk/gtk/icons/emoji-people-symbolic.svg`
- **Purpose:** Emoji category: people/smile.
- **Key symbols/config:** Face circle, eye dots, smile arc.
- **Dependencies:** Foreground stroke.
- **Integration role:** Emoji category tab.
- **Risks/study notes:** Also duplicated as `face-smile-symbolic`.

### `sources/desktop/gtk/gtk/icons/emoji-recent-symbolic.svg`
- **Purpose:** Emoji picker “recent” category.
- **Key symbols/config:** Clock circle + hands.
- **Dependencies:** Symbolic stroke with scaled detail.
- **Integration role:** Recent-emoji tab.
- **Risks/study notes:** Same geometry as `document-open-recent-symbolic`.

### `sources/desktop/gtk/gtk/icons/emoji-symbols-symbolic.svg`
- **Purpose:** Emoji category: symbols.
- **Key symbols/config:** Circle, triangle, square-like trio.
- **Dependencies:** Foreground stroke.
- **Integration role:** Emoji picker category.
- **Risks/study notes:** Multi-shape icon depends on spacing for readability.

### `sources/desktop/gtk/gtk/icons/emoji-travel-symbolic.svg`
- **Purpose:** Emoji category: travel (car).
- **Key symbols/config:** Car body + wheels in one path.
- **Dependencies:** Foreground stroke.
- **Integration role:** Emoji category tab.
- **Risks/study notes:** `stroke-linecap="butt"` differs from many icons; visual consistency should be deliberate.

### `sources/desktop/gtk/gtk/icons/face-smile-big-symbolic.svg`
- **Purpose:** Big-smile face icon.
- **Key symbols/config:** Face circle, eyes, wide closed-mouth smile area.
- **Dependencies:** Symbolic stroke.
- **Integration role:** Emoticon/face representation.
- **Risks/study notes:** Subtle difference from `face-smile-symbolic`; keep semantic distinction.

### `sources/desktop/gtk/gtk/icons/face-smile-symbolic.svg`
- **Purpose:** Smile face icon.
- **Key symbols/config:** Circle, eyes, arc smile.
- **Dependencies:** Foreground stroke.
- **Integration role:** Generic happy face/emote.
- **Risks/study notes:** Shares geometry with `emoji-people-symbolic`.

### `sources/desktop/gtk/gtk/icons/find-location-symbolic.svg`
- **Purpose:** Target/geolocation icon.
- **Key symbols/config:** Concentric ring/crosshair lines and central dot.
- **Dependencies:** Symbolic stroke.
- **Integration role:** Location services/UI.
- **Risks/study notes:** Thin center details can be lost with heavy stroke scaling.

### `sources/desktop/gtk/gtk/icons/folder-documents-symbolic.svg`
- **Purpose:** Documents folder icon (page-like form).
- **Key symbols/config:** Document outline with folded corner indicator.
- **Dependencies:** Foreground stroke.
- **Integration role:** User “Documents” special folder icon.
- **Risks/study notes:** Mirrors `text-x-generic` envelope style; maintain thematic consistency.

### `sources/desktop/gtk/gtk/icons/folder-download-symbolic.svg`
- **Purpose:** Download folder/action icon.
- **Key symbols/config:** Arrow-to-baseline glyph; identical to document-save icon.
- **Dependencies:** Symbolic stroke.
- **Integration role:** Download destination/action.
- **Risks/study notes:** Intentional reuse; avoid accidental divergence from `document-save-symbolic`.

### `sources/desktop/gtk/gtk/icons/folder-music-symbolic.svg`
- **Purpose:** Music folder icon.
- **Key symbols/config:** Dual note circles with stem and folder-like frame.
- **Dependencies:** Foreground stroke.
- **Integration role:** User “Music” special folder.
- **Risks/study notes:** Many curved segments; numeric precision affects symmetry.

### `sources/desktop/gtk/gtk/icons/folder-new-symbolic.svg`
- **Purpose:** New folder action icon.
- **Key symbols/config:** Folder contour plus plus sign.
- **Dependencies:** Symbolic stroke scaling.
- **Integration role:** Create-directory UI.
- **Risks/study notes:** Plus sign overlaps folder bounds; spacing critical at 16px.

### `sources/desktop/gtk/gtk/icons/folder-pictures-symbolic.svg`
- **Purpose:** Pictures/photos icon.
- **Key symbols/config:** Rounded frame (`rounded`) + photo details (`hills`), states include `state3`.
- **Dependencies:** Grappa multi-state metadata.
- **Integration role:** Pictures/media representation.
- **Risks/study notes:** State `state3` is non-obvious; confirm runtime usage before refactoring.

### `sources/desktop/gtk/gtk/icons/folder-publicshare-symbolic.svg`
- **Purpose:** Public/share folder icon.
- **Key symbols/config:** Three connected nodes (share graph).
- **Dependencies:** Symbolic stroke.
- **Integration role:** Sharing settings and shared-folder UI.
- **Risks/study notes:** Connection line endpoints need exact alignment with node circles.

### `sources/desktop/gtk/gtk/icons/folder-remote-symbolic.svg`
- **Purpose:** Remote/network folder icon.
- **Key symbols/config:** Folder shape + terminal/network markers and status dot.
- **Dependencies:** Symbolic stroke with multiple cap styles.
- **Integration role:** Remote mount or network resource visualization.
- **Risks/study notes:** Many small paths; easy to break visual hierarchy.

### `sources/desktop/gtk/gtk/icons/folder-saved-search-symbolic.svg`
- **Purpose:** Saved search folder icon (magnifier).
- **Key symbols/config:** Magnifying-glass path (same as system-search/edit-find).
- **Dependencies:** Symbolic stroke.
- **Integration role:** Smart folder / saved query.
- **Risks/study notes:** Duplicate asset; sync with other search icons.

### `sources/desktop/gtk/gtk/icons/folder-symbolic.svg`
- **Purpose:** Generic folder icon.
- **Key symbols/config:** Folder body + top seam highlight path.
- **Dependencies:** Foreground stroke.
- **Integration role:** Base folder representation across file UIs.
- **Risks/study notes:** Canonical shape used by several aliases (`user-desktop-symbolic`).

### `sources/desktop/gtk/gtk/icons/folder-templates-symbolic.svg`
- **Purpose:** Templates folder/document icon.
- **Key symbols/config:** Upper doc-like frame + lower continuation with reduced opacity.
- **Dependencies:** Symbolic stroke; subtle opacity layering.
- **Integration role:** User Templates folder.
- **Risks/study notes:** Low-opacity `path2` can disappear on low-contrast themes.

### `sources/desktop/gtk/gtk/icons/folder-videos-symbolic.svg`
- **Purpose:** Videos/media folder icon.
- **Key symbols/config:** Play-triangle wedge + rounded rectangular frame.
- **Dependencies:** Foreground stroke scaling.
- **Integration role:** User Videos folder.
- **Risks/study notes:** Metadata has typo (`camsera-video`); non-functional but noisy taxonomy.

### `sources/desktop/gtk/gtk/icons/function-linear-symbolic.svg`
- **Purpose:** Linear function/relationship icon.
- **Key symbols/config:** Two endpoint circles connected by diagonal line.
- **Dependencies:** Symbolic stroke.
- **Integration role:** Graph/function controls.
- **Risks/study notes:** Endpoint and line thickness should remain harmonized.

### `sources/desktop/gtk/gtk/icons/gesture-pinch-symbolic.svg`
- **Purpose:** Gesture tutorial/help icon for pinch.
- **Key symbols/config:** 64x64 filled path illustration (not typical 16x16 outline style).
- **Dependencies:** Uses `url(#gpa:foreground)` fill but no Grappa metadata block.
- **Integration role:** Gesture onboarding/documentation assets.
- **Risks/study notes:** Style/size differs from symbolic set; requires separate handling pipeline.

### `sources/desktop/gtk/gtk/icons/gesture-rotate-anticlockwise-symbolic.svg`
- **Purpose:** Gesture illustration for counterclockwise rotation.
- **Key symbols/config:** Multiple filled 64x64 paths (hand + rotation indicators + arrow).
- **Dependencies:** Foreground fill reference, no explicit state metadata.
- **Integration role:** Gesture documentation/UI hints.
- **Risks/study notes:** Complex multi-path filled artwork; not interchangeable with line icons.

### `sources/desktop/gtk/gtk/icons/gesture-rotate-clockwise-symbolic.svg`
- **Purpose:** Gesture illustration for clockwise rotation.
- **Key symbols/config:** 64x64 filled hand/rotation paths.
- **Dependencies:** Foreground fill reference.
- **Integration role:** Gesture help assets.
- **Risks/study notes:** Very large, intricate paths; fragile manual edits.

### `sources/desktop/gtk/gtk/icons/gesture-stretch-symbolic.svg`
- **Purpose:** Gesture illustration for stretch/zoom-out.
- **Key symbols/config:** Single complex filled 64x64 path.
- **Dependencies:** Foreground fill URL.
- **Integration role:** Touch gesture education.
- **Risks/study notes:** Non-stateful asset; keep separate from grappa-animated icons.

### `sources/desktop/gtk/gtk/icons/gesture-swipe-left-symbolic.svg`
- **Purpose:** Gesture illustration for one-finger swipe left.
- **Key symbols/config:** 64x64 filled path with arrow and hand/device.
- **Dependencies:** Foreground fill reference.
- **Integration role:** Gesture instructions.
- **Risks/study notes:** Semantic direction must match locale expectations.

### `sources/desktop/gtk/gtk/icons/gesture-swipe-right-symbolic.svg`
- **Purpose:** Gesture illustration for one-finger swipe right.
- **Key symbols/config:** Mirrored counterpart of swipe-left path.
- **Dependencies:** Foreground fill URL.
- **Integration role:** Gesture hints/tutorial.
- **Risks/study notes:** Keep pair (`left`/`right`) consistent.

### `sources/desktop/gtk/gtk/icons/gesture-two-finger-swipe-left-symbolic.svg`
- **Purpose:** Two-finger swipe-left gesture illustration.
- **Key symbols/config:** Complex 64x64 filled path with dual-finger semantics.
- **Dependencies:** Foreground fill URL.
- **Integration role:** Advanced gesture help.
- **Risks/study notes:** Highly detailed; errors are hard to detect without rendering.

### `sources/desktop/gtk/gtk/icons/gesture-two-finger-swipe-right-symbolic.svg`
- **Purpose:** Two-finger swipe-right gesture illustration.
- **Key symbols/config:** Right-direction variant of two-finger swipe.
- **Dependencies:** Foreground fill URL.
- **Integration role:** Gesture onboarding.
- **Risks/study notes:** Contains suspicious stray coordinate text (`180 -470.148`), indicating potential path artifact worth validation.

### `sources/desktop/gtk/gtk/icons/go-down-symbolic.svg`
- **Purpose:** Down arrow navigation icon.
- **Key symbols/config:** Single chevron path.
- **Dependencies:** Foreground stroke.
- **Integration role:** Generic navigation controls.
- **Risks/study notes:** Must remain visually matched with up/next/previous family.

### `sources/desktop/gtk/gtk/icons/go-next-symbolic-rtl.svg`
- **Purpose:** RTL “next” icon (left-pointing).
- **Key symbols/config:** Chevron path pointing left.
- **Dependencies:** RTL icon name mapping.
- **Integration role:** Locale-aware directional navigation.
- **Risks/study notes:** Directionality correctness is critical for RTL UX.

### `sources/desktop/gtk/gtk/icons/go-next-symbolic.svg`
- **Purpose:** LTR “next” icon (right-pointing).
- **Key symbols/config:** Chevron path pointing right.
- **Dependencies:** Foreground stroke.
- **Integration role:** Forward navigation.
- **Risks/study notes:** Paired with RTL counterpart.

### `sources/desktop/gtk/gtk/icons/go-previous-symbolic-rtl.svg`
- **Purpose:** RTL “previous” icon (right-pointing).
- **Key symbols/config:** Chevron path.
- **Dependencies:** Direction-aware lookup.
- **Integration role:** Back navigation in RTL.
- **Risks/study notes:** Intentionally mirrors LTR `go-previous`.

### `sources/desktop/gtk/gtk/icons/go-previous-symbolic.svg`
- **Purpose:** LTR “previous” icon (left-pointing).
- **Key symbols/config:** Chevron path.
- **Dependencies:** Foreground stroke.
- **Integration role:** Back navigation.
- **Risks/study notes:** Keep visual weight same as `go-next`.

### `sources/desktop/gtk/gtk/icons/go-up-symbolic.svg`
- **Purpose:** Up arrow icon.
- **Key symbols/config:** Single upward chevron.
- **Dependencies:** Foreground stroke.
- **Integration role:** Navigation/expand controls.
- **Risks/study notes:** Should match down arrow style exactly except orientation.

### `sources/desktop/gtk/gtk/icons/hicolor.index.theme`
- **Purpose:** Defines fallback `hicolor` icon theme structure and directory metadata.
- **Key symbols/config:** `[Icon Theme]` with massive `Directories=` list; per-directory sections include `Size`, `Scale`, `Context`, `Type` (`Threshold`/`Scalable`), plus `symbolic/apps`.
- **Dependencies:** Freedesktop Icon Theme spec and GTK icon loader behavior.
- **Integration role:** Core index used for icon discovery/fallback across resolutions/contexts.
- **Risks/study notes:** Extremely long manual list is drift-prone; ordering/typos can silently break lookup for specific sizes/contexts.

### `sources/desktop/gtk/gtk/icons/info-outline-symbolic.svg`
- **Purpose:** Outline information icon.
- **Key symbols/config:** Circle + “i” mark in one path.
- **Dependencies:** Symbolic stroke scaling.
- **Integration role:** About/help/details UI.
- **Risks/study notes:** Similar to generic info glyphs; ensure consistent with dialog/info metaphors.

### `sources/desktop/gtk/gtk/icons/insert-image-symbolic.svg`
- **Purpose:** Insert image action icon.
- **Key symbols/config:** Frame rectangle, mountain line detail, and downward insertion marker.
- **Dependencies:** Foreground stroke widths.
- **Integration role:** Content insertion tools.
- **Risks/study notes:** Three-path composition with mixed widths; keep detail legible at 16px.

### `sources/desktop/gtk/gtk/icons/insert-object-symbolic.svg`
- **Purpose:** Insert object action icon.
- **Key symbols/config:** 3D box-like shape + top edge detail + insertion marker.
- **Dependencies:** Symbolic stroke scaling.
- **Integration role:** Object/embed insertion commands.
- **Risks/study notes:** Similar interaction metaphor to `insert-image`; maintain consistent arrow language.

### `sources/desktop/gtk/gtk/icons/list-add-symbolic.svg`
- **Purpose:** Add item icon.
- **Key symbols/config:** Plus sign path.
- **Dependencies:** Foreground stroke.
- **Integration role:** List/item creation actions.
- **Risks/study notes:** Shared with `value-increase`; semantic choice depends on context.

### `sources/desktop/gtk/gtk/icons/list-remove-all-symbolic.svg`
- **Purpose:** Remove-all/clear-list icon.
- **Key symbols/config:** Box/list area plus multiple horizontal removal lines.
- **Dependencies:** Symbolic stroke.
- **Integration role:** Bulk list removal.
- **Risks/study notes:** Dense line work can appear busy.

### `sources/desktop/gtk/gtk/icons/list-remove-symbolic.svg`
- **Purpose:** Remove item icon.
- **Key symbols/config:** Minus sign path.
- **Dependencies:** Foreground stroke.
- **Integration role:** Item deletion/removal.
- **Risks/study notes:** Also semantically overlaps `value-decrease`.

### `sources/desktop/gtk/gtk/icons/media-eject-symbolic.svg`
- **Purpose:** Eject media icon with optional filled/outline styling.
- **Key symbols/config:** Same geometry as hidden outline (`path0`) and filled (`path1`), states `outline filled state2`.
- **Dependencies:** Grappa transitions (`fade 200ms`) and state selection.
- **Integration role:** Optical media/device eject controls.
- **Risks/study notes:** Visibility/state interplay can fail in non-Grappa renderers.

### `sources/desktop/gtk/gtk/icons/media-playback-pause-symbolic.svg`
- **Purpose:** Pause playback icon.
- **Key symbols/config:** Filled bars + hidden outline equivalent, states `outline filled`.
- **Dependencies:** Grappa state fade transitions.
- **Integration role:** Media control UI.
- **Risks/study notes:** Outline version hidden by default; verify state-driven theming.

### `sources/desktop/gtk/gtk/icons/media-playback-start-symbolic.svg`
- **Purpose:** Play/start playback icon.
- **Key symbols/config:** Triangle path in filled and outline states with fade transition.
- **Dependencies:** Grappa state management.
- **Integration role:** Media play action.
- **Risks/study notes:** Outline hidden by default; ensure consumers request expected state.

### `sources/desktop/gtk/gtk/icons/media-playback-stop-symbolic.svg`
- **Purpose:** Stop playback icon.
- **Key symbols/config:** Rounded square in filled/outline state variants.
- **Dependencies:** Grappa fade transitions.
- **Integration role:** Media stop control.
- **Risks/study notes:** Square corner radius subtle; avoid accidental hard-corner regressions.

### `sources/desktop/gtk/gtk/icons/media-playlist-repeat-symbolic.svg`
- **Purpose:** Repeat playlist icon.
- **Key symbols/config:** Two directional loop arrows with horizontal segments.
- **Dependencies:** Foreground stroke.
- **Integration role:** Playback mode toggles.
- **Risks/study notes:** Multi-path arrowheads must preserve direction clarity.

### `sources/desktop/gtk/gtk/icons/media-record-symbolic.svg`
- **Purpose:** Record icon with outline/filled/error-color variants.
- **Key symbols/config:** `outline`, hidden `filled`, hidden `color` (`gpa:fill="error"`), states `outline filled color`.
- **Dependencies:** Grappa state + semantic color token (`error`).
- **Integration role:** Record status/control with possible active-red rendering.
- **Risks/study notes:** Color state depends on theme token support; fallback behavior should be tested.

### `sources/desktop/gtk/gtk/icons/network-server-symbolic.svg`
- **Purpose:** Network server icon.
- **Key symbols/config:** Rack-like rounded rectangle, status LEDs, base/stand lines, center status circle.
- **Dependencies:** Symbolic stroke with varied cap styles.
- **Integration role:** Server/remote endpoint representation.
- **Risks/study notes:** Fine details risk clutter at 16px.

### `sources/desktop/gtk/gtk/icons/network-workgroup-symbolic.svg`
- **Purpose:** Workgroup/network nodes icon.
- **Key symbols/config:** Two device blocks, linking line, lower node markers and horizontal bus.
- **Dependencies:** Foreground stroke.
- **Integration role:** Network group topology views/settings.
- **Risks/study notes:** Multiple stroke widths (1 and 2); maintain intended depth cues.

### `sources/desktop/gtk/gtk/icons/object-select-symbolic.svg`
- **Purpose:** Object select/confirm icon.
- **Key symbols/config:** Checkmark path.
- **Dependencies:** Symbolic stroke.
- **Integration role:** Selection confirmation/actions.
- **Risks/study notes:** Minimal path; stroke width changes strongly affect perceived weight.

### `sources/desktop/gtk/gtk/icons/open-menu-symbolic.svg`
- **Purpose:** Hamburger menu icon.
- **Key symbols/config:** Three horizontal lines.
- **Dependencies:** Foreground stroke.
- **Integration role:** Overflow/menu trigger.
- **Risks/study notes:** Very common glyph; consistency with app-wide menu affordances matters.

### `sources/desktop/gtk/gtk/icons/orientation-landscape-inverse-symbolic.svg`
- **Purpose:** Landscape inverse orientation icon.
- **Key symbols/config:** Device rectangle + downward chevron.
- **Dependencies:** Symbolic stroke.
- **Integration role:** Print/screen orientation controls.
- **Risks/study notes:** Must remain clear inverse pair with `orientation-landscape-symbolic`.

### `sources/desktop/gtk/gtk/icons/orientation-landscape-symbolic.svg`
- **Purpose:** Landscape orientation icon.
- **Key symbols/config:** Device rectangle + upward chevron.
- **Dependencies:** Foreground stroke.
- **Integration role:** Orientation selection UI.
- **Risks/study notes:** Pairing with inverse variant is semantic-critical.

### `sources/desktop/gtk/gtk/icons/orientation-portrait-inverse-symbolic.svg`
- **Purpose:** Portrait inverse orientation icon.
- **Key symbols/config:** Vertical device frame + left-pointing chevron.
- **Dependencies:** Symbolic stroke.
- **Integration role:** Orientation controls.
- **Risks/study notes:** Direction semantics can be non-obvious; test in context labels.

### `sources/desktop/gtk/gtk/icons/orientation-portrait-symbolic.svg`
- **Purpose:** Portrait orientation icon.
- **Key symbols/config:** Vertical frame + right-pointing chevron.
- **Dependencies:** Foreground stroke.
- **Integration role:** Orientation selection.
- **Risks/study notes:** Maintain mirror relation with portrait-inverse.

### `sources/desktop/gtk/gtk/icons/pan-down-symbolic.svg`
- **Purpose:** Pan down directional arrow.
- **Key symbols/config:** Downward chevron.
- **Dependencies:** Foreground stroke.
- **Integration role:** Panning controls.
- **Risks/study notes:** Close to `go-down`; naming differentiates semantic use.

### `sources/desktop/gtk/gtk/icons/pan-end-symbolic-rtl.svg`
- **Purpose:** RTL pan-end icon (left).
- **Key symbols/config:** Left-pointing chevron.
- **Dependencies:** RTL asset selection.
- **Integration role:** End-of-line/view movement in RTL.
- **Risks/study notes:** Directionality mapping must align with bidi behavior.

### `sources/desktop/gtk/gtk/icons/pan-end-symbolic.svg`
- **Purpose:** LTR pan-end icon (right).
- **Key symbols/config:** Right-pointing chevron.
- **Dependencies:** Foreground stroke.
- **Integration role:** Pan to end/right.
- **Risks/study notes:** Keep paired with RTL counterpart.

### `sources/desktop/gtk/gtk/icons/pan-start-symbolic-rtl.svg`
- **Purpose:** RTL pan-start icon (right).
- **Key symbols/config:** Right-pointing chevron.
- **Dependencies:** RTL mapping.
- **Integration role:** Pan-to-start in RTL contexts.
- **Risks/study notes:** Mirrors `pan-start-symbolic` semantics.

### `sources/desktop/gtk/gtk/icons/pan-start-symbolic.svg`
- **Purpose:** LTR pan-start icon (left).
- **Key symbols/config:** Left-pointing chevron.
- **Dependencies:** Foreground stroke.
- **Integration role:** Pan to start/left.
- **Risks/study notes:** Coordinate with go/next/previous arrow family.

### `sources/desktop/gtk/gtk/icons/pan-up-symbolic.svg`
- **Purpose:** Pan up icon.
- **Key symbols/config:** Upward chevron.
- **Dependencies:** Symbolic stroke.
- **Integration role:** Panning controls.
- **Risks/study notes:** Maintain shared geometry with `pan-down` rotated.

### `sources/desktop/gtk/gtk/icons/printer-symbolic.svg`
- **Purpose:** Printer device icon.
- **Key symbols/config:** Printer body, paper slot, top sheet features in one path.
- **Dependencies:** Foreground stroke.
- **Integration role:** Print actions and printer status.
- **Risks/study notes:** Dense single path; edits may unintentionally affect multiple printer parts.

### `sources/desktop/gtk/gtk/icons/process-working-symbolic.svg`
- **Purpose:** Spinner/progress indicator icon.
- **Key symbols/config:** Dim full ring (`path0`) + highlighted arc (`path1`), outline state.
- **Dependencies:** Symbolic stroke opacity and width scaling.
- **Integration role:** Busy/working status.
- **Risks/study notes:** Animation likely handled externally or by paired `.gpa` source.

### `sources/desktop/gtk/gtk/icons/process-working.gpa`
- **Purpose:** Grappa source definition for animated working spinner.
- **Key symbols/config:** Two circles with `gpa:animation-type="automatic"`/segment direction; states labeled `play pause`.
- **Dependencies:** GTK Grappa animation engine.
- **Integration role:** Authoritative animated source, likely compiled/exported to symbolic SVG.
- **Risks/study notes:** State names (`play pause`) differ from exported symbolic (`outline empty`), so pipeline mapping should be documented.

### `sources/desktop/gtk/gtk/icons/sliders.gpa`
- **Purpose:** Grappa source for sliders/preferences icon.
- **Key symbols/config:** Single multi-segment path with three slider knobs; `gpa:keywords`.
- **Dependencies:** Grappa metadata and foreground symbolic stroke.
- **Integration role:** Source asset for preferences/controls icon generation.
- **Risks/study notes:** `stroke='url("#gpa:foreground") ...'` quoting style may be parser-sensitive in some tools.

### `sources/desktop/gtk/gtk/icons/switch-off-symbolic.svg`
- **Purpose:** Switch off glyph (“O”).
- **Key symbols/config:** Circular outline.
- **Dependencies:** Symbolic stroke.
- **Integration role:** Power/switch symbolic pair with `switch-on`.
- **Risks/study notes:** Metadata subject says “switch on O”; naming/metadata mismatch could confuse cataloging.

### `sources/desktop/gtk/gtk/icons/switch-on-symbolic.svg`
- **Purpose:** Switch on glyph (“I”).
- **Key symbols/config:** Vertical line path.
- **Dependencies:** Foreground stroke.
- **Integration role:** Power/switch state indicator.
- **Risks/study notes:** Should remain paired semantically with `switch-off`.

### `sources/desktop/gtk/gtk/icons/system-run-symbolic.svg`
- **Purpose:** System run/execute icon.
- **Key symbols/config:** Gear path + lower-left dot; same drawing as `emblem-system-symbolic`.
- **Dependencies:** Symbolic stroke width scaling.
- **Integration role:** Launch/run-system actions.
- **Risks/study notes:** Duplicate geometry across names implies aliasing; avoid inconsistent edits.

### `sources/desktop/gtk/gtk/icons/system-search-symbolic.svg`
- **Purpose:** System search icon.
- **Key symbols/config:** Magnifier path (same as `edit-find`/`folder-saved-search`).
- **Dependencies:** Foreground stroke.
- **Integration role:** Search entry/action icon.
- **Risks/study notes:** Reused asset across domains; keep canonical shape shared.

### `sources/desktop/gtk/gtk/icons/text-x-generic-symbolic.svg`
- **Purpose:** Generic text document icon.
- **Key symbols/config:** Document outline with folded corner + horizontal text lines.
- **Dependencies:** Symbolic stroke widths 2/1.
- **Integration role:** Mime-type icon for plain text and related docs.
- **Risks/study notes:** Fine text lines can over-thicken under aggressive stroke scaling.

### `sources/desktop/gtk/gtk/icons/user-desktop-symbolic.svg`
- **Purpose:** User desktop folder icon.
- **Key symbols/config:** Same folder geometry as generic folder icon.
- **Dependencies:** Foreground stroke.
- **Integration role:** Special home desktop directory representation.
- **Risks/study notes:** Intentional alias with `folder-symbolic`; document if one is canonical source.

### `sources/desktop/gtk/gtk/icons/user-home-symbolic.svg`
- **Purpose:** User home icon (house).
- **Key symbols/config:** House outline + door inset.
- **Dependencies:** Symbolic stroke.
- **Integration role:** Home navigation/location.
- **Risks/study notes:** Two-path structure; door detail is thin and may disappear in low-res.

### `sources/desktop/gtk/gtk/icons/user-trash-symbolic.svg`
- **Purpose:** Trash/bin icon.
- **Key symbols/config:** Bin body, lid, handle, and inner vertical lines.
- **Dependencies:** Foreground stroke (mixed widths).
- **Integration role:** Delete/trash folder representation.
- **Risks/study notes:** Four separate paths; maintain alignment after edits.

### `sources/desktop/gtk/gtk/icons/value-decrease-symbolic.svg`
- **Purpose:** Decrease value icon.
- **Key symbols/config:** Minus line.
- **Dependencies:** Symbolic stroke.
- **Integration role:** Steppers/sliders decrement control.
- **Risks/study notes:** Synonymous form with `list-remove`; contextual naming matters.

### `sources/desktop/gtk/gtk/icons/value-increase-symbolic.svg`
- **Purpose:** Increase value icon.
- **Key symbols/config:** Plus sign.
- **Dependencies:** Foreground stroke.
- **Integration role:** Increment controls.
- **Risks/study notes:** Visual twin of `list-add`; only icon name conveys semantics.

### `sources/desktop/gtk/gtk/icons/view-conceal-symbolic.svg`
- **Purpose:** Conceal/hide visibility icon.
- **Key symbols/config:** Eye shape with diagonal strike-through and iris detail.
- **Dependencies:** Symbolic stroke with mixed widths.
- **Integration role:** Password reveal toggle / privacy controls.
- **Risks/study notes:** Must pair clearly with `view-reveal`; thin inner detail easy to lose.

### `sources/desktop/gtk/gtk/icons/view-fullscreen-symbolic.svg`
- **Purpose:** Enter fullscreen icon.
- **Key symbols/config:** Corner-to-corner arrows.
- **Dependencies:** Foreground stroke.
- **Integration role:** Window/view controls.
- **Risks/study notes:** Diagonal crossing strokes require clean anti-aliasing at 16px.

### `sources/desktop/gtk/gtk/icons/view-grid-symbolic.svg`
- **Purpose:** Grid view mode icon.
- **Key symbols/config:** Four rounded squares in 2x2 layout.
- **Dependencies:** Symbolic stroke.
- **Integration role:** Toggle list/grid presentation.
- **Risks/study notes:** Many repeated segments; easy to introduce spacing inconsistency.

### `sources/desktop/gtk/gtk/icons/view-list-symbolic.svg`
- **Purpose:** List view mode icon.
- **Key symbols/config:** Bullet/square markers with three horizontal lines.
- **Dependencies:** Foreground stroke.
- **Integration role:** View mode toggle.
- **Risks/study notes:** Marker size vs line thickness balance is key for legibility.

### `sources/desktop/gtk/gtk/icons/view-more-symbolic.svg`
- **Purpose:** “More” (vertical kebab) icon.
- **Key symbols/config:** Three vertically stacked circular dots as path arcs.
- **Dependencies:** Symbolic stroke.
- **Integration role:** Overflow/secondary actions menu.
- **Risks/study notes:** Dot roundness depends on cap/join; preserve current styling.

### `sources/desktop/gtk/gtk/icons/view-refresh-symbolic.svg`
- **Purpose:** Refresh/reload icon.
- **Key symbols/config:** Circular/partial arrow with top-right arrowhead.
- **Dependencies:** Foreground stroke.
- **Integration role:** Refresh actions in views.
- **Risks/study notes:** Long continuous curve; minor edits can distort arrow flow.

### `sources/desktop/gtk/gtk/icons/view-reveal-symbolic.svg`
- **Purpose:** Reveal/show visibility icon.
- **Key symbols/config:** Eye outline (`path1`) + pupil ring (`path0`).
- **Dependencies:** Symbolic stroke with thin inner detail.
- **Integration role:** Show-password / visibility toggles.
- **Risks/study notes:** Should remain complementary counterpart to `view-conceal`.

### `sources/desktop/gtk/gtk/icons/window-close-symbolic.svg`
- **Purpose:** Window close icon.
- **Key symbols/config:** X cross.
- **Dependencies:** Foreground stroke.
- **Integration role:** Titlebar close button.
- **Risks/study notes:** Minimal shape; stroke thickness defines perceived weight.

### `sources/desktop/gtk/gtk/icons/window-maximize-symbolic.svg`
- **Purpose:** Window maximize icon.
- **Key symbols/config:** Rounded square border.
- **Dependencies:** Symbolic stroke.
- **Integration role:** Titlebar maximize action.
- **Risks/study notes:** Must stay stylistically aligned with minimize/restore set.

### `sources/desktop/gtk/gtk/icons/window-minimize-symbolic.svg`
- **Purpose:** Window minimize icon.
- **Key symbols/config:** Horizontal line.
- **Dependencies:** Foreground stroke.
- **Integration role:** Titlebar minimize action.
- **Risks/study notes:** Vertical placement affects perceived centering in button chrome.

### `sources/desktop/gtk/gtk/icons/window-restore-symbolic.svg`
- **Purpose:** Window restore icon.
- **Key symbols/config:** Small rounded square.
- **Dependencies:** Symbolic stroke.
- **Integration role:** Restore from maximize.
- **Risks/study notes:** Very subtle difference from maximize; context-dependent interpretation.

### `sources/desktop/gtk/gtk/icons/zoom-in-symbolic.svg`
- **Purpose:** Zoom-in icon.
- **Key symbols/config:** Plus inside rounded square frame.
- **Dependencies:** Foreground stroke scaling.
- **Integration role:** Zoom controls.
- **Risks/study notes:** Shared frame with zoom-out/original; keep consistent border geometry.

### `sources/desktop/gtk/gtk/icons/zoom-original-symbolic.svg`
- **Purpose:** Zoom-original (1:1) icon.
- **Key symbols/config:** “1”-like mark inside same rounded square frame.
- **Dependencies:** Symbolic stroke.
- **Integration role:** Reset zoom to original size.
- **Risks/study notes:** Inner glyph is custom path; ensure legibility as “1” at small sizes.

### `sources/desktop/gtk/gtk/icons/zoom-out-symbolic.svg`
- **Purpose:** Zoom-out icon.
- **Key symbols/config:** Minus inside rounded square frame.
- **Dependencies:** Foreground stroke.
- **Integration role:** Zoom controls.
- **Risks/study notes:** Pair with zoom-in; inner minus should align exactly with plus horizontal stroke.

