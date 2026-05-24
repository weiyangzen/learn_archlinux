# Research: sources/desktop/sddm/docs/ARCHITECTURE.md

Source group: `group-017531-547f62da120e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/sddm/docs/ARCHITECTURE.md`

**Purpose**
- High-level split of SDDM into two subsystems: `daemon` (backend) and `greeter` (frontend).
- Defines responsibility boundaries rather than implementation details.

**Important Symbols / Configuration**
- Conceptual components: `daemon`, `greeter`.
- Daemon responsibility areas listed: lifecycle, seat, display, authentication, power.
- Greeter implementation direction: QtQuick-based UI; links to theming docs/wiki.

**Dependencies**
- Greeter depends on QtQuick for UI layer.
- Implicit backend/frontend IPC boundary is suggested but not described here.

**Integration Role**
- Serves as architecture entry point for contributors: where features should live (backend control vs frontend presentation).
- Frames later docs like theming as frontend-specific.

**Risks / Gaps**
- Very sparse; no class/module mapping, no data/control-flow diagram.
- No explicit protocol/security notes between greeter and daemon.
- Responsibility overlap risk (e.g., power/auth calls initiated in greeter but executed by daemon) is not explained here.

**Study Notes**
- Use this file as a scope map only; pair it with theming and code-level docs for actionable implementation details.
- Follow-up needed for how auth/display/power responsibilities are concretely implemented.

---

## `sources/desktop/sddm/docs/THEMING.md`

**Purpose**
- Practical guide for building SDDM themes with QtQuick and SDDM-provided components/models.
- Documents the greeter-side API surface exposed to themes.

**Important Symbols / Configuration**
- Theme runtime:
- Default greeter is Qt5; override via `QtVersion` in `metadata.desktop` (e.g., `QtVersion=6` => `sddm-greeter-qt6`).
- Proxy context object: `sddm`
- Properties: `hostName`, `canPowerOff`, `canReboot`, `canSuspend`, `canHibernate`, `canHybridSleep`.
- Methods: `powerOff()`, `reboot()`, `suspend()`, `hibernate()`, `hybridSleep()`, `login(user, password, sessionIndex)`.
- Signals: `loginFailed()`, `loginSucceeded()`.
- Models:
- `screenModel`: screen `name`, `geometry`, `primary`, `geometry(index)` with `-1` = united geometry.
- `sessionModel`: parsed from `/usr/share/xsessions`; fields `file`, `name`, `exec`, `comment`, plus `lastIndex`.
- `userModel`: sourced from `getpwent()`; fields `name`, `realName`, `homeDir`, `icon`; plus `lastIndex`, `lastUser`; filtered by `MinimumUid`.

**Dependencies**
- QtQuick framework and SDDM custom QML components.
- Session discovery depends on desktop entry files in `/usr/share/xsessions`.
- User discovery depends on system user database (`getpwent()`).
- Capability/action calls go through local socket to daemon.
- Testing references `sddm-greeter --test`, `sddm --test-mode`, and Xephyr/Xorg constraints for older stacks.

**Integration Role**
- Primary contract between theme QML and system behavior.
- Bridges UI controls to daemon actions through proxy methods and model-bound views.
- Defines how themes remain declarative while relying on backend execution for privileged operations.

**Risks / Caveats**
- Test mode intentionally disables real side effects (login/power), so behavior parity risk exists.
- Qt version mismatch (`QtVersion` metadata vs installed greeter) can break themes.
- `sessionIndex`/model index assumptions can cause wrong session/user selection if model ordering changes.
- User visibility depends on `MinimumUid`, potentially hiding expected accounts.

**Study Notes**
- Treat `sddm` object and the three models as the core stable API for themes.
- Validate theme logic under both normal and test modes; confirm behavior on multi-monitor setups and non-default `MinimumUid`.
- Pay attention to signal-driven login flow (`loginSucceeded`/`loginFailed`) for robust UI state handling.

