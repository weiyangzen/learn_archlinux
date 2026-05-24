# Research: sources/desktop/plasma-workspace/runners/services/autotests/fixtures/org.libreoffice.LibreOffice.impress.desktop

Source group: `group-013128-8ce95897905f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `Alacritty.desktop`
- **Purpose:** Test fixture for a standard terminal app desktop entry with one action (`New`).
- **Important symbols/config:** `Type=Application`, `Exec=alacritty`, `Categories=...TerminalEmulator`, `Actions=New`, `[Desktop Action New]`.
- **Dependencies:** Desktop-entry parser, action-group parsing, executable name tokenization.
- **Integration role:** Exercises service runner indexing of name/generic/comment/categories plus action exposure.
- **Risks:** If tests execute commands instead of only parsing, `alacritty` may not exist in CI.
- **Study notes:** Useful baseline for “normal KDE/GNOME-neutral app + action” behavior.

### `Set Resolution 2560x1440.desktop`
- **Purpose:** Fixture for command-like launcher entries with highly specific `Exec`.
- **Important symbols/config:** `Exec=kscreen-doctor output.DP-3.mode.2560x1440@165`, minimal metadata, `StartupNotify=true`.
- **Dependencies:** `kscreen-doctor` command pattern parsing; handling of punctuation-heavy exec args.
- **Integration role:** Likely validates search matching/ranking for numeric resolution strings and exact command apps.
- **Risks:** Display connector (`DP-3`) and mode string are machine-specific if accidentally executed.
- **Study notes:** Good edge case for tokenizer behavior around `.` `@` and numeric tokens.

### `Set Resolution 3440x1440.desktop`
- **Purpose:** Companion fixture to compare/contrast similar entries differing only in resolution token.
- **Important symbols/config:** `Exec=...3440x1440@165`, distinct `Icon`, same overall shape as previous file.
- **Dependencies:** Same as above; differentiating near-duplicate entries.
- **Integration role:** Likely used to test disambiguation/ranking between closely related services.
- **Risks:** Near-duplicate metadata can produce nondeterministic ordering if scoring is unstable.
- **Study notes:** Pairwise fixture with 2560x1440 entry for precision tests.

### `audacity.desktop`
- **Purpose:** Fixture for multimedia app with long keyword and MIME lists.
- **Important symbols/config:** `Exec=env ... true %F` (safe no-op style), rich `Keywords`, broad `MimeType`.
- **Dependencies:** Field-code handling (`%F`), env-prefix exec parsing, MIME/keyword indexing.
- **Integration role:** Tests metadata-heavy ranking and parser robustness with long semicolon lists.
- **Risks:** Missing trailing semicolon in `MimeType` list may reveal strict/lenient parser differences.
- **Study notes:** `Exec` intentionally avoids launching real app, suggesting parse-only/autotest-safe design.

### `code-oss.desktop`
- **Purpose:** Fixture for IDE-like app with action declaration and dev-oriented categories.
- **Important symbols/config:** `Exec=code-oss %F`, `Actions=new-empty-window;`, `Keywords=vscode`.
- **Dependencies:** Action-key recognition even without explicit action section in this file.
- **Integration role:** Tests search aliasing via keywords and workspace MIME association.
- **Risks:** Declared action may be unresolved in strict validators if action group absent.
- **Study notes:** Good for testing brand-vs-generic matching (“Code”, “Text Editor”, “vscode”).

### `code_code.desktop`
- **Purpose:** Fixture representing Snap-packaged VS Code entry.
- **Important symbols/config:** `X-SnapInstanceName`, `X-SnapAppName`, `Exec=env BAMF_DESKTOP_FILE_HINT=... /snap/bin/code ... %F`.
- **Dependencies:** Snap-specific metadata tolerance, env-wrapped exec parsing, path-based icon handling.
- **Integration role:** Validates service runner behavior with distro packaging overlays and nonstandard keys.
- **Risks:** Hardcoded snap revision path in `Icon` can go stale; brittle if tests assert literal paths.
- **Study notes:** Important packaging-variant counterpart to `code-oss.desktop`.

### `com.belmoussaoui.ashpd.demo.desktop`
- **Purpose:** Fixture for Flatpak + DBusActivatable app.
- **Important symbols/config:** Flatpak `Exec`, `DBusActivatable=true`, `X-Flatpak=...`, GTK/GNOME categories.
- **Dependencies:** Flatpak command pattern parsing, DBus activatable flag handling.
- **Integration role:** Tests cross-ecosystem app entries (non-KDE, portal demo) in service indexing.
- **Risks:** `Exec` is long and argument-dense; parsers that split naively may mis-handle.
- **Study notes:** Useful to verify runner neutrality across packaging/runtime systems.

### `google-chrome.desktop`
- **Purpose:** Fixture for browser app with Unity-style shortcut groups.
- **Important symbols/config:** `Exec=... %U`, `X-Ayatana-Desktop-Shortcuts`, `[NewWindow Shortcut Group]`, `[NewIncognito Shortcut Group]`.
- **Dependencies:** Support for legacy shortcut-group format (not KDE `[Desktop Action ...]` form).
- **Integration role:** Tests whether runner imports alternative action conventions and URL-handler MIME schemes.
- **Risks:** If action parsing assumes KDE action sections only, shortcuts may be ignored.
- **Study notes:** Good compatibility probe for desktop-entry dialect differences.

### `kdesystemsettings.desktop`
- **Purpose:** Fixture for KDE System Settings variant hidden in KDE sessions.
- **Important symbols/config:** `NotShowIn=KDE;`, `Exec=systemsettings`, KDE categories, DBus startup type.
- **Dependencies:** Desktop-environment visibility filtering logic.
- **Integration role:** Likely checks that hidden/nonvisible entries are filtered or deprioritized correctly.
- **Risks:** Behavior depends on test harness’ simulated desktop environment.
- **Study notes:** Name collides conceptually with other system-settings fixtures; useful for filtering tests.

### `org.gimp.GIMP.desktop`
- **Purpose:** Heavy Flatpak graphics app fixture with very large MIME coverage.
- **Important symbols/config:** Flatpak `Exec` with `@@u %U @@`, extensive `MimeType`, `StartupWMClass`, `X-Flatpak-*`.
- **Dependencies:** Robust parser for long lines/lists, file-forwarding token handling.
- **Integration role:** Stress-tests indexing performance and correctness on metadata-rich entries.
- **Risks:** Long MIME lists can expose truncation/overflow or tokenizer regressions.
- **Study notes:** Representative “maximal metadata” case.

### `org.kde.discover.desktop`
- **Purpose:** KDE software-center fixture with one declared action (`Updates`).
- **Important symbols/config:** `Exec=plasma-discover %F`, `Actions=Updates;`, `SingleMainWindow=true`, rich `Keywords`.
- **Dependencies:** KDE app metadata parsing, action list recognition.
- **Integration role:** Tests software-management app discoverability via broad package-related terms.
- **Risks:** Action section not shown here; strict action resolution may differ.
- **Study notes:** Strong keyword-density example for search relevance behavior.

### `org.kde.dolphin.desktop`
- **Purpose:** KDE file manager fixture.
- **Important symbols/config:** `Exec=dolphin %u`, `MimeType=inode/directory`, `X-KDE-Shortcuts=Meta+E`, DBus service name.
- **Dependencies:** URI placeholder handling (`%u`), shortcut metadata parsing.
- **Integration role:** Baseline KDE core app fixture for category/name/comment/keyword matching.
- **Risks:** Shortcut-related keys may be ignored by runner, causing expectation mismatch if tested.
- **Study notes:** Good reference for “well-formed KDE desktop file”.

### `org.kde.kate.desktop`
- **Purpose:** Text editor fixture with mixed file/directory MIME targets.
- **Important symbols/config:** `Exec=kate -b %U`, `X-KDE-HasTempFileOption=true`, `StartupWMClass`.
- **Dependencies:** Argument-bearing exec parsing, MIME and keyword indexing.
- **Integration role:** Tests developer/editor app ranking against terms like `code`, `programming`.
- **Risks:** `%U` plus extra flag ordering can break simplistic exec token parsers.
- **Study notes:** Useful contrast to VS Code fixtures.

### `org.kde.konsole.desktop`
- **Purpose:** Terminal fixture with two explicit desktop actions.
- **Important symbols/config:** `Actions=NewWindow;NewTab;`, action sections, `X-KDE-AuthorizeAction=shell_access`.
- **Dependencies:** Action-section parsing, security/authorization key tolerance.
- **Integration role:** Exercises multi-action extraction and terminal keyword relevance.
- **Risks:** If tests run commands, action execs may launch windows and cause side effects.
- **Study notes:** Primary action-rich KDE fixture.

### `org.kde.kpat.desktop`
- **Purpose:** Game fixture with safe test-style exec.
- **Important symbols/config:** `Exec=true -qwindowtitle %c %u`, game categories, DBus service name.
- **Dependencies:** Placeholder parsing (`%c`, `%u`) even when command is stubbed.
- **Integration role:** Verifies app metadata handling independent of real binary availability.
- **Risks:** Stub exec diverges from real-world launch semantics.
- **Study notes:** Pattern indicates deliberate non-launching fixture strategy.

### `org.kde.palapeli.desktop`
- **Purpose:** KDE game fixture for puzzle MIME/app matching.
- **Important symbols/config:** `Exec=palapeli %u`, `MimeType=application/x-palapeli-puzzle`.
- **Dependencies:** URI placeholder parsing and specialized MIME indexing.
- **Integration role:** Adds non-system, non-dev category coverage.
- **Risks:** Narrow metadata may rank unpredictably if query terms are sparse.
- **Study notes:** Lightweight complementary KDE app fixture.

### `org.kde.plasma-welcome.desktop`
- **Purpose:** KDE onboarding/welcome app fixture.
- **Important symbols/config:** `OnlyShowIn=KDE;`, `SingleMainWindow=true`, onboarding-related `Keywords`.
- **Dependencies:** Desktop-environment filtering, keyword indexing.
- **Integration role:** Tests visibility constraints plus discoverability via onboarding terms.
- **Risks:** Hidden outside KDE environment; tests must control environment assumptions.
- **Study notes:** Similar visibility semantics to other `OnlyShowIn` fixtures.

### `org.kde.plasma.emojier.desktop`
- **Purpose:** Utility fixture for emoji selector with shortcut metadata.
- **Important symbols/config:** `Exec=plasma-emojier`, `X-KDE-Shortcuts=...`, `OnlyShowIn=KDE;`.
- **Dependencies:** Multi-shortcut value parsing, KDE-only visibility logic.
- **Integration role:** Tests keyword-heavy utility app indexing (unicode/symbol/emoji vocabulary).
- **Risks:** Complex shortcut string may expose delimiter parsing bugs.
- **Study notes:** Good lexical testbed for symbol-related search terms.

### `org.kde.rkward.desktop`
- **Purpose:** Scientific/statistical app fixture.
- **Important symbols/config:** `Exec=rkward --autoreuse %F`, science categories, R-related MIME/keywords.
- **Dependencies:** Flag + placeholder exec parsing, MIME recognition for domain-specific file types.
- **Integration role:** Expands coverage into scientific apps with KDE metadata.
- **Risks:** Mixed licensing/header style (GPL notice) is atypical among CC0 fixtures, may affect fixture management conventions.
- **Study notes:** Useful niche-domain search relevance case.

### `org.kde.systemsettings.desktop`
- **Purpose:** System Settings fixture intentionally decoupling `Name` from `Exec` prefix.
- **Important symbols/config:** `Exec=someprefix_systemsettings` with comment stating test intent, `OnlyShowIn=KDE;`.
- **Dependencies:** Matching logic that should not overfit to exec-prefix heuristics.
- **Integration role:** Likely regression fixture for name-vs-exec scoring behavior.
- **Risks:** If ranker overweights exec token starts, this fixture should catch it.
- **Study notes:** Explicitly documents its own test objective in-file.

### `org.kde.virtthings.desktop`
- **Purpose:** Synthetic KDE settings-like fixture with distinct name.
- **Important symbols/config:** `Exec=virtthings`, settings-style categories and icon, `OnlyShowIn=KDE;`.
- **Dependencies:** Generic parser behavior; no special keys beyond KDE visibility/startup.
- **Integration role:** Likely used as distractor/neighbor in ranking tests against system settings and virt-manager.
- **Risks:** Artificial app may create ambiguous expectations if test query terms are broad (`virt`, `system`).
- **Study notes:** Appears intentionally constructed for search competition scenarios.

### `org.kde.yakuake.desktop`
- **Purpose:** Drop-down terminal fixture.
- **Important symbols/config:** Terminal-emulator categories plus extra `DummyCategory`, DBus service name.
- **Dependencies:** Category and keyword indexing; tolerance for nonstandard category entries.
- **Integration role:** Tests terminal app search with alternative branding (`Yakuake` vs `terminal`).
- **Risks:** `DummyCategory` may fail strict category validation in rigid parsers.
- **Study notes:** Good robustness case for lenient category handling.

### `org.libreoffice.LibreOffice.impress.desktop`
- **Purpose:** Flatpak office-suite component fixture with extensive MIME/protocol metadata.
- **Important symbols/config:** Flatpak `Exec` with forwarding, long office `MimeType` list, `Keywords`, `Actions=NewDocument`, protocol keys.
- **Dependencies:** Long-field parsing, Flatpak argument parsing, action recognition.
- **Integration role:** Stress and relevance fixture for office/presentation queries and document associations.
- **Risks:** Extremely long MIME line may surface parser limits; action section not included here.
- **Study notes:** Another “maximal metadata” case, complementary to GIMP.

### `virt-manager.desktop`
- **Purpose:** Minimal virtualization manager fixture.
- **Important symbols/config:** `Exec=virt-manager`, `Categories=System`, concise name/comment.
- **Dependencies:** Basic desktop entry parsing only.
- **Integration role:** Baseline competitor for “virt*” searches versus synthetic `virtthings`.
- **Risks:** Sparse metadata can make ranking sensitive to name tokenization and exact query matching.
- **Study notes:** Useful control entry for simple, real-world app descriptors.

