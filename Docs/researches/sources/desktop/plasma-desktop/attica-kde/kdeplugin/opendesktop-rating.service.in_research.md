# Research: sources/desktop/plasma-desktop/attica-kde/kdeplugin/opendesktop-rating.service.in

Source group: `group-011766-9768cb63d142`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/attica-kde/kdeplugin/CMakeLists.txt`
- **Purpose**: Builds and installs the `attica_kde` KDE plugin module, wires logging category generation, and registers KAccounts provider/service metadata.
- **Important symbols/config**:
  - `TRANSLATION_DOMAIN="attica_kde_plugin"` for i18n extraction/runtime lookup.
  - `ecm_qt_declare_logging_category(... ATTICA_PLUGIN_LOG ...)` generates `attica_plugin_debug.h`.
  - `add_library(attica_kde MODULE ...)` creates a Qt plugin-style module, not a shared ABI library.
  - `kaccounts_add_provider(opendesktop.provider.in)` and `kaccounts_add_service(opendesktop-rating.service.in)` integrate account metadata into system install.
- **Dependencies**:
  - Qt: `Widgets`, `Xml`.
  - KDE Frameworks: `KIOWidgets`, `KCMUtils`, `Attica`, `I18n`, `Service`.
  - Accounts stack: `KAccounts6`, `${ACCOUNTSQT_LIBRARIES}`.
- **Integration role**: Build glue between Attica runtime behavior (`kdeplatformdependent.cpp`) and desktop account/auth infrastructure.
- **Risks**:
  - Depends on AccountsQt/KAccounts include/lib variables being correctly discovered.
  - Plugin install path (`${KDE_INSTALL_PLUGINDIR}`) must match runtime plugin discovery.
- **Study notes**:
  - Check top-level `find_package`/ECM setup for where `ACCOUNTSQT_*` is defined.
  - Confirm plugin IID (`org.kde.attica-kde`) matches runtime lookup expectations.

### `sources/desktop/plasma-desktop/attica-kde/kdeplugin/Messages.sh`
- **Purpose**: Extracts translatable strings from `*.cpp` into `attica_kde_plugin.pot`.
- **Important symbols/config**:
  - Uses `$XGETTEXT`.
  - Output path uses `$podir/attica_kde_plugin.pot`.
- **Dependencies**: KDE translation tooling environment (`XGETTEXT`, `podir`).
- **Integration role**: Part of KDE i18n pipeline for plugin-local strings.
- **Risks**:
  - Only scans `*.cpp`; strings in XML templates (`*.in`) rely on separate translation mechanisms.
- **Study notes**:
  - Verify whether provider/service `_name`/`_description` are handled via `kaccounts-providers` domain (they are declared there, not this pot).

### `sources/desktop/plasma-desktop/attica-kde/kdeplugin/kdeplatformdependent.cpp`
- **Purpose**: Concrete KDE implementation of Attica `PlatformDependentV3`: network I/O, OAuth bearer header injection, provider config persistence, and KAccounts token loading.
- **Important symbols/config**:
  - `KdePlatformDependent::KdePlatformDependent()`:
    - Opens `atticarc` via `KSharedConfig`.
    - Creates `QNetworkAccessManager` and `QNetworkDiskCache` under cache path `/attica`.
    - Sets max cache size to `storageInfo.bytesTotal() / 1000`.
    - Queues `loadAccessToken()` via `QMetaObject::invokeMethod(...QueuedConnection)`.
  - `addOAuthToRequest(...)`:
    - Adds `Authorization: Bearer <token>` when available.
    - Enables HTTP/2 (`Http2AllowedAttribute`).
    - Prefers cache for `/content/categories` under expiration-time condition.
  - Request methods `get/post/put/deleteResource` all route through `removeAuthFromRequest` + `addOAuthToRequest`.
  - Credential-facing API:
    - `saveCredentials()` opens `kcm_kaccounts` UI (does not save raw user/password directly).
    - `hasCredentials/loadCredentials/isReady` are token-based.
    - `askForCredentials` returns `false` (explicitly unimplemented path).
  - Provider file management stored in `atticarc` `General` group:
    - `providerFiles`, `disabledProviders`.
  - `loadAccessToken()`:
    - Uses `KAccounts::accountsManager()`.
    - Reads accounts of type `opendesktop-rating`.
    - Runs `KAccounts::GetCredentialsJob`; extracts `IdToken`; emits `readyChanged()` when found.
- **Dependencies**:
  - Qt: `QNetworkAccessManager`, `QNetworkRequest/Reply`, cache, storage info, event queue.
  - KDE: config/i18n/logging/KCM UI.
  - Accounts: `Accounts::Manager`, `KAccounts::Core`, `KAccounts::GetCredentialsJob`.
  - Attica plugin interface.
- **Integration role**:
  - Runtime bridge between Discover/Attica API calls and KDE account-based OpenDesktop OAuth.
  - Central point for auth token propagation into API requests.
- **Risks**:
  - Explicit FIXME: `QNetworkAccessManager` allocated with null parent and intentionally leaked.
  - `baseUrlFromRequest()` appears defective (builds `baseUrl` but returns `url`; formatting also appends raw port without `:`), and appears unused.
  - `const_cast` on request objects in `addOAuthToRequest/removeAuthFromRequest` is unnecessary and brittle style.
  - `m_passwords` member is unused in this source path.
  - `saveCredentials()` always returns `true` after opening KCM, regardless of user completion.
  - Potential multi-account ambiguity: code iterates all `opendesktop-rating` accounts; latest finished job effectively wins token value.
- **Study notes**:
  - Verify how Attica interprets `QNetworkRequest::User = ["no-auth-prompt","true"]`.
  - Confirm lifecycle/auto-start semantics of `KAccounts::GetCredentialsJob` in this framework version.
  - Track consumers of `readyChanged()` to understand startup race handling.

### `sources/desktop/plasma-desktop/attica-kde/kdeplugin/kdeplatformdependent.h`
- **Purpose**: Declares `Attica::KdePlatformDependent` plugin class implementing `PlatformDependentV3`.
- **Important symbols/config**:
  - `Q_PLUGIN_METADATA(IID "org.kde.attica-kde")` defines plugin identity.
  - Overrides full network and credential interface surface (`get/post/put/delete`, credential checks, readiness).
  - Private helpers: `addOAuthToRequest`, `removeAuthFromRequest`, `loadAccessToken`.
  - State: `m_config`, `m_accessManager`, `m_passwords`, `m_accessToken`.
- **Dependencies**:
  - Attica plugin interface header.
  - Qt core/network types.
  - KDE `KSharedConfig`.
- **Integration role**: ABI/API contract that enables dynamic plugin loading by Attica/KDE components.
- **Risks**:
  - `m_passwords` suggests legacy path not used by current token-centric flow.
  - Raw pointer `m_accessManager` ownership/lifetime is non-obvious from declaration.
- **Study notes**:
  - Compare with `PlatformDependentV3` expectations for auth prompts and credential storage behavior.

### `sources/desktop/plasma-desktop/attica-kde/kdeplugin/opendesktop-rating.service.in`
- **Purpose**: KAccounts service definition for OpenDesktop rating/comment capability.
- **Important symbols/config**:
  - `service id="opendesktop-rating"`, `type="opendesktop-rating"`.
  - Human text `_name` and `_description`.
  - `provider` links to `opendesktop`.
  - `translations` domain `kaccounts-providers`.
- **Dependencies**:
  - KAccounts service/provider infrastructure.
  - Matching provider id in `opendesktop.provider.in`.
- **Integration role**: Enables account subsystem to expose a concrete service used by token retrieval code (`accountList("opendesktop-rating")`).
- **Risks**:
  - ID/type mismatch with code expectations would break account discovery.
- **Study notes**:
  - Keep `id/type` stable; C++ lookup hardcodes `opendesktop-rating`.

### `sources/desktop/plasma-desktop/attica-kde/kdeplugin/opendesktop.provider.in`
- **Purpose**: KAccounts provider template for OpenDesktop OAuth2 configuration.
- **Important symbols/config**:
  - Provider id: `opendesktop`.
  - Domain match: `.*opendesktop\.org`.
  - OAuth2 `web_server` mechanism with:
    - Host `id.opendesktop.org`
    - Paths `oauth/authorize`, `oauth/token`
    - Redirect URI `http://localhost/oauth2callback`
    - Scope: `openid`, `profile`, `email`
    - Allowed schemes: `https`
    - `ClientId` and `ClientSecret` embedded in file.
- **Dependencies**:
  - Signon/KAccounts OAuth2 plugin handling this template structure.
  - Service file referencing this provider.
- **Integration role**: Supplies account login flow parameters that eventually produce `IdToken` consumed in `loadAccessToken()`.
- **Risks**:
  - Embedded client secret is public in source/package; security model must assume non-confidential client credentials.
  - OAuth endpoint/redirect coupling: provider changes upstream can break login.
  - Scope/token field assumptions (`IdToken`) must match plugin output.
- **Study notes**:
  - Validate whether `IdToken` presence depends on OAuth plugin version (warning in C++ indicates historical incompatibility).
  - Confirm localhost redirect handling on all target desktop environments.

