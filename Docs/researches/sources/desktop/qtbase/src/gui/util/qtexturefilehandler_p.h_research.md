# Research: sources/desktop/qtbase/src/gui/util/qtexturefilehandler_p.h

Source group: `group-014412-a1cb3d6e951b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/gui/util/qgridlayoutengine.cpp`
- **Purpose:** Core implementation of Qt’s private grid layout solver: computes row/column size boxes, spacing, stretch distribution, baseline alignment, and final item geometries.
- **Important symbols/config:** `QGridLayoutBox`, `QGridLayoutRowData::calculateGeometries()`, `QGridLayoutEngine::fillRowData()/ensureGeometries()`, `m_snapToPixelGrid`, `m_uniformCellWidths/Heights`, dynamic-constraint cache (`NoConstraint/HorizontalConstraint/VerticalConstraint/...`).
- **Dependencies:** `qgridlayoutengine_p.h` types, `QLayoutPolicy`, `QAbstractLayoutStyleInfo`, `QVarLengthArray`, `QList`, Qt math/helpers.
- **Integration role:** Backend for Graphics/View-style layout classes; consumes per-item size hints/policies and emits exact `QRectF` via `setGeometries()`.
- **Risks:** High algorithmic complexity and many edge paths (multi-cell spans, max-size clamping loops, pixel snapping); subtle regressions likely in RTL/baseline/dynamic-constraint cases; warns and degrades for mixed HFW/WFH constraints.
- **Study notes:** Track two-pass flow: build row/column data (`fillRowData`) -> distribute multi-cell constraints -> solve geometries per orientation, including constraint-order switching for HFW vs WFH.

## FILE: `sources/desktop/qtbase/src/gui/util/qgridlayoutengine_p.h`
- **Purpose:** Private API surface and data model for the grid engine.
- **Important symbols/config:** `QHVContainer` (orientation-indexed storage), `QLayoutParameter` (`Default/User/Cached`), `QGridLayoutItem` abstract interface, `QGridLayoutEngine` caches and row/column metadata.
- **Dependencies:** Qt core containers/bitarray/map, private `qlayoutpolicy_p.h`, private `qabstractlayoutstyleinfo_p.h`.
- **Integration role:** Contract used by concrete layout items and engine implementation; not public/stable API.
- **Risks:** Private header with version-churn risk; bitfield/cache state correctness is critical.
- **Study notes:** Understand cache sentinels (`NotCached`, `CachedWithNoConstraint`) and orientation mapping assumptions (`Qt::Horizontal == 0x1`, `Qt::Vertical == 0x2`).

## FILE: `sources/desktop/qtbase/src/gui/util/qhexstring_p.h`
- **Purpose:** Internal helper to serialize arbitrary value bytes into hex token strings, optimized for QStringBuilder concatenation.
- **Important symbols/config:** `template <typename T> struct HexString`, `QConcatenable<HexString<T>>`.
- **Dependencies:** `QString`, `QChar`, `QStringBuilder`.
- **Integration role:** Fast tokenization utility for internal unique-ish textual IDs.
- **Risks:** Byte-order and in-memory representation dependent; not portable as stable cross-architecture format.
- **Study notes:** Writes low nibble then high nibble per byte, iterating raw object bytes.

## FILE: `sources/desktop/qtbase/src/gui/util/qktxhandler.cpp`
- **Purpose:** Parser/loader for KTX texture files into `QTextureFileData`.
- **Important symbols/config:** `KTXHeader`, `nearestMultipleOf4()`, `safeView()`, `QKtxHandler::read()`, `checkHeader()`, `decodeKeyValues()`, endian toggle via `inverseEndian`.
- **Dependencies:** `qtexturefiledata_p.h`, `QIODevice`, `QtEndian`, overflow helpers (`qAddOverflow/qSubOverflow`), logging category `lcQtGuiTextureIO`.
- **Integration role:** Selected by `QTextureFileReader` when file matches KTX signature; provides mip/face offsets and metadata map.
- **Risks:** Large-file `readAll()` memory usage; format support intentionally limited (`is2D && (cube || compressed)`); malformed key/value blocks still a primary attack surface (though guarded with bounds/overflow checks).
- **Study notes:** Good defensive parsing pattern: verify header, decode with endian abstraction, guarded slicing, then final `texData.isValid()`.

## FILE: `sources/desktop/qtbase/src/gui/util/qktxhandler_p.h`
- **Purpose:** Private declaration for KTX handler class.
- **Important symbols/config:** `QKtxHandler : QTextureFileHandler`, `canRead()`, `read()`, `inverseEndian`.
- **Dependencies:** `qtexturefilehandler_p.h`, `std::optional`.
- **Integration role:** Plug-in-like concrete handler used by `QTextureFileReader`.
- **Risks:** Private API instability; parser correctness depends on `.cpp`.
- **Study notes:** Keeps header minimal; parsing internals are intentionally hidden.

## FILE: `sources/desktop/qtbase/src/gui/util/qlayoutpolicy.cpp`
- **Purpose:** Implementation of `QLayoutPolicy` control-type packing and stream/debug operators.
- **Important symbols/config:** `setControlType()` uses trailing-zero encoding, datastream bit packing order (Qt4 compatibility), `VALUE_OF_BITS`.
- **Dependencies:** `qlayoutpolicy_p.h`, `QDataStream`, `QDebug`.
- **Integration role:** Serialization and diagnostics for widget/layout policy state.
- **Risks:** Bit-layout compatibility constraints; any field order change breaks stream ABI.
- **Study notes:** `ControlType` is stored as bit index, not raw mask.

## FILE: `sources/desktop/qtbase/src/gui/util/qlayoutpolicy_p.h`
- **Purpose:** Private definition of `QLayoutPolicy` bitfield-backed class.
- **Important symbols/config:** `PolicyFlag`/`Policy`, `ControlType`, bitfield union (`hor/ver stretch`, policies, `ctype`, `hfw/wfh`), `transpose()`.
- **Dependencies:** QtCore QObject/metaobject macros, optional datastream.
- **Integration role:** Common policy primitive consumed by layout engines and validators of expand/shrink behavior.
- **Risks:** Bitfield packing is ABI-sensitive; control type limited to 5 bits.
- **Study notes:** Static predefined policies (`Fixed`, `Preferred`, `Expanding`, etc.) map to flag combinations.

## FILE: `sources/desktop/qtbase/src/gui/util/qpkmhandler.cpp`
- **Purpose:** Parser for PKM compressed texture headers and payload layout.
- **Important symbols/config:** `qpkmh_headerSize`, `typeMap` (`glInternalFormat` + block bytes), `QPkmHandler::read()`.
- **Dependencies:** `qtexturefiledata_p.h`, endian helpers (`qFromBigEndian`), `QIODevice`.
- **Integration role:** Texture loader path for `.pkm` in `QTextureFileReader`.
- **Risks:** Narrow format support and minimal semantic checks; correctness relies on `QTextureFileData::isValid()` for range sanity.
- **Study notes:** Computes byte length from padded block dimensions (`(w/4)*(h/4)*bytesPerBlock`), sets single level/single face.

## FILE: `sources/desktop/qtbase/src/gui/util/qpkmhandler_p.h`
- **Purpose:** Private PKM handler declaration.
- **Important symbols/config:** `QPkmHandler : QTextureFileHandler`, static `canRead()`, virtual `read()`.
- **Dependencies:** `qtexturefilehandler_p.h`.
- **Integration role:** Concrete reader instantiated by format sniffer.
- **Risks:** Private API and parser behavior tied to cpp.
- **Study notes:** Very thin interface, no additional state.

## FILE: `sources/desktop/qtbase/src/gui/util/qtexturefiledata.cpp`
- **Purpose:** Shared container for parsed texture content and metadata (byte-array or image mode), with validation and views.
- **Important symbols/config:** `QTextureFileDataPrivate`, `Mode`, `ensureSize()`, `isValid()`, `getDataView()`, key/value metadata support, logging category.
- **Dependencies:** `QSharedDataPointer`, `QVarLengthArray`, `QImage`, `QMap`.
- **Integration role:** Common output type returned by PKM/KTX/ASTC handlers and consumed downstream by texture upload paths.
- **Risks:** `ImageMode` bypasses strict `isValid()` checks by design; debug stream mode label appears inverted (`mode ? "[bytearray-based]" : "[image-based]"`).
- **Study notes:** Validation checks every `(face, level)` offset/length against `data.size()` to block OOB usage.

## FILE: `sources/desktop/qtbase/src/gui/util/qtexturefiledata_p.h`
- **Purpose:** Private/public-facing declaration of `QTextureFileData` API and logging category.
- **Important symbols/config:** `Mode`, setters/getters for data, offsets, levels/faces, GL formats, metadata; shared-data semantics.
- **Dependencies:** QtGui globals, `QSharedDataPointer`, `QLoggingCategory`, `QMap`, `QImage`.
- **Integration role:** Type contract between texture parsers and consumers.
- **Risks:** Private header (may change); consumers must obey mode preconditions (`ByteArrayMode` vs `ImageMode` asserts).
- **Study notes:** Move/copy cheap via shared data; `getDataView()` gives zero-copy byte view.

## FILE: `sources/desktop/qtbase/src/gui/util/qtexturefilehandler_p.h`
- **Purpose:** Abstract base class for texture file handlers.
- **Important symbols/config:** ctor stores `QIODevice*` and log name fallback `(unknown)`, pure virtual `read()`.
- **Dependencies:** `qtexturefiledata_p.h`.
- **Integration role:** Common polymorphic interface for PKM/KTX/ASTC handlers.
- **Risks:** Raw device pointer lifetime managed externally.
- **Study notes:** Minimal responsibilities: hold source device + return parsed `QTextureFileData`.

## FILE: `sources/desktop/qtbase/src/gui/util/qtexturefilereader.cpp`
- **Purpose:** Front controller that probes file signatures and dispatches to concrete texture handlers.
- **Important symbols/config:** `canRead()` lazy initialization, 64-byte peek sniffing, hardcoded handler order (`PKM -> KTX -> ASTC`), `supportedFileFormats()`.
- **Dependencies:** handler headers, `QFileInfo`, `QIODevice`.
- **Integration role:** Single entry point for reading texture files from device + filename.
- **Risks:** Hardcoded format registry (not extensible plugins yet); handler choice depends on signature/order.
- **Study notes:** `checked` flag prevents repeated init/probing; `read()` is pass-through once handler is chosen.

## FILE: `sources/desktop/qtbase/src/gui/util/qtexturefilereader_p.h`
- **Purpose:** Private declaration of texture reader orchestration class.
- **Important symbols/config:** members `m_device`, `m_fileName`, `m_handler`, `checked`.
- **Dependencies:** `qtexturefiledata_p.h`, `QString`, `QFileInfo`.
- **Integration role:** Declares API used by callers to test/read supported texture formats.
- **Risks:** Owns handler pointer manually; destructor cleanup required.
- **Study notes:** `supportedFileFormats()` currently fixed list, aligned with `.cpp` dispatch table.

## FILE: `sources/desktop/qtbase/src/gui/util/qundogroup.cpp`
- **Purpose:** Implements `QUndoGroup`, coordinating multiple `QUndoStack` instances with one active stack.
- **Important symbols/config:** `QUndoGroupPrivate` (`active`, `stack_list`), signal forwarding wiring in `setActiveStack()`, QAction factories.
- **Dependencies:** `qundostack.h`, `qundostack_p.h`, Qt signal/slot infra.
- **Integration role:** Lets multi-document apps expose global undo/redo bound to focused document stack.
- **Risks:** Uses old-style SIGNAL/SLOT string connects (runtime-checked); stack membership/active transitions must stay consistent.
- **Study notes:** On active-stack switch it disconnects old, connects new, and immediately emits synchronized state signals.

## FILE: `sources/desktop/qtbase/src/gui/util/qundogroup.h`
- **Purpose:** Public API for grouping undo stacks and exposing unified actions/state.
- **Important symbols/config:** `addStack/removeStack`, `setActiveStack`, `createUndoAction/createRedoAction`, signals (`canUndoChanged`, etc.), `QT_REQUIRE_CONFIG(undogroup)`.
- **Dependencies:** QObject, QString, forward-declared `QUndoStack`, `QAction`.
- **Integration role:** API surface consumed by widgets/controllers with multiple documents.
- **Risks:** Feature-gated by build config; no ownership transfer on `addStack`.
- **Study notes:** Slots `undo/redo` delegate to currently active stack only.

## FILE: `sources/desktop/qtbase/src/gui/util/qundostack.cpp`
- **Purpose:** Main undo/redo engine (`QUndoCommand`, `QUndoStack`) with command merging, macros, clean-state tracking, and action text updates.
- **Important symbols/config:** `QUndoCommand::id/mergeWith/isObsolete`, `QUndoStackPrivate::setIndex/checkUndoLimit`, macro APIs, action text helper `setPrefixedText`.
- **Dependencies:** QtCore/QtGui, optional `QUndoGroup` integration behind `QT_CONFIG(undogroup)`.
- **Integration role:** Core editing-history infrastructure across Qt apps/widgets.
- **Risks:** Complex state machine around obsolete-command deletion, clean index shifts, and macro nesting; misuse inside `redo()/undo()` callbacks is documented as undefined behavior.
- **Study notes:** Key invariant: `index` points to next redo command; push truncates redo tail; merged/obsolete commands can mutate stack size mid-operation.

## FILE: `sources/desktop/qtbase/src/gui/util/qundostack.h`
- **Purpose:** Public declarations for `QUndoCommand` and `QUndoStack`.
- **Important symbols/config:** properties (`active`, `undoLimit`, `clean`, etc.), macro APIs, action factory APIs, signals for UI binding.
- **Dependencies:** QObject, QString, config gates (`QT_REQUIRE_CONFIG(undocommand)`, `QT_CONFIG(undostack)`).
- **Integration role:** Stable API surface for application undo systems.
- **Risks:** Behavior differs with feature flags; command ownership transfer to stack is implicit and critical.
- **Study notes:** `actionText` vs `text` split supports different UI labels (including `\n` separator convention).

## FILE: `sources/desktop/qtbase/src/gui/util/qundostack_p.h`
- **Purpose:** Private internals for undo stack and command storage.
- **Important symbols/config:** `QUndoCommandPrivate` fields (`child_list`, `text`, `actionText`, `obsolete`), `QUndoStackPrivate::ActionState` diff struct, `command_list/macro_stack/index/clean_index`.
- **Dependencies:** QObject private API, QAction when enabled.
- **Integration role:** Houses mutable runtime state and helper logic not exposed publicly.
- **Risks:** Private layout/state evolves between Qt versions; strict coupling with `.cpp`.
- **Study notes:** `ActionState` is used to suppress redundant signal emissions when presentation state is unchanged.

## FILE: `sources/desktop/qtbase/src/gui/util/qvalidator.cpp`
- **Purpose:** Implements `QValidator` base and concrete `QIntValidator`, `QDoubleValidator`, `QRegularExpressionValidator`.
- **Important symbols/config:** locale-aware parsing (`QLocaleData::validateChars`), shared helper `initialResultCheck`, `fixup()` logic for numeric canonicalization, notation handling for doubles, regex anchoring.
- **Dependencies:** `qvalidator.h`, private locale/numeric/string-iterator helpers, `QRegularExpression` (feature-gated), floating-point helpers.
- **Integration role:** Input validation backend for line edits/spinboxes/comboboxes and custom editors.
- **Risks:** Validation semantics intentionally classify many out-of-range entries as `Intermediate`; locale/group-separator options can surprise callers; numeric fixup precision/case behavior is nuanced.
- **Study notes:** For doubles, `StandardNotation` can mark some out-of-range forms `Invalid` earlier than scientific; regex validator wraps patterns with exact anchors (`\A...\z`).

## FILE: `sources/desktop/qtbase/src/gui/util/qvalidator.h`
- **Purpose:** Public API declarations for validator framework and standard validator classes.
- **Important symbols/config:** `QValidator::State`, locale API, `QIntValidator` range, `QDoubleValidator` range/decimals/notation, `QRegularExpressionValidator` property.
- **Dependencies:** QObject, QString, QLocale, optional QRegularExpression.
- **Integration role:** Main interface used by GUI input widgets for synchronous validation.
- **Risks:** Build-time feature gates (`QT_NO_VALIDATOR`, `QT_CONFIG(regularexpression)`) alter available types.
- **Study notes:** Design contract: `validate()` may mutate input/position; `fixup()` is best-effort and requires re-validation.

