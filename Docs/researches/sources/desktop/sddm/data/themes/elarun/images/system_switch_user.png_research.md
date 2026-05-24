# Research: sources/desktop/sddm/data/themes/elarun/images/system_switch_user.png

Source group: `group-017523-2e2a8239d0b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

Context checked against [Main.qml](/home/sansha/Github/learn_archlinux/sources/desktop/sddm/data/themes/elarun/Main.qml) and [ImageButton.qml](/home/sansha/Github/learn_archlinux/sources/desktop/sddm/components/2.0/ImageButton.qml).

## FILE: sources/desktop/sddm/data/themes/elarun/images/lock.png
- Purpose: password-row icon next to `PasswordBox`.
- Important facts: PNG RGBA, `44x44`, `844` bytes.
- Dependencies: used by `Image` in login form row (`Main.qml:125`).
- Integration role: visual affordance for secret input; no behavior coupling.
- Risks: if replaced with wrong size/aspect, row alignment can shift.
- Study notes: small asset, likely hand-tuned for pixel clarity at 1x scale.

## FILE: sources/desktop/sddm/data/themes/elarun/images/login_active.png
- Purpose: likely intended hover/active variant for login button.
- Important facts: PNG RGBA, `64x64`, `3367` bytes.
- Dependencies: no direct reference in `Main.qml`.
- Integration role: currently none in this theme wiring.
- Risks: dead asset drift; maintainers may edit this file expecting runtime effect that never happens.
- Study notes: `ImageButton` active state is handled by opacity animation, not source swap.

## FILE: sources/desktop/sddm/data/themes/elarun/images/login_normal.png
- Purpose: base image for login submit button.
- Important facts: PNG RGBA, `64x64`, `3384` bytes.
- Dependencies: `ImageButton.source` at `Main.qml:154`; click calls `sddm.login(...)`.
- Integration role: primary call-to-action visual for authentication.
- Risks: any low-contrast redesign can harm discoverability/accessibility.
- Study notes: behavior states come from `ImageButton.qml` (`opacity` change on hover/focus).

## FILE: sources/desktop/sddm/data/themes/elarun/images/rectangle.png
- Purpose: main centered panel backdrop for form/content block.
- Important facts: PNG gray+alpha, `416x262`, `16231` bytes.
- Dependencies: fills panel container at `Main.qml:76`.
- Integration role: establishes readable contrast over background photo.
- Risks: alpha/gray tweaks can reduce text legibility or produce banding over varied wallpapers.
- Study notes: dimension exactly matches enclosing `Rectangle` (`416x262`), so it is a fixed-size skin asset.

## FILE: sources/desktop/sddm/data/themes/elarun/images/rectangle_overlay.png
- Purpose: subtle texture/overlay above panel background.
- Important facts: PNG indexed (`2-bit colormap`), `416x262`, `245` bytes.
- Dependencies: layered over `rectangle.png` with `opacity: 0.1` (`Main.qml:81-82`).
- Integration role: adds depth without changing layout.
- Risks: very low-bit palette may dither poorly on some compositors/scales.
- Study notes: tiny file size confirms near-solid/minimal pattern overlay.

## FILE: sources/desktop/sddm/data/themes/elarun/images/session_normal.png
- Purpose: likely legacy icon for session selection.
- Important facts: PNG RGBA, `22x22`, `1107` bytes.
- Dependencies: no direct reference in `Main.qml`.
- Integration role: none in current theme.
- Risks: unused artifact may confuse future refactors.
- Study notes: session selection currently uses `ComboBox` text + `angle-down.png`, not this icon.

## FILE: sources/desktop/sddm/data/themes/elarun/images/system_hibernate.png
- Purpose: icon button for hibernate action.
- Important facts: PNG RGBA, `22x22`, `1094` bytes.
- Dependencies: bound to `ImageButton` at `Main.qml:200`; visibility gated by `sddm.canHibernate`.
- Integration role: conditional power-management control.
- Risks: if icon semantics unclear, user may trigger unexpected power state.
- Study notes: keyboard navigation chain includes this button (`KeyNavigation` links).

## FILE: sources/desktop/sddm/data/themes/elarun/images/system_reboot.png
- Purpose: icon button for reboot action.
- Important facts: PNG RGBA, `22x22`, `1103` bytes.
- Dependencies: `ImageButton.source` at `Main.qml:183`; click calls `sddm.reboot()`.
- Integration role: system action endpoint in bottom control row.
- Risks: icon confusion between reboot/shutdown is high-impact.
- Study notes: always visible (no capability guard in this QML).

## FILE: sources/desktop/sddm/data/themes/elarun/images/system_shutdown.png
- Purpose: icon button for power-off action.
- Important facts: PNG RGBA, `22x22`, `1218` bytes.
- Dependencies: `ImageButton.source` at `Main.qml:175`; click calls `sddm.powerOff()`.
- Integration role: primary shutdown control.
- Risks: accidental activation risk if hit target or icon contrast is poor.
- Study notes: first item in power button row; part of tab-order chain.

## FILE: sources/desktop/sddm/data/themes/elarun/images/system_suspend.png
- Purpose: icon button for suspend action.
- Important facts: PNG RGBA, `22x22`, `1195` bytes.
- Dependencies: `ImageButton.source` at `Main.qml:191`; visible only when `sddm.canSuspend`.
- Integration role: conditional low-power action.
- Risks: suspend/hibernate icon ambiguity can cause wrong user expectation.
- Study notes: visibility depends on backend capability exposure from greeter/host.

## FILE: sources/desktop/sddm/data/themes/elarun/images/system_switch_user.png
- Purpose: likely legacy “switch user” action icon.
- Important facts: PNG RGBA, `22x22`, `1175` bytes.
- Dependencies: no direct reference in `Main.qml`.
- Integration role: none in current flow.
- Risks: stale asset may imply unsupported UX path.
- Study notes: no matching `sddm.switchUser()` call in this theme file.

## FILE: sources/desktop/sddm/data/themes/elarun/images/user_icon.png
- Purpose: username-row icon next to user input.
- Important facts: PNG RGBA, `44x44`, `1239` bytes.
- Dependencies: used by `Image` in first credential row (`Main.qml:107`).
- Integration role: visual anchor for identity field.
- Risks: if replaced with non-square/oversized asset, row vertical centering may degrade.
- Study notes: pairs with `lock.png`; both use same nominal size class for row consistency.

