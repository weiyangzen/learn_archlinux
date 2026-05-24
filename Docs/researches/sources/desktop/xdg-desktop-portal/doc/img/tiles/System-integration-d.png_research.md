# Research: sources/desktop/xdg-desktop-portal/doc/img/tiles/System-integration-d.png

Source group: `group-017747-89f7f7a0d8d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `APIs-d.png`
- **Purpose:** Dark-theme tile for the “API Reference” card.
- **Important symbols/config:** `-d` suffix (dark variant); PNG RGBA `230x140`.
- **Dependencies/integration:** Referenced in `doc/for-app-developers.rst` via `.. image:: _static/img/tiles/APIs-d.png`, `:class: only-dark`, `:target: api-reference.html`.
- **Risks/study notes:** Must stay paired with `APIs-l.png` and keep identical dimensions/style envelope.

### `APIs-l.png`
- **Purpose:** Light-theme tile for the “API Reference” card.
- **Important symbols/config:** `-l` suffix (light variant); PNG RGBA `230x140`.
- **Dependencies/integration:** `doc/for-app-developers.rst`, `:class: only-light`, `:target: api-reference.html`.
- **Risks/study notes:** Pairing/size drift vs `APIs-d.png` can break visual consistency.

### `Architecture-d.png`
- **Purpose:** Dark-theme tile for contributor “Architecture”.
- **Important symbols/config:** dark variant naming; PNG RGBA `230x140`.
- **Dependencies/integration:** `doc/for-contributors.rst`, only-dark image, target `architecture.html`.
- **Risks/study notes:** Keep semantic match with architecture page when docs are restructured.

### `Architecture-l.png`
- **Purpose:** Light-theme tile for contributor “Architecture”.
- **Important symbols/config:** light variant naming; PNG RGBA `230x140`.
- **Dependencies/integration:** `doc/for-contributors.rst`, only-light image, target `architecture.html`.
- **Risks/study notes:** Maintain tight pairing with `Architecture-d.png`.

### `Backend-d.png`
- **Purpose:** Dark-theme tile for “Writing a New Backend”.
- **Important symbols/config:** dark variant; PNG RGBA `230x140`.
- **Dependencies/integration:** `doc/for-desktop-developers.rst`, `:class: only-dark`, target `writing-a-new-backend.html`.
- **Risks/study notes:** Out-of-sync tile naming or target path changes break card navigation.

### `Backend-l.png`
- **Purpose:** Light-theme tile for “Writing a New Backend”.
- **Important symbols/config:** light variant; PNG RGBA `230x140`.
- **Dependencies/integration:** `doc/for-desktop-developers.rst`, `:class: only-light`, target `writing-a-new-backend.html`.
- **Risks/study notes:** Must stay visually/semantically paired with `Backend-d.png`.

### `Bmon-d.png`
- **Purpose:** Dark-theme tile for “Background Apps Monitor”.
- **Important symbols/config:** dark variant; PNG RGBA `230x140`.
- **Dependencies/integration:** `doc/for-desktop-developers.rst`, only-dark, target `doc-org.freedesktop.background.Monitor.html`.
- **Risks/study notes:** Long target slug is brittle if page naming changes.

### `Bmon-l.png`
- **Purpose:** Light-theme tile for “Background Apps Monitor”.
- **Important symbols/config:** light variant; PNG RGBA `230x140`.
- **Dependencies/integration:** `doc/for-desktop-developers.rst`, only-light, target `doc-org.freedesktop.background.Monitor.html`.
- **Risks/study notes:** Keep pair consistency with `Bmon-d.png`.

### `Building-running-d.png`
- **Purpose:** Dark-theme tile for “Building and Running”.
- **Important symbols/config:** dark variant; PNG RGBA `230x140`.
- **Dependencies/integration:** `doc/for-contributors.rst`, only-dark, target `building-and-running.html`.
- **Risks/study notes:** Contributor onboarding relies on this card being linked correctly.

### `Building-running-l.png`
- **Purpose:** Light-theme tile for “Building and Running”.
- **Important symbols/config:** light variant; PNG RGBA `230x140`.
- **Dependencies/integration:** `doc/for-contributors.rst`, only-light, target `building-and-running.html`.
- **Risks/study notes:** Keep in sync with `Building-running-d.png`.

### `Config-d.png`
- **Purpose:** Dark-theme tile for “Configuration File”.
- **Important symbols/config:** dark variant; PNG RGBA `230x140`.
- **Dependencies/integration:** `doc/for-desktop-developers.rst`, only-dark, target `configuration-file.html`.
- **Risks/study notes:** Desynchronization with `Config-l.png` causes inconsistent tiled TOC.

### `Config-l.png`
- **Purpose:** Light-theme tile for “Configuration File”.
- **Important symbols/config:** light variant; PNG RGBA `230x140`.
- **Dependencies/integration:** `doc/for-desktop-developers.rst`, only-light, target `configuration-file.html`.
- **Risks/study notes:** Must track same semantic scope as dark variant.

### `Dbus-d.png`
- **Purpose:** Dark-theme tile for “Backend D-BUS Interfaces”.
- **Important symbols/config:** dark variant; PNG RGBA `230x140`.
- **Dependencies/integration:** `doc/for-desktop-developers.rst`, only-dark, target `impl-dbus-interfaces.html`.
- **Risks/study notes:** D-Bus docs are central; broken tile link impairs discoverability.

### `Dbus-l.png`
- **Purpose:** Light-theme tile for “Backend D-BUS Interfaces”.
- **Important symbols/config:** light variant; PNG RGBA `230x140`.
- **Dependencies/integration:** `doc/for-desktop-developers.rst`, only-light, target `impl-dbus-interfaces.html`.
- **Risks/study notes:** Keep paired with `Dbus-d.png` and current target path.

### `Icons-d.png`
- **Purpose:** Dark-theme tile for “Icons” convention page.
- **Important symbols/config:** dark variant; PNG RGBA `230x140`.
- **Dependencies/integration:** `doc/common-conventions.rst`, only-dark, target `icons.html`.
- **Risks/study notes:** Any rename of conventions pages requires tile target updates.

### `Icons-l.png`
- **Purpose:** Light-theme tile for “Icons” convention page.
- **Important symbols/config:** light variant; PNG RGBA `230x140`.
- **Dependencies/integration:** `doc/common-conventions.rst`, only-light, target `icons.html`.
- **Risks/study notes:** Keep pair coherence with `Icons-d.png`.

### `Libraries-d.png`
- **Purpose:** Dark-theme tile for “Convenience Libraries”.
- **Important symbols/config:** dark variant; PNG RGBA `230x140`.
- **Dependencies/integration:** `doc/for-app-developers.rst`, only-dark, target `convenience-libraries.html`.
- **Risks/study notes:** App-dev landing page depends on clear tile-topic mapping.

### `Libraries-l.png`
- **Purpose:** Light-theme tile for “Convenience Libraries”.
- **Important symbols/config:** light variant; PNG RGBA `230x140`.
- **Dependencies/integration:** `doc/for-app-developers.rst`, only-light, target `convenience-libraries.html`.
- **Risks/study notes:** Pair mismatch with dark variant is common regression class.

### `Pull-request-d.png`
- **Purpose:** Dark-theme tile for contributor PR-related topics.
- **Important symbols/config:** dark variant; PNG RGBA `230x140`.
- **Dependencies/integration:** `doc/for-contributors.rst` used for both `pull-requests.html` and `merge-requirements.html` cards.
- **Risks/study notes:** Shared artwork across two cards means semantic overloading; changes affect both sections.

### `Pull-request-l.png`
- **Purpose:** Light-theme tile for contributor PR-related topics.
- **Important symbols/config:** light variant; PNG RGBA `230x140`.
- **Dependencies/integration:** Same dual use as dark variant in `doc/for-contributors.rst` (pull requests + merge requirements).
- **Risks/study notes:** Dual-target reuse is intentional but can confuse if iconography is too specific.

### `Reasons-d.png`
- **Purpose:** Dark-theme tile for “Reasons to Use Portals”.
- **Important symbols/config:** dark variant; PNG RGBA `230x140`.
- **Dependencies/integration:** `doc/for-app-developers.rst`, only-dark, target `reasons-to-use-portals.html`.
- **Risks/study notes:** Ensure topic remains aligned with intro narrative for app developers.

### `Reasons-l.png`
- **Purpose:** Light-theme tile for “Reasons to Use Portals”.
- **Important symbols/config:** light variant; PNG RGBA `230x140`.
- **Dependencies/integration:** `doc/for-app-developers.rst`, only-light, target `reasons-to-use-portals.html`.
- **Risks/study notes:** Keep synchronized with `Reasons-d.png`.

### `Request-d.png`
- **Purpose:** Dark-theme tile for “Requests” convention page.
- **Important symbols/config:** dark variant; PNG RGBA `230x140`.
- **Dependencies/integration:** `doc/common-conventions.rst`, only-dark, target `requests.html`.
- **Risks/study notes:** Request/session terminology pages are tightly related; mislinked card harms learning flow.

### `Request-l.png`
- **Purpose:** Light-theme tile for “Requests” convention page.
- **Important symbols/config:** light variant; PNG RGBA `230x140`.
- **Dependencies/integration:** `doc/common-conventions.rst`, only-light, target `requests.html`.
- **Risks/study notes:** Pair with `Request-d.png` should remain dimension/content compatible.

### `Sessions-d.png`
- **Purpose:** Dark-theme tile for “Sessions” convention page.
- **Important symbols/config:** dark variant; PNG RGBA `230x140`.
- **Dependencies/integration:** `doc/common-conventions.rst`, only-dark, target `sessions.html`.
- **Risks/study notes:** Session semantics are core to portal API behavior; keep card visible/correct.

### `Sessions-l.png`
- **Purpose:** Light-theme tile for “Sessions” convention page.
- **Important symbols/config:** light variant; PNG RGBA `230x140`.
- **Dependencies/integration:** `doc/common-conventions.rst`, only-light, target `sessions.html`.
- **Risks/study notes:** Maintain parity with `Sessions-d.png`.

### `System-integration-d.png`
- **Purpose:** Dark-theme tile for “System Integration”.
- **Important symbols/config:** dark variant; PNG RGBA `230x140`; detected extra profile/chunk markers (`sBIT`, raw APP1 profile text) unlike most other tiles.
- **Dependencies/integration:** `doc/for-desktop-developers.rst`, only-dark, target `system-integration.html`.
- **Risks/study notes:** Metadata inconsistency vs peer tiles can affect reproducible builds/asset normalization workflows.

### `System-integration-l.png`
- **Purpose:** Light-theme tile for “System Integration”.
- **Important symbols/config:** light variant; PNG RGBA `230x140`; same extra profile/chunk markers as dark pair.
- **Dependencies/integration:** `doc/for-desktop-developers.rst`, only-light, target `system-integration.html`.
- **Risks/study notes:** Candidate for metadata normalization if repo enforces deterministic binary assets.

### `Terminology-d.png`
- **Purpose:** Dark-theme tile for “Terminology” conventions.
- **Important symbols/config:** dark variant; PNG RGBA `230x140`.
- **Dependencies/integration:** `doc/common-conventions.rst`, only-dark, target `terminology.html`.
- **Risks/study notes:** Terminology is an entry concept; broken link has outsized docs UX impact.

### `Terminology-l.png`
- **Purpose:** Light-theme tile for “Terminology” conventions.
- **Important symbols/config:** light variant; PNG RGBA `230x140`.
- **Dependencies/integration:** `doc/common-conventions.rst`, only-light, target `terminology.html`.
- **Risks/study notes:** Keep pair consistency with dark variant and page naming.

### `Window-ids-d.png`
- **Purpose:** Dark-theme tile for “Window Identifiers”.
- **Important symbols/config:** dark variant; PNG RGBA `230x140`.
- **Dependencies/integration:** `doc/common-conventions.rst`, only-dark, target `window-identifiers.html`.
- **Risks/study notes:** Target slug includes hyphenated form; easy to break during renames.

### `Window-ids-l.png`
- **Purpose:** Light-theme tile for “Window Identifiers”.
- **Important symbols/config:** light variant; PNG RGBA `230x140`.
- **Dependencies/integration:** `doc/common-conventions.rst`, only-light, target `window-identifiers.html`.
- **Risks/study notes:** Maintain mapping parity with `Window-ids-d.png`.

---

**Cross-file study note:** this folder is a themed tiled-TOC asset set (`*-l` + `*-d`) consumed by Sphinx via `_static/img/tiles/*` with `only-light`/`only-dark`. Most files share identical technical shape (`230x140 RGBA, non-interlaced`), with `System-integration-*` being the notable metadata outlier.

