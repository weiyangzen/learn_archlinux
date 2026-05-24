# Research: sources/multimedia/libcamera/src/py/libcamera/utils/MappedFrameBuffer.py

Source group: `group-025463-b9ccfb5afce6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/libcamera/src/py/libcamera/utils/MappedFrameBuffer.py`

**Purpose**
- Defines `MappedFrameBuffer`, a Python helper/context manager that maps a `libcamera.FrameBuffer`’s plane FDs into userspace and exposes each plane as a `memoryview`.

**Important symbols / behavior**
- `MappedFrameBuffer.__init__(fb)`: stores framebuffer and initializes unmapped state (`__planes=()`, `__maps=()`).
- `__enter__` / `__exit__`: context-manager lifecycle (`mmap()` on enter, `munmap()` on exit).
- `mmap()`:
  - Rejects double-map (`RuntimeError` if already mapped).
  - Groups planes by `fd` to avoid mapping same backing buffer multiple times.
  - Uses `os.lseek(fd, 0, os.SEEK_END)` to compute buffer length.
  - Validates `plane.offset` + `plane.length` within fd length.
  - Maps each fd with `mmap.MAP_SHARED` and `PROT_READ | PROT_WRITE`.
  - Builds per-plane sliced `memoryview` (`mv[offset:offset+length]`).
- `munmap()`:
  - Rejects unmap when not mapped.
  - Calls `release()` on each plane `memoryview`, then closes mmaps, then resets state.
- `planes` property:
  - Returns `Tuple[memoryview, ...]`, only valid while mapped.
- `fb` property:
  - Returns original framebuffer object.

**Dependencies**
- External: `libcamera` Python bindings (`FrameBuffer`, `fb.planes`, plane metadata including `fd/offset/length`).
- Stdlib: `typing.Tuple`, `os`, `mmap`, Python `memoryview`.

**Integration role**
- Utility layer in Python bindings to make raw libcamera frame planes directly readable/writable in Python code without custom C-side copy logic.
- Intended usage pattern is `with MappedFrameBuffer(fb) as mfb: ... mfb.planes ...`.

**Risks / caveats**
- `os.lseek` moves file offset; this code does not restore original position (may affect other users of same fd).
- Assumes writable mapping (`PROT_WRITE`) is allowed; may fail for read-only fds.
- Lifetime-sensitive: callers must not retain/use plane memoryviews after `munmap()`.
- Runtime errors enforce strict map/unmap order; misuse raises exceptions.
- No explicit synchronization/locking around concurrent access.

**Study notes**
- The fd de-dup + per-plane slicing pattern is key for multi-plane formats sharing dmabuf.
- State is tracked via tuple emptiness; mapped/unmapped is intentionally simple and explicit.
- Good candidate to compare with C++ `FrameBuffer` mapping semantics for coherence and cache-sync expectations.

---

### `sources/multimedia/libcamera/src/py/libcamera/utils/__init__.py`

**Purpose**
- Package export shim for `libcamera.utils`, re-exporting `MappedFrameBuffer`.

**Important symbols / configuration**
- `from .MappedFrameBuffer import MappedFrameBuffer`: defines the public utility symbol at package level.

**Dependencies**
- Local module dependency on `MappedFrameBuffer.py`.

**Integration role**
- Enables ergonomic import paths, e.g. `from libcamera.utils import MappedFrameBuffer`.

**Risks / caveats**
- Minimal; import-time failure if `MappedFrameBuffer` module changes path/name or has import errors.

**Study notes**
- This file marks `MappedFrameBuffer` as the intended public utility API for this package slice.

