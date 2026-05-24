# Research: sources/base-system/systemd/src/locale/org.freedesktop.locale1.service

Source group: `group-008721-064a6c294acb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/locale/kbd-model-map`
- **Purpose**: Static mapping table from Linux virtual-console keymaps (`consolelayout`) to X11 RMLVO fields (`xlayout`, `xmodel`, `xvariant`, `xoptions`) plus optional BCP-47 language tags.
- **Important symbols/config**:
  - Column schema is documented in comments; `-`/omitted means “no value”.
  - Common option `terminate:ctrl_alt_bksp`; multi-layout rows include `grp:*` options.
  - Includes both modern and legacy aliases (e.g., `fr-latin9`, duplicated `dvorak` rows with different variants).
- **Dependencies**: Consumed by keyboard conversion logic (tested via `SYSTEMD_KBD_MODEL_MAP` override in tests).
- **Integration role**: Core data source for `vconsole_convert_to_x11()` / `x11_convert_to_vconsole()` heuristics used by localed methods.
- **Risks**:
  - Ambiguous/duplicate entries can change conversion scoring outcomes.
  - Data drift from upstream keymap naming can silently degrade conversions.
- **Study notes**:
  - Track which rows are “legacy compatibility” vs preferred mappings.
  - Pay attention to multi-layout cases (`ru,us`, `bg,us`) that influence fallback behavior.

### `sources/base-system/systemd/src/locale/language-fallback-map`
- **Purpose**: Maps locale IDs (e.g., `fr_CH`) to LANGUAGE fallback chains (e.g., `fr_CH:fr_FR`).
- **Important symbols/config**:
  - Format: `<locale> <language_chain>`.
  - Includes script/regional fallbacks and a few minority-language mappings (`csb_PL`, `szl_PL`).
- **Dependencies**: Used by `find_language_fallback()` during locale updates.
- **Integration role**: In `SetLocale`, if `LANG` is set and `LANGUAGE` isn’t, this map may auto-populate `LANGUAGE`.
- **Risks**:
  - Sparse table: many locales intentionally have no fallback.
  - Incorrect chain order would alter gettext selection behavior.
- **Study notes**:
  - Verify impact mainly in multilingual UI/env setups, not libc locale parsing itself.

### `sources/base-system/systemd/src/locale/localectl.c`
- **Purpose**: CLI client for querying/changing locale and keyboard settings over D-Bus (`org.freedesktop.locale1`).
- **Important symbols/config**:
  - Globals: `arg_convert`, `arg_full`, `arg_transport`, `arg_ask_password`.
  - `LOCALE_SLOW_BUS_CALL_TIMEOUT_USEC` allows long `SetLocale` calls (locale generation path).
  - Verbs: `status`, `set-locale`, `set-keymap`, `set-x11-keymap`, listing verbs for locales/keymaps/X11 data.
  - `SYSTEMD_XKB_DIRECTORY` env override for reading `rules/base.lst`.
- **Dependencies**:
  - D-Bus helpers (`bus_*`, `sd-bus`), polkit agent, locale/keymap util functions.
  - XKB data file parser for list commands.
- **Integration role**:
  - User-facing control plane; marshals arguments to localed methods.
  - `status` reads locale1 properties and displays merged state.
- **Risks**:
  - Listing parser relies on `base.lst` textual structure (`! model/layout/...` sections).
  - Remote transport may not have local kernel cmdline context; logic already scopes cmdline warning to local transport.
- **Study notes**:
  - Compare `set-keymap` vs `set-x11-keymap` conversion semantics (`--no-convert`).
  - Validate behavior when XKB directory is custom or incomplete.

### `sources/base-system/systemd/src/locale/localed-util.c`
- **Purpose**: Shared utility layer for localed: read/write locale, vconsole, X11 config; validate contexts; optional locale-gen integration.
- **Important symbols/config**:
  - Validation: `x11_context_verify_and_warn()`, `vc_context_verify_and_warn()`, `verify_keymap()`.
  - Caching/inode checks: `locale_cache`, `vc_cache`, `x11_cache`, `stat_inode_unmodified`.
  - File IO targets: `/etc/vconsole.conf`, `/etc/X11/xorg.conf.d/00-keyboard.conf`, `/etc/locale.gen`.
  - Locale-gen gates behind `HAVE_LOCALEGEN`, UTF-8-only auto-enable policy.
- **Dependencies**:
  - `xkbcommon-util` for RMLVO compile check.
  - locale/vconsole/x11 context helpers from other shared modules.
  - Optional process fork/exec for running locale-gen.
- **Integration role**:
  - Backend state synchronization for localed D-Bus methods and properties.
  - Ensures atomic-ish writes via temporary files + rename.
- **Risks**:
  - Validation fallback: if libxkbcommon unavailable, invalid X11 data may pass with notice-level warning.
  - Parser assumptions for Xorg snippet format (`Section InputClass`, `Option` lines).
  - Locale-gen support depends on distro files (`/usr/share/i18n/SUPPORTED`, `/etc/locale.gen`).
- **Study notes**:
  - `context_get_x11_context()` precedence (`x11_from_vc` over `x11_from_xorg`) is key to observed property values.
  - Distinguish “verify and reject” paths vs “warn and continue”.

### `sources/base-system/systemd/src/locale/localed-util.h`
- **Purpose**: Public interface for localed utility logic and `Context` state container.
- **Important symbols/config**:
  - `Context` combines locale, vconsole, X11 states + message caches + polkit registry.
  - Inline verify wrappers default to `LOG_DEBUG`.
- **Dependencies**: `locale-setup.h`, `vconsole-util.h`, sd-bus types, hashmap.
- **Integration role**: Contract between `localed.c` and utility implementation.
- **Risks**:
  - Shared mutable `Context` design requires disciplined read/modify ordering.
- **Study notes**:
  - Map which fields are source-of-truth vs cache (`x11_from_vc`/`x11_from_xorg` duality).

### `sources/base-system/systemd/src/locale/localed.c`
- **Purpose**: `systemd-localed` D-Bus service implementing `org.freedesktop.locale1`.
- **Important symbols/config**:
  - Properties: `Locale`, `X11*`, `VConsole*`.
  - Methods: `SetLocale`, `SetVConsoleKeyboard`, `SetX11Keyboard`.
  - Polkit actions: `org.freedesktop.locale1.set-locale`, `...set-keyboard`.
  - Event loop with idle exit via `bus_event_loop_with_idle()` + `context_check_idle()`.
- **Dependencies**:
  - sd-bus/sd-event, bus-polkit async authorization, localed-util helpers.
  - Calls systemd manager reload and vconsole setup restart when needed.
- **Integration role**:
  - Authoritative mutation point for `/etc/locale.conf`, `/etc/vconsole.conf`, X11 keyboard conf.
  - Emits property-changed signals consumed by clients like `localectl`.
- **Risks**:
  - Write failures for vconsole/X11 are logged and ignored in some paths, allowing partial state divergence.
  - Conversion heuristics can be lossy; no exact inverse guaranteed.
  - Async polkit re-entry requires cache correctness (handled via message cache guards).
- **Study notes**:
  - `SetLocale` may auto-generate missing UTF-8 locales when locale-gen available.
  - `convert` flag materially changes cross-sync between console and X11 states.

### `sources/base-system/systemd/src/locale/meson.build`
- **Purpose**: Build/install wiring for localed/localectl and related data/policy files.
- **Important symbols/config**:
  - Guarded by `ENABLE_LOCALED`.
  - Optional `HAVE_XKBCOMMON` header flags only (`libxkbcommon` loaded dynamically at runtime).
  - Installs `kbd-model-map` and `language-fallback-map` into `pkgdatadir`.
- **Dependencies**: Meson templates (`libexec_template`, `executable_template`, `test_template`), global config options.
- **Integration role**: Ensures binaries, test object linkage, D-Bus/polkit/service metadata are deployed.
- **Risks**:
  - Misconfigured install paths break runtime lookup of mapping data/policy.
- **Study notes**:
  - Dynamic loading strategy decouples build-time hard dependency from runtime validation ability.

### `sources/base-system/systemd/src/locale/org.freedesktop.locale1.conf`
- **Purpose**: D-Bus daemon policy for name ownership and messaging to `org.freedesktop.locale1`.
- **Important symbols/config**:
  - `root` may own service name.
  - Default context allowed to send/receive to service.
- **Dependencies**: D-Bus daemon policy loader.
- **Integration role**: Permissive message routing; authorization is delegated to polkit in service methods.
- **Risks**:
  - Broad send allowance is safe only because mutating methods enforce polkit.
- **Study notes**:
  - Separate transport permission (D-Bus) from action permission (polkit).

### `sources/base-system/systemd/src/locale/org.freedesktop.locale1.policy`
- **Purpose**: Polkit policy definitions for locale and keyboard mutation actions.
- **Important symbols/config**:
  - Actions: `set-locale`, `set-keyboard`.
  - Defaults `auth_admin_keep` for any/inactive/active.
  - `set-locale` implies `set-keyboard`.
- **Dependencies**: Polkit daemon + localed `bus_verify_polkit_async_full()` calls.
- **Integration role**: Central privilege gate for all mutating D-Bus methods.
- **Risks**:
  - Admin-keep may be too permissive for hardened environments (policy override concern).
- **Study notes**:
  - Implication relation reduces prompts when locale change also impacts keyboard.

### `sources/base-system/systemd/src/locale/org.freedesktop.locale1.service`
- **Purpose**: D-Bus activation descriptor linking bus name to systemd unit.
- **Important symbols/config**:
  - `Name=org.freedesktop.locale1`
  - `Exec=/bin/false` with `SystemdService=dbus-org.freedesktop.locale1.service` (systemd handles activation).
- **Dependencies**: D-Bus service activation + systemd unit aliasing.
- **Integration role**: Ensures bus activation spawns the managed systemd service rather than direct executable launch.
- **Risks**:
  - If systemd unit aliasing breaks, D-Bus activation fails even though descriptor exists.
- **Study notes**:
  - `/bin/false` is intentional in systemd-managed D-Bus service files.

### `sources/base-system/systemd/src/locale/test-localed-util.c`
- **Purpose**: Unit tests for locale fallback and keymap conversion behavior.
- **Important symbols/config**:
  - Tests: `find_language_fallback`, `find_converted_keymap`, `find_legacy_keymap`, bidirectional conversion tests.
  - Intro hook sets `SYSTEMD_KBD_MODEL_MAP` to test fixture path.
  - Some tests skip when keymaps are not installed.
- **Dependencies**: test framework macros, runtime keymap availability, mapping files.
- **Integration role**: Regression guard for conversion heuristics and fallback table usage.
- **Risks**:
  - Environment-dependent skips can mask regressions in minimal CI images.
  - Heuristic scoring behavior is tested by selected examples, not exhaustive combinations.
- **Study notes**:
  - Bug references in comments encode historical behavior requirements (`us,ru`/`ru` handling, no-variant bonus logic).

### `sources/base-system/systemd/src/locale/xkbcommon-util.c`
- **Purpose**: Runtime-dynamic bridge to libxkbcommon for validating X11 RMLVO combinations.
- **Important symbols/config**:
  - `dlopen_xkbcommon()` loads `libxkbcommon.so.0` and symbols lazily.
  - `verify_xkb_rmlvo()` compiles keymap from provided model/layout/variant/options; failure => invalid.
  - Internal logging callback prefixes `libxkbcommon:` messages.
- **Dependencies**: `sd-dlopen`, `dlfcn-util`, optional `HAVE_XKBCOMMON`.
- **Integration role**: Strengthens input validation in localed without hard runtime link requirement.
- **Risks**:
  - If library absent, callers may treat as unsupported and continue (reduced validation strictness).
- **Study notes**:
  - Validation is “compile test”, not semantic guarantee for user intent.

### `sources/base-system/systemd/src/locale/xkbcommon-util.h`
- **Purpose**: Interface and conditional stubs for xkbcommon validation helper.
- **Important symbols/config**:
  - Exposes dlsym prototypes when `HAVE_XKBCOMMON`.
  - Provides inline no-op `verify_xkb_rmlvo()` returning `0` when unavailable.
- **Dependencies**: compile-time `HAVE_XKBCOMMON`, `dlfcn-util`.
- **Integration role**: Lets localed code compile consistently across builds with/without xkbcommon.
- **Risks**:
  - No-op fallback can hide invalid keymaps on builds lacking xkbcommon runtime support.
- **Study notes**:
  - Pair with runtime notices in `x11_context_verify_and_warn()` to understand effective validation policy.

