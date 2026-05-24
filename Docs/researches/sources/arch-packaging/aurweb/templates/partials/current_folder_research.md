# Folder Research: sources/arch-packaging/aurweb/templates/partials

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 15
- Recursive files: 37
- Direct child folders: 3

## Direct Child Folders

- `sources/arch-packaging/aurweb/templates/partials/account`
- `sources/arch-packaging/aurweb/templates/partials/package-maintainer`
- `sources/arch-packaging/aurweb/templates/partials/packages`

## Direct File Signals

### `sources/arch-packaging/aurweb/templates/partials/account_form.html`

- Status: `OK`
- Renders the full account create/update form used by aurweb. A single template handles both flows through `form_type` (notably `"UpdateAccount"` vs new-account behavior).
- - Form-level inputs: `Action`, `U`, `T`, `S`, `J`, `E`, `H`, `BE`, `R`, `HP`, `I`, `K`, `L`, `TZ`, `HDC`, `P`, `C`, `PK`, `CN`, `UN`, `ON`, `passwd`, `captcha`, `captcha_salt`.

### `sources/arch-packaging/aurweb/templates/partials/archdev-navbar.html`

- Status: `OK`
- Defines the AUR application-level navigation bar (inside the site body), with entries varying by authentication and credential level.
- - Auth/role gates:

### `sources/arch-packaging/aurweb/templates/partials/body.html`

- Status: `OK`
- Provides the core body container and composition slots: language switcher, app navbar, page content block, and footer.
- - Includes:

### `sources/arch-packaging/aurweb/templates/partials/comment_actions.html`

- Status: `OK`
- Renders per-comment moderation/action controls: delete, edit, pin/unpin, and undelete, based on comment state and user permissions.
- - Context symbols: `comment`, `request.url.path`, `creds`, `request.user.nonce`.

### `sources/arch-packaging/aurweb/templates/partials/comment_content.html`

- Status: `OK`
- Displays comment body content and applies deleted-state styling.
- - Computes CSS class:

### `sources/arch-packaging/aurweb/templates/partials/error.html`

- Status: `OK`
- Renders form or page error messages as a list, supporting both scalar messages and iterable groups.
- - Guard condition: `{% if errors %}`.

### `sources/arch-packaging/aurweb/templates/partials/footer.html`

- Status: `OK`
- Site footer for aurweb version provenance, issue reporting link, copyright notice, and legal disclaimer.
- - Version link uses `config.AURWEB_VERSION` and commit history URL.

### `sources/arch-packaging/aurweb/templates/partials/head.html`

- Status: `OK`
- Defines shared `<head>` section for aurweb pages: metadata include, CSS, favicon, RSS/opensearch links, JS, and dynamic title.
- - Includes `partials/meta.html`.

### `sources/arch-packaging/aurweb/templates/partials/layout.html`

- Status: `OK`
- Top-level HTML document wrapper for pages using aurweb partial composition.
- - Declares XHTML-style `<html>` attributes:

### `sources/arch-packaging/aurweb/templates/partials/meta.html`

- Status: `OK`
- Defines document character encoding metadata for rendered pages.
- - Single tag: `<meta http-equiv="Content-Type" content="text/html; charset=UTF-8">`.

### `sources/arch-packaging/aurweb/templates/partials/navbar.html`

- Status: `OK`
- Renders the global Arch Linux network navbar shown above AUR-specific content.
- - Wrapper IDs/classes: `archnavbar`, `anb-aur`, `archnavbarlogo`, `archnavbarmenu`, `archnavbarlist`.

### `sources/arch-packaging/aurweb/templates/partials/pager.html`

- Status: `OK`
- Reusable pagination/status widget for result lists.
- - Required inputs documented in-file:

### `sources/arch-packaging/aurweb/templates/partials/set_lang.html`

- Status: `OK`
- Language-selection control allowing users to switch UI locale while preserving current navigation context.
- - Form POST target: `/language`.

### `sources/arch-packaging/aurweb/templates/partials/statistics.html`

- Status: `OK`
- Shows user-specific maintenance statistics widget (maintained package count and out-of-date subset).
- - Data source: `bases = request.user.maintained_bases`.

### `sources/arch-packaging/aurweb/templates/partials/support.html`

- Status: `OK`
- Provides static support/help content for AUR users: request types, submission guidance, discussion channels, and bug-report routing.
- - Main sections:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
