# Research: sources/desktop/qtbase/src/platformsupport/input/shared/devicehandlerlist_p.h

Source group: `group-014510-5982f209866f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/platformsupport/input/shared/devicehandlerlist_p.h`
- **Purpose:** Small private template container for mapping input `deviceNode` strings to owning handler instances (`std::unique_ptr<Handler>`).
- **Important symbols/config:**
  - `QtInputSupport::DeviceHandlerList<Handler>`
  - `Device { QString deviceNode; std::unique_ptr<Handler> handler; }`
  - `add()`, `remove()`, `count()`, const `begin()/end()`
- **Dependencies:** Qt `QString`; STL `vector`, `unique_ptr`, `find_if`.
- **Integration role:** Reusable building block for evdev/input backends that need lifetime-safe handler registration/removal keyed by device path.
- **Risks:** Linear lookup/removal (`O(n)`), duplicate `deviceNode` entries not prevented, no thread-safety.
- **Study notes:** `remove()` only erases first match; ownership semantics are strict RAII via `unique_ptr`.

### `sources/desktop/qtbase/src/platformsupport/input/shared/qevdevutil.cpp`
- **Purpose:** Parses evdev plugin specification strings into device paths and remaining option spec.
- **Important symbols/config:**
  - `QEvdevUtil::parseSpecification(const QString&)`
  - `/dev/...` tokens treated as device nodes.
  - On VxWorks, `/input/...` also treated as device nodes (`#ifdef Q_OS_VXWORKS`).
- **Dependencies:** `qevdevutil_p.h`, Qt string utilities (`QStringView::split`, `Qt::StringLiterals`).
- **Integration role:** Normalizes backend config so callers can separately consume explicit device list and option string.
- **Risks:** Colon-splitting is simplistic (no escaping/quoting), preserves empty args behavior from `split`, device recognition is prefix-based only.
- **Study notes:** Reconstructs `spec` by appending non-device args then trimming trailing `:` via `chop(1)`.

### `sources/desktop/qtbase/src/platformsupport/input/shared/qevdevutil_p.h`
- **Purpose:** Private declaration for evdev spec parsing API and result structure.
- **Important symbols/config:**
  - `struct ParsedSpecification { QString spec; QStringList devices; QList<QStringView> args; }`
  - `parseSpecification(...)`
- **Dependencies:** Qt containers/strings (`QList`, `QStringList`, `QStringView`), private global header.
- **Integration role:** Shared contract used by multiple evdev input modules to interpret command-line/env plugin spec strings consistently.
- **Risks:** `args` uses `QStringView` slices; lifetime tied to original source string handling inside parser workflow.
- **Study notes:** Result carries both parsed products and raw split views, useful for downstream debugging/feature extension.

### `sources/desktop/qtbase/src/platformsupport/input/shared/qfdcontainer.cpp`
- **Purpose:** Implements safe fd reset/close for `QFdContainer`.
- **Important symbols/config:**
  - `QFdContainer::reset() noexcept`
  - Uses `qt_safe_close(m_fd)` when `m_fd >= 0`.
- **Dependencies:** `qfdcontainer_p.h`, Unix private helper `<private/qcore_unix_p.h>`.
- **Integration role:** Central close primitive used by RAII wrapper destructor and `reset(int)`.
- **Risks:** Unix-specific dependency path; correctness relies on `qt_safe_close` semantics.
- **Study notes:** Always returns to invalid sentinel `-1` after close attempt.

### `sources/desktop/qtbase/src/platformsupport/input/shared/qfdcontainer_p.h`
- **Purpose:** Move-disabled RAII wrapper for file descriptors in private input/platform code.
- **Important symbols/config:**
  - `class QFdContainer`
  - `Q_DISABLE_COPY_MOVE(QFdContainer)`
  - `get()`, `release()`, `reset()`, `reset(int)`
- **Dependencies:** Qt compiler/config/helper macros.
- **Integration role:** Prevents fd leaks and accidental copying in low-level input/device code.
- **Risks:** Move disabled means handoff must use `release()` explicitly; misuse can still leak if released fd not re-owned.
- **Study notes:** Destructor always calls `reset()`, making default behavior ownership-closing.

### `sources/desktop/qtbase/src/platformsupport/input/shared/qkeyboardmap_p.h`
- **Purpose:** Defines private keyboard-map binary structures, flags, and stream operators.
- **Important symbols/config:**
  - `QKeyboardMap::FileMagic = 0x514d4150` (`'QMAP'`)
  - `Mapping`, `Composing` structs
  - Enums: `Flags`, `System`, `Modifiers`
  - `toQtModifiers(quint8)` conversion helper
  - `QDataStream` `>>/<<` operators for `Mapping` and `Composing`
- **Dependencies:** Qt namespace/modifier enums, `QDataStream`.
- **Integration role:** Shared format contract for loading/saving keyboard map data and interpreting modifier/system action metadata.
- **Risks:** Binary layout/versioning sensitivity; serialization order must remain stable; `toQtModifiers` intentionally ignores some map bits (e.g., AltGr not mapped to a distinct Qt modifier here).
- **Study notes:** `System*` constants overlap conceptually with action headers (see `qkeycodeaction_p.h`) but are separate representations.

### `sources/desktop/qtbase/src/platformsupport/input/shared/qkeycodeaction_p.h`
- **Purpose:** Encodes special non-character key actions as strongly typed enum values.
- **Important symbols/config:**
  - `enum class QKeycodeAction`
  - Lock toggles (`CapsLock*`, `NumLock*`, `ScrollLock*`)
  - Console switching range (`SwitchConsoleFirst/Last/Mask`, `PreviousConsole`, `NextConsole`)
  - `Reboot`
- **Dependencies:** Qt config macros only.
- **Integration role:** Provides compact symbolic action space for key processing layers needing side effects beyond text/keycode emission.
- **Risks:** Magic numeric encoding requires strict agreement in producers/consumers; header guard name (`QVXKEYCODEACTION_H`) is legacy/mismatched to filename but harmless if unique.
- **Study notes:** Console-switch mask indicates lower bits are payload (console index).

### `sources/desktop/qtbase/src/platformsupport/input/shared/qoutputmapping.cpp`
- **Purpose:** Implements mapping from touch input device nodes to output/screen names, with default config-backed backend.
- **Important symbols/config:**
  - Global singleton pointer `s_outputMapping`
  - `QOutputMapping::get()` lazily creates `QDefaultOutputMapping`
  - `QDefaultOutputMapping::load()` reads JSON from env `QT_QPA_EGLFS_KMS_CONFIG`
  - Parses `outputs[]` entries for `touchDevice` + `name`
  - Stores mapping by canonicalized device path (`QFileInfo::canonicalFilePath`)
  - WebOS extension points under `#ifdef Q_OS_WEBOS`: `windowForDeviceNode`, `set(...)`
- **Dependencies:** Qt IO/JSON/types (`QFile`, `QJsonDocument`, `QVariantMap`, etc.).
- **Integration role:** Bridges EGLFS/KMS output config and touch backend routing so a touch device can target the right screen/window.
- **Risks:** Manual singleton lifetime management; no synchronization; failures are warning-logged and silently disable mapping; canonical path resolution depends on filesystem state.
- **Study notes:** Base-class `load()`/`screenNameForDeviceNode()` are null defaults, so callers must tolerate unmapped behavior.

### `sources/desktop/qtbase/src/platformsupport/input/shared/qoutputmapping_p.h`
- **Purpose:** Private interface for output-mapping strategy plus default implementation declaration.
- **Important symbols/config:**
  - `class QOutputMapping` virtual API: `load()`, `screenNameForDeviceNode(...)`, static `get()`
  - WebOS-only polymorphic API + injector `set(...)`
  - `class QDefaultOutputMapping` with `QHash<QString, QString> m_screenTable`
- **Dependencies:** Qt core types, private global header, forward `QWindow`.
- **Integration role:** Abstraction layer allowing platform-specific mapping logic while keeping input stack calls uniform.
- **Risks:** Raw-pointer singleton API encourages global mutable state; override contract is minimal and easy to under-specify.
- **Study notes:** Default implementation is intentionally lightweight and config-file-driven.

### `sources/desktop/qtbase/src/platformsupport/input/shared/qtouchfilter_p.h`
- **Purpose:** Inline 2D-state touch smoothing/prediction filter (Kalman-like) for position+velocity.
- **Important symbols/config:**
  - `QTouchFilter::initialize(pos, velocity)`
  - `QTouchFilter::update(pos, velocity, dT)`
  - Internal math types `vec2`, `mat2`; state/covariance matrices `x, A, P, Q, R, H`
- **Dependencies:** Only private Qt global header; math implemented locally.
- **Integration role:** Provides lightweight per-axis filtering primitive likely used in touch input processing to reduce jitter and stabilize motion.
- **Risks:** Matrix inverse has no determinant guard (possible numeric instability); typo in comment (`setp`); `H` is declared but effectively assumed identity in active correction path.
- **Study notes:** Prediction/correction is explicit and compact; correction branch with full `H` is present but commented out, documenting intended model extension path.

