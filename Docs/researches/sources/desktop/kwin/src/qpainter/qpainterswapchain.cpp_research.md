# Research: sources/desktop/kwin/src/qpainter/qpainterswapchain.cpp

Source group: `group-011439-b9da42ff2b99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/qpainter/qpainterbackend.cpp`
**Purpose**
- Implements the minimal base behavior for `QPainterBackend`: default non-failed state, compositor type reporting, and failure signaling/logging.

**Important symbols / configuration**
- `QPainterBackend::QPainterBackend()` initializes `m_failed = false`.
- `CompositingType QPainterBackend::compositingType() const` always returns `QPainterCompositing`.
- `void setFailed(const QString &reason)` logs via `qCWarning(KWIN_QPAINTER)` and flips `m_failed` to `true`.
- Includes generated `moc_qpainterbackend.cpp` due to `Q_OBJECT`.

**Dependencies**
- Internal: `"qpainter/qpainterbackend.h"`, `"utils/common.h"` (logging category).
- Qt: `QtGlobal`, `QString` usage through API.

**Integration role**
- Serves as shared base for concrete QPainter render backends; provides a common initialization-failure contract consumed by higher-level scene/render startup logic.

**Risks**
- Failure is sticky (`m_failed` only set true), so subclasses must avoid accidental early failure marking.
- No richer error channel beyond warning log + boolean; callers must inspect logs for root cause.

**Study notes**
- This file is intentionally thin; most behavior is in subclasses and scene startup code that checks `isFailed()`.

---

### `sources/desktop/kwin/src/qpainter/qpainterbackend.h`
**Purpose**
- Declares abstract-ish base class for QPainter rendering backends, extending `RenderBackend` with failure-state tracking.

**Important symbols / configuration**
- `class QPainterBackend : public RenderBackend` with `Q_OBJECT`.
- `compositingType() const override final` fixes compositing mode to QPainter for all subclasses.
- `bool isFailed() const` inline accessor for initialization status.
- `protected setFailed(const QString &reason)` for subclass initialization paths.
- Private state: `bool m_failed`.

**Dependencies**
- Internal: `"core/renderbackend.h"`.
- Forward declarations: `QString`, `QImage`, `QSize`, `LogicalOutput` (some are not used directly in shown class body).

**Integration role**
- Defines the contract between backend construction and scene startup: scene code should gate rendering on `isFailed()`.

**Risks**
- API relies on subclass discipline to call `setFailed()` when needed.
- Unused forward declarations may indicate header drift (minor maintenance noise).

**Study notes**
- `final` on `compositingType()` prevents backend subclasses from misreporting rendering mode.

---

### `sources/desktop/kwin/src/qpainter/qpainterswapchain.cpp`
**Purpose**
- Implements a software-buffer swapchain for QPainter rendering with slot reuse and simple buffer-age tracking.

**Important symbols / configuration**
- `QPainterSwapchainSlot` owns:
  - `GraphicsBuffer *m_buffer` (manual ref/drop lifecycle),
  - `std::unique_ptr<GraphicsBufferView> m_view`,
  - `int m_age`.
- `QPainterSwapchainSlot::create(GraphicsBuffer *buffer)` creates `GraphicsBufferView` with `Read | Write`; on failure calls `buffer->drop()` and returns `nullptr`.
- `QPainterSwapchain::acquire()`:
  - Reuses first non-referenced slot (`!buffer()->isReferenced()`).
  - Otherwise allocates with `GraphicsBufferOptions{ size, format, software = true }`.
  - Logs failures on allocation/view creation.
- `QPainterSwapchain::release(slot)` updates ages: released slot gets age `1`; previously aged slots increment.

**Dependencies**
- Internal core graphics APIs: `GraphicsBufferAllocator`, `GraphicsBuffer`, `GraphicsBufferView`.
- Qt containers/types: `QList`, `QSize`, `qsizetype`.
- Logging category: `KWIN_QPAINTER`.

**Integration role**
- Provides frame-buffer lifecycle for QPainter path, enabling reuse of software buffers and exposing age for potential damage/partial repaint logic upstream.

**Risks**
- Linear scan reuse (`acquire`) may become costly with many slots (likely small in practice).
- Raw pointer ownership/refcount semantics (`drop()`, `isReferenced()`) require strict contract correctness in `GraphicsBuffer`.
- No explicit slot eviction/shrinking; pool may only grow.

**Study notes**
- Age management is release-driven and simple; correctness depends on callers always invoking `release()` after use.

---

### `sources/desktop/kwin/src/qpainter/qpainterswapchain.h`
**Purpose**
- Declares swapchain and slot types used by QPainter backend to manage software rendering buffers.

**Important symbols / configuration**
- `QPainterSwapchainSlot` API:
  - `buffer()`, `view()`, `age()`,
  - static factory `create(GraphicsBuffer *buffer)`.
- `QPainterSwapchain` API:
  - ctor `(GraphicsBufferAllocator *allocator, const QSize &size, uint32_t format)`,
  - metadata accessors `size()`, `format()`,
  - lifecycle ops `acquire()` / `release(...)`.
- Storage:
  - `QList<std::shared_ptr<QPainterSwapchainSlot>> m_slots`,
  - allocator pointer + fixed size/format.

**Dependencies**
- Export/ABI: `"kwin_export.h"`.
- Qt: `QSize`, `QList`, `QImage` include (not directly used in declarations shown).
- STL smart pointers.

**Integration role**
- Public interface boundary for QPainter swapchain behavior; likely consumed by QPainter scene/output code to acquire paintable buffers and return them with age progression.

**Risks**
- Mixed ownership models (`shared_ptr` slots + raw allocator/buffer pointers) require careful lifetime ordering externally.
- Header includes `QImage` though not needed here, increasing compile surface slightly.

**Study notes**
- `friend class QPainterSwapchain` is used solely to mutate slot private `m_age` during release logic.

