# Research: sources/desktop/plasma-workspace/donationmessage/donationmessage.json.license

Source group: `group-012538-92d1ab019a59`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/donationmessage/CMakeLists.txt`
- **Purpose:** Builds and installs the `donationmessage` KDED plugin plus its logging category metadata and notification definition file.
- **Important symbols/config:** `TRANSLATION_DOMAIN="kded_donationmessage"`, `kcoreaddons_add_plugin(... INSTALL_NAMESPACE "kf6/kded")`, logging category `org.kde.donationmessage`, install target `${KDE_INSTALL_KNOTIFYRCDIR}` for `donationmessage.notifyrc`.
- **Dependencies:** Links `KF6::ConfigCore`, `KF6::DBusAddons`, `KF6::I18n`, `KF6::KIOGui`, `KF6::Notifications`.
- **Integration role:** Registers module as a KDED plugin discoverable at runtime; wires i18n and logging infra; ensures notify event metadata is installed for KNotification UI.
- **Risks:** Missing/incorrect install namespace or notifyrc destination would make module undiscoverable or notification event unmapped. Translation domain mismatch would break extraction/runtime lookup.
- **Study notes:** `ecm_qt_declare_logging_category(... EXPORT PLASMAWORKSPACE)` suggests cross-target exported logging header usage conventions in this repo.

## `sources/desktop/plasma-workspace/donationmessage/Messages.sh`
- **Purpose:** Extracts translatable strings from C++ sources into a POT file.
- **Important symbols/config:** `$XGETTEXT *.cpp -o $podir/kded_donationmessage.pot`.
- **Dependencies:** KDE translation tooling environment variables (`XGETTEXT`, `podir`).
- **Integration role:** Part of localization pipeline; aligns with CMake translation domain.
- **Risks:** Only scans `*.cpp`; strings in JSON/notifyrc rely on different l10n workflows. Script assumes working dir and env setup.
- **Study notes:** POT filename matches `TRANSLATION_DOMAIN`; useful consistency checkpoint during i18n audits.

## `sources/desktop/plasma-workspace/donationmessage/donationmessage.cpp`
- **Purpose:** Implements yearly KDE donation prompt logic as an autoloaded KDED background module.
- **Important symbols/config:**  
  `STATE_FILE_NAME` (`GenericStateLocation` + `/plasmashellstaterc`), `DATE_FORMAT` (`yyyy-MM-dd`), config groups/keys (`General/SystemInstallDate`, `ShowDonationMessage/yearLastSuppressedOrDonated`), `SHOW_IN_MONTH=12`, `MIN_INSTALLED_DAYS_BEFORE_ASKING=14`, donation URL with app tracking query parameter.
- **Dependencies:** Qt (`QDate`, `QStandardPaths`, signals/slots), KDE Frameworks (`KSharedConfig`, `KConfigGroup`, `KNotification`, `KIO::OpenUrlJob`, `KLocalizedString`, plugin macros).
- **Integration role:** On module construction, gates display by install age, current month, and per-year suppression state; emits persistent notification with actions; opens browser on donate; writes suppression year when notification closes.
- **Risks:**  
  Date parse failures from malformed config silently behave as “old install” due to `daysTo` behavior on invalid dates.  
  Any close path triggers yearly suppression (including dismissals), which is intentional but easy to misinterpret as “donated”.  
  Hardcoded December schedule and 14-day threshold are compile-time constants, not user/admin policy.  
  State file deliberately shared with shell state; coupling to filename/location could create migration/backward-compat concerns.
- **Study notes:** Notification uses both default action and explicit donate action bound to same slot; closure handler centralizes “do not ask again this year” semantics.

## `sources/desktop/plasma-workspace/donationmessage/donationmessage.h`
- **Purpose:** Declares `DonationMessage` KDED module interface.
- **Important symbols/config:** `class DonationMessage : public KDEDModule`, constructor signature required by plugin loader, private handlers `donate()` and `suppressForThisYear()`.
- **Dependencies:** `kdedmodule.h`, Qt meta-object (`Q_OBJECT`).
- **Integration role:** Minimal API surface; behavior is startup-driven via constructor side effects and notification signal handlers.
- **Risks:** Private methods are not marked slots, but used via function-pointer connects (valid in Qt); refactors to signal/slot signatures need care.
- **Study notes:** Design keeps module stateless in memory; persistent state fully in config file.

## `sources/desktop/plasma-workspace/donationmessage/donationmessage.json`
- **Purpose:** Plugin metadata for KPlugin/KDED discovery plus translated display strings.
- **Important symbols/config:** `KPlugin.Name`, `KPlugin.Description` (many locales), `X-KDE-Kded-autoload: true`.
- **Dependencies:** KPlugin metadata parser and KDED autoload mechanism.
- **Integration role:** Enables automatic loading at session startup and presents module identity in tooling/UI.
- **Risks:** If autoload flips false, feature effectively disappears. Locale string drift vs notifyrc could cause inconsistent naming across surfaces.
- **Study notes:** Metadata translation here complements runtime i18n strings in C++; both must be maintained.

## `sources/desktop/plasma-workspace/donationmessage/donationmessage.json.license`
- **Purpose:** Declares licensing metadata for the JSON metadata file.
- **Important symbols/config:** `SPDX-License-Identifier: CC0-1.0`.
- **Dependencies:** SPDX/license compliance tooling.
- **Integration role:** Keeps non-code metadata licensing explicit and machine-readable.
- **Risks:** Low functional risk; mainly compliance/documentation if missing.
- **Study notes:** Pattern matches KDE practice of permissive licensing for metadata/translation scaffolding.

## `sources/desktop/plasma-workspace/donationmessage/donationmessage.notifyrc`
- **Purpose:** Defines KNotify event metadata (`ShowDonationMessage`) and localized names/comments used by notification system.
- **Important symbols/config:**  
  `[Global]` module identity/icon (`kde-symbolic`).  
  `[Context/Application]` context naming.  
  `[Event/ShowDonationMessage]` icon `help-donate`, `Action=Popup`, `Urgency=Low`, extensive translations.
- **Dependencies:** KNotify event lookup; event name must match `KNotification("ShowDonationMessage")` in code.
- **Integration role:** Supplies presentation/config layer for the emitted notification event, enabling consistent labels/icons and notification behavior policy.
- **Risks:** Event key mismatch breaks metadata binding. Translation inconsistencies between this file and `donationmessage.json` can create UX inconsistency. `Urgency=Low` may reduce visibility depending on user notification settings.
- **Study notes:** Core behavior and throttling are in C++; notifyrc only controls notification catalog/presentation parameters.

