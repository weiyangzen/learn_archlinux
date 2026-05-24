# Research: sources/desktop/plasma-workspace/libkmpris/dbus/org.freedesktop.DBus.Properties.xml

Source group: `group-012652-947b4baf2b69`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/libkmpris/dbus/org.freedesktop.DBus.Properties.xml`

- **Purpose**: Declares the standard D-Bus `org.freedesktop.DBus.Properties` interface used for generic property access (`Get`, `GetAll`, `Set`) and change notifications (`PropertiesChanged`).
- **Important symbols/configuration**:
  - Methods: `Get(s,s)->v`, `GetAll(s)->a{sv}`, `Set(s,s,v)`.
  - Signal: `PropertiesChanged(s, a{sv}, as)`.
  - Qt annotation: `org.qtproject.QtDBus.QtTypeName.Out0/Out1 = QVariantMap` maps `a{sv}` to Qt-friendly type.
- **Dependencies**:
  - Depends on D-Bus core property contract and variant/dictionary types.
  - QtDBus type binding via annotations.
- **Integration role**:
  - Common base interface for property-driven state sync; likely paired with MPRIS interfaces so clients can read/update properties and observe changes.
- **Risks**:
  - `a{sv}` / `v` typing mistakes can cause runtime marshaling failures.
  - Incorrect `PropertiesChanged` emission (missing/extra fields) can desync clients.
- **Study notes**:
  - Treat as protocol definition, not implementation.
  - Verify any generated/adapted code preserves exact argument order and signatures.

---

### `sources/desktop/plasma-workspace/libkmpris/dbus/org.mpris.MediaPlayer2.Player.xml`

- **Purpose**: Defines the MPRIS player-control interface (`org.mpris.MediaPlayer2.Player`) for transport actions, seeking, metadata/state properties, and position signaling.
- **Important symbols/configuration**:
  - Control methods: `Next`, `Previous`, `Pause`, `PlayPause`, `Stop`, `Play`.
  - Positioning: `Seek(x Offset)`, `SetPosition(o TrackId, x Position)`, `OpenUri(s Uri)`.
  - Key properties:
    - State/behavior: `PlaybackStatus`, `LoopStatus`, `Rate`, `Shuffle`.
    - Content: `Metadata(a{sv}, Qt type=QVariantMap)`.
    - Audio/time: `Volume`, `Position`.
    - Capability flags: `CanGoNext`, `CanGoPrevious`, `CanPlay`, `CanPause`, `CanSeek`, `CanControl`.
  - Signal: `Seeked(x Position)`.
  - Property annotations explicitly control `EmitsChangedSignal` behavior (`Position` and `CanControl` set `false`).
  - `tp:name-for-bindings` / `tp:type` supply binding-friendly names and semantic aliases.
- **Dependencies**:
  - MPRIS spec types on top of D-Bus primitives (`s`, `b`, `d`, `x`, `o`, `a{sv}`).
  - Telepathy extension namespace (`tp`) for metadata useful to binding generators.
  - QtDBus annotation for map conversion.
- **Integration role**:
  - Main runtime contract between media players and desktop consumers (taskbar/media controls/applets/shortcuts).
  - Works with property polling + change signals for reactive UI.
- **Risks**:
  - Unit handling risk: seek/position is microseconds (`x`), easy to misconvert.
  - `SetPosition` correctness depends on `TrackId`; stale ID handling matters.
  - Mis-set `EmitsChangedSignal` semantics can produce stale UI or noisy updates.
  - `Metadata` key/value schema is loosely typed (`a{sv}`), so key consistency is critical.
- **Study notes**:
  - Distinguish command methods (imperative) vs. properties (state snapshot).
  - Check consumer behavior around `Position`: since property change signal is disabled, clients should use `Seeked` or periodic reads.

---

### `sources/desktop/plasma-workspace/libkmpris/dbus/org.mpris.MediaPlayer2.xml`

- **Purpose**: Defines the root MPRIS identity/capability interface (`org.mpris.MediaPlayer2`) for app-level actions and advertised features.
- **Important symbols/configuration**:
  - Methods: `Raise`, `Quit`.
  - Properties:
    - Capability/control: `CanQuit`, `CanSetFullscreen`, `CanRaise`, `HasTrackList`.
    - State/identity: `Fullscreen`, `Identity`, `DesktopEntry`.
    - Format support: `SupportedUriSchemes`, `SupportedMimeTypes`.
  - Interface-level annotation: `org.freedesktop.DBus.Property.EmitsChangedSignal=true` (default property change behavior).
- **Dependencies**:
  - MPRIS base interface spec over D-Bus.
  - `tp:name-for-bindings` metadata for generated bindings.
- **Integration role**:
  - Discovery and capability negotiation surface before/alongside player controls.
  - Helps shells/clients decide which UI actions to enable (quit/raise/fullscreen/tracklist).
- **Risks**:
  - Incorrect capability flags can expose nonfunctional controls.
  - `DesktopEntry`/`Identity` inconsistencies may affect launcher/window association.
  - Declared URI/MIME support must match real playback support to avoid failed opens.
- **Study notes**:
  - This interface is descriptive/capability-oriented; actual playback commands live in `.Player`.
  - In implementation review, cross-check property values against real runtime feature support.

