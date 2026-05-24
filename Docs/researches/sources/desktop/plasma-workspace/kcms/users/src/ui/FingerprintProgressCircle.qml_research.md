# Research: sources/desktop/plasma-workspace/kcms/users/src/ui/FingerprintProgressCircle.qml

Source group: `group-012612-50a123b31a24`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/kcms/users/src/ui/ChangePassword.qml`
- **Purpose:** Modal prompt for setting a user password with client-side mismatch feedback before calling backend user API.
- **Important symbols/config:** `openAndClear()` resets both fields and focuses password input; `passAction.enabled` requires both fields non-empty and no warning; `onTriggered` calls `user.setPassword(...)`; `passwordWarning.visible` is gated by `Debouncer.isTriggered`.
- **Dependencies:** `Kirigami.PromptDialog`, `Kirigami.PasswordField`, local `Debouncer`, `UsersKCM.User`.
- **Integration role:** Instantiated in `UserDetailsPage.qml` and opened from “Change Password”; parented to page overlay.
- **Risks:** Validation is purely equality/non-empty (no strength policy shown here); warning appears only after debounce/manual trigger, so immediate mismatch is intentionally delayed.
- **Study notes:** Debouncer pattern is reused in user creation to avoid noisy inline errors while typing.

### `sources/desktop/plasma-workspace/kcms/users/src/ui/ChangeWalletPassword.qml`
- **Purpose:** Follow-up dialog prompting user to sync KWallet password after login password change.
- **Important symbols/config:** Two actions: `user.changeWalletPassword()` vs close unchanged; responsive button stacking via `GridLayout.narrow`.
- **Dependencies:** `Kirigami.Dialog`, `QQC2.Button`, `QQC2.Label`; uses `user` from surrounding context.
- **Integration role:** Opened by `UserDetailsPage` on `onPasswordSuccessfullyChanged` when current user + default wallet.
- **Risks:** Assumes `user` is in lexical scope (works when embedded from `UserDetailsPage`); no error handling surface here if wallet change fails.
- **Study notes:** Includes in-dialog explainer toggle (“What is KWallet?”), likely for reducing confusion/support burden.

### `sources/desktop/plasma-workspace/kcms/users/src/ui/CreateUser.qml`
- **Purpose:** Page for creating a new local user account with role and password confirmation.
- **Important symbols/config:** Username regex validator; role model (`standard`/`administrator`); create button enabled only when required fields valid and no mismatch; calls `kcm.mainUi.createUser(...)`.
- **Dependencies:** `KCM.SimpleKCM`, Kirigami form widgets, local `Debouncer`.
- **Integration role:** Pushed from `main.qml` Add New action; toggles `kcm.mainUi.createUserEnabled` to manage Add button/navigation behavior.
- **Risks:** Username validation happens via validator but no explicit UI error message for invalid regex beyond control validity behavior; create success controls whether UI exits.
- **Study notes:** `onVisibleChanged` hard-resets form state each time page visibility changes.

### `sources/desktop/plasma-workspace/kcms/users/src/ui/CropSheet.qml`
- **Purpose:** Avatar crop dialog with circular crop region, drag-to-move, handle-to-resize, and masked preview.
- **Important symbols/config:** Writes `user.faceCrop` in source-image coordinates (scaled if displayed image size differs); helper functions enforce min size, image bounds, and center-cage constraints; accepts -> updates `user.face`, `oldImage`, `overrideImage`.
- **Dependencies:** `QtQuick.Effects.MultiEffect`, overlay dialog, `UsersKCM` user object via `usersDetailPage`.
- **Integration role:** Created from `PicturesSheet` after file selection; closes both crop and picture dialogs on accept.
- **Risks:** Manual geometry math is non-trivial and sensitive to edge cases (rounding, tiny images, extreme aspect ratios); assumes square/circular crop behavior always desired.
- **Study notes:** Uses reusable inline components `Handle` and `HandleMouseArea` to keep drag semantics consistent across four handles.

### `sources/desktop/plasma-workspace/kcms/users/src/ui/Debouncer.qml`
- **Purpose:** Small reusable timer-based debounce utility for delayed validation display.
- **Important symbols/config:** `isTriggered` boolean; `reset()` clears flag then `restart()`; interval uses `Kirigami.Units.humanMoment`.
- **Dependencies:** `Timer`, Kirigami units.
- **Integration role:** Used by password forms (`ChangePassword`, `CreateUser`) to avoid immediate mismatch warnings.
- **Risks:** Single-flag behavior is simple; callers must remember to call `reset()` on every relevant text change.
- **Study notes:** Encapsulates UX timing policy centrally, reducing duplicated timer code.

### `sources/desktop/plasma-workspace/kcms/users/src/ui/EnrollFeedback.qml`
- **Purpose:** Enrollment step UI text + progress/status visuals during fingerprint capture.
- **Important symbols/config:** Large conditional mapping of `(scanType, finger)` to instruction text; restarts progress circle color reset when visible.
- **Dependencies:** `FingerprintModel` enums (`FprintDevice.Press/Swipe`), `FingerprintProgressCircle`.
- **Integration role:** Used as StackView page in `FingerprintDialog` during enrolling state.
- **Risks:** Hardcoded finger-name string mapping is verbose and easy to drift if backend identifiers change.
- **Study notes:** Returns empty string for unknown mapping, so upstream should guarantee known finger IDs.

### `sources/desktop/plasma-workspace/kcms/users/src/ui/EnrolledConfirmation.qml`
- **Purpose:** Simple completion screen after fingerprint enrollment.
- **Important symbols/config:** `Kirigami.PlaceholderMessage` with positive icon/text.
- **Dependencies:** Kirigami placeholder component.
- **Integration role:** Final StackView component in `FingerprintDialog` when state is `EnrollComplete`.
- **Risks:** Minimal; no dynamic state.
- **Study notes:** Pure presentation component, good candidate for reuse/testing via visual snapshot only.

### `sources/desktop/plasma-workspace/kcms/users/src/ui/FingerprintDialog.qml`
- **Purpose:** State-driven dialog orchestrating fingerprint list, finger selection, enrollment flow, and completion.
- **Important symbols/config:** `DialogState` enum; footer actions conditional on `fingerprintModel.dialogState`; `Connections` reacts to model state changes to manipulate `StackView`; `onRejected` stops enrolling.
- **Dependencies:** `kcm.fingerprintModel`, local components (`FingerprintList`, `PickFinger`, `EnrollFeedback`, `EnrolledConfirmation`).
- **Integration role:** Spawned/opened from `UserDetailsPage` fingerprint button; central controller for fingerprint UX.
- **Risks:** Stack mutation on state transitions must stay synchronized with model semantics; repeated pushes could produce unexpected history if state sequencing changes.
- **Study notes:** Uses `pragma ComponentBehavior: Bound`, suggesting tighter binding semantics and intentional property scoping.

### `sources/desktop/plasma-workspace/kcms/users/src/ui/FingerprintList.qml`
- **Purpose:** List of enrolled fingerprints with per-item reenroll/delete actions.
- **Important symbols/config:** Delegate requires `internalName` and `friendlyName`; emits `reenrollFinger` / `deleteFinger`; empty state via `PlaceholderMessage`.
- **Dependencies:** QQC2 list/delegate controls, Kirigami tooling.
- **Integration role:** Embedded in `FingerprintDialog` as default page (`fingerPrints` component).
- **Risks:** Action buttons are icon-only; accessibility depends on tooltip/text metadata being correctly announced.
- **Study notes:** Delegate disables hover/down highlight behavior for a cleaner static row layout.

### `sources/desktop/plasma-workspace/kcms/users/src/ui/FingerprintProgressCircle.qml`
- **Purpose:** Animated fingerprint icon + circular progress ring with success/failure/complete color feedback.
- **Important symbols/config:** `colorTimer` alias exposed for external reset; reacts to `fingerprintModel` scan signals; `rawAngle = enrollProgress * 360`, animated via `renderedAngle`.
- **Dependencies:** `QtQuick.Shapes`, Kirigami theme colors, external `fingerprintModel` in scope.
- **Integration role:** Used by `EnrollFeedback` to visualize enrollment progress and scan outcome.
- **Risks:** Relies on ambient `fingerprintModel` context rather than explicit required property, creating tighter coupling to parent scope.
- **Study notes:** Separate animations for icon and ring improve feedback clarity without immediate hard color jumps.

### `sources/desktop/plasma-workspace/kcms/users/src/ui/PickFinger.qml`
- **Purpose:** Interactive hand diagram to choose which finger to enroll.
- **Important symbols/config:** Two repeaters: available fingers (interactive) and unavailable fingers (dimmed); `fingerPicked` signal emitted from image activation; SVG recoloring by state.
- **Dependencies:** `FingerprintModel` naming conventions, `UsersKCM.MaskMouseArea`, `kcm.recolorSVG(...)`, hand SVG assets.
- **Integration role:** Selection step in `FingerprintDialog` before enrollment starts.
- **Risks:** Depends on exact `internalName` -> SVG filename mapping; missing asset/name mismatch would break one finger’s interaction.
- **Study notes:** Includes keyboard and accessibility handlers (`Accessible.onPressAction`, `Keys.onEnterPressed`) for non-pointer input.

### `sources/desktop/plasma-workspace/kcms/users/src/ui/PicturesSheet.qml`
- **Purpose:** Avatar selection workflow: choose file (with crop), generated initials/icon avatars with color palette, or preset avatar files.
- **Important symbols/config:** Reusable component blocks (`PictureButton`, `HomeButton`, `InitialsButton`, `IconButton`); `colorPalette`; `StackView` for subpages; file dialog accepted -> creates `CropSheet`; generated avatars via `grabToImage()` + `kcm.plonkImageInTempfile`.
- **Dependencies:** Qt file dialog, Kirigami UI, `kcm.avatarFiles`, `kcm.initializeString`, `kcm.plonkImageInTempfile`, `UserDetailsPage` state (`oldImage`, `overrideImage`, `user.face`).
- **Integration role:** Created from avatar button in `UserDetailsPage`; writes pending avatar changes and closes itself on selection.
- **Risks:** Dynamic component incubation and immediate `component.destroy()` patterns require correct object lifetime handling; temp-file generation path failures only checked by empty string.
- **Study notes:** Grid column count is width-derived and adaptive; includes tooltips for palette/preset discoverability.

### `sources/desktop/plasma-workspace/kcms/users/src/ui/UserDetailsPage.qml`
- **Purpose:** Main per-user edit page (identity fields, avatar, password, account type, deletion, fingerprint configuration) with apply/reset integration.
- **Important symbols/config:** `resolvePending()` bound to `kcm.needsSave`; `onApply/onReset` sync UI <-> `UsersKCM.User`; `deleteUser()` handles logged-in-user special flow; listens for `onApplyError` and password-change success.
- **Dependencies:** `UsersKCM.User`, `kcm.mainUi`, `kcm.userModel`, dialogs/components (`ChangePassword`, `ChangeWalletPassword`, `PicturesSheet`, `FingerprintDialog`).
- **Integration role:** Pushed from `main.qml` for selected user; core editor page in the users KCM.
- **Risks:** Multiple dynamic dialogs/components increase lifecycle complexity; delete/account-type contextual help visibility bindings should be reviewed for correctness; pending state includes avatar override flag and must stay in sync with apply/reset events.
- **Study notes:** Username/account-type restrictions are guarded with explicit contextual help messages, improving admin safety and user guidance.

### `sources/desktop/plasma-workspace/kcms/users/src/ui/main.qml`
- **Purpose:** Top-level users KCM container: user list sidebar/main view navigation, add/delete user orchestration, and avatar refresh handling.
- **Important symbols/config:** `createUserEnabled` alias controls Add action; `prepareChangePage()` normalizes navigation/button state; `avatarVersion` cache-bust query parameter for avatar reload; list `indexToActivate` drives post-create/delete selection.
- **Dependencies:** `KCM.ScrollViewKCM`, `kcm.userModel`, `kcm.createUser/deleteUser`, `UsersKCM.UserModel.UserRole`, `UserDetailsPage`, `CreateUser`.
- **Integration role:** Entry point wiring list delegates to details pages and shared CRUD flows.
- **Risks:** Navigation behavior differs desktop vs mobile; correctness depends on `onCountChanged` timing and index calculations after model mutation.
- **Study notes:** Desktop initializes two-pane mode and auto-opens current user details on completion.

