# Research: sources/desktop/qtbase/src/plugins/platforminputcontexts/ibus/interfaces/org.freedesktop.IBus.InputContext.xml

Source group: `group-014549-ff2607055a62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/plugins/platforminputcontexts/ibus/interfaces/REUSE.toml`
- **Purpose:** Declares REUSE licensing metadata for files in this interfaces directory.
- **Important symbols/config:** `version = 1`; one `[[annotations]]` block targeting `["*.xml"]` with `precedence = "closest"`.
- **Licensing data:** Sets `SPDX-FileCopyrightText = "Copyright © 2011-2018 The KDE community"` and `SPDX-License-Identifier = "BSD-3-Clause"` for matching XML files.
- **Dependencies:** Depends on REUSE/SPDX tooling conventions, not runtime code.
- **Integration role:** Ensures generated/consumed D-Bus introspection XMLs carry machine-readable license attribution across QtBase compliance workflows.
- **Risks:** If XML files are moved/renamed outside this scope or precedence behavior changes, license scanning may miss intended attribution.
- **Study notes:** Verify whether any non-XML interface artifacts in this folder need explicit annotations.

## `sources/desktop/qtbase/src/plugins/platforminputcontexts/ibus/interfaces/org.freedesktop.IBus.InputContext.xml`
- **Purpose:** D-Bus introspection contract for a per-client IBus input context used by Qt’s IBus platform input context plugin.
- **Important symbols/config:** Interface `org.freedesktop.IBus.InputContext`; properties `ClientCommitPreedit` `(b)` and `ContentType` `(uu)` with Qt type annotations (`QIBusPropTypeClientCommitPreedit`, `QIBusPropTypeContentType`).
- **Key API surface:**  
  - Input/event methods: `ProcessKeyEvent`, `SetCursorLocation`, `SetCursorLocationRelative`, `FocusIn/Out`, `Reset`.  
  - Capability/state methods: `Enable/Disable/IsEnabled`, `SetCapabilities`, `SetEngine/GetEngine`, `Destroy`.  
  - Text-context methods/signals: `SetSurroundingText`, `RequireSurroundingText`, `DeleteSurroundingText`, preedit/aux/lookup-table update signals, `CommitText`, `ForwardKeyEvent`.
- **Dependencies:** D-Bus introspection schema; IBus daemon protocol; QtDBus custom type mapping for tuple/variant payloads.
- **Integration role:** Defines the runtime message boundary between Qt input method handling and IBus engine behavior, especially IME composition lifecycle and candidate UI synchronization.
- **Risks:** Heavy use of `variant` (`v`) and custom tuple types increases marshalling/type-mismatch risk; many asynchronous signals can create ordering/race issues (focus vs preedit updates); compatibility pressure if IBus behavior diverges.
- **Study notes:** Track how each `variant` payload is decoded in Qt code and whether there is defensive handling for unknown engine-specific payload shapes.

## `sources/desktop/qtbase/src/plugins/platforminputcontexts/ibus/interfaces/org.freedesktop.IBus.Portal.xml`
- **Purpose:** Minimal portal-facing IBus interface to create an input context object.
- **Important symbols/config:** Interface `org.freedesktop.IBus.Portal`; method `CreateInputContext(name: s) -> context: o`.
- **Dependencies:** D-Bus object-path semantics and whatever portal/broker service implements this interface.
- **Integration role:** Likely an alternate creation path for input contexts in sandboxed/portal-mediated environments, returning an object path consumed by client-side logic.
- **Risks:** Narrow API means behavior depends on external service guarantees; failure handling around context creation/object-path validity is critical.
- **Study notes:** Compare caller selection logic between direct bus interface and portal interface in surrounding plugin code.

## `sources/desktop/qtbase/src/plugins/platforminputcontexts/ibus/interfaces/org.freedesktop.IBus.xml`
- **Purpose:** D-Bus introspection contract for the top-level IBus service interface.
- **Important symbols/config:** Interface `org.freedesktop.IBus`; methods `GetAddress`, `CreateInputContext`, `RegisterComponent`, `ListEngines`, `ListActiveEngines`, `Exit`, `Ping`.
- **Dependencies:** IBus daemon service plus D-Bus variant/array-of-variant marshalling (`v`, `av`).
- **Integration role:** Provides service discovery/session setup (`GetAddress`), context creation, engine enumeration, and control/health operations used before or alongside `InputContext` interaction.
- **Risks:** Dynamic `variant` payloads and engine lists can be schema-fragile; `Exit(restart)` is sensitive control surface if accidentally invoked; compatibility relies on daemon implementing expected semantics.
- **Study notes:** Map which methods are actually invoked by Qt plugin codepaths to separate required runtime dependencies from optional diagnostics/control operations.

