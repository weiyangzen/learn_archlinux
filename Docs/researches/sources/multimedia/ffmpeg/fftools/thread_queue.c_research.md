# Research: sources/multimedia/ffmpeg/fftools/thread_queue.c

Source group: `group-023293-2d348983c8e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/fftools/sync_queue.c`

**Purpose**
- Implements a multi-stream timestamp synchronization queue for `AVFrame` or `AVPacket`.
- Ensures output does not run ahead of designated “limiting” streams, with optional audio re-chunking (`frame_samples`) and overflow recovery (`buf_size_us` heartbeat).

**Important symbols/config**
- `struct SyncQueueStream`: per-stream FIFO, timebase `tb`, `head_ts`, finish flags, sample/frame accounting, `frames_max`, `frame_samples`.
- `struct SyncQueue`: global state (`head_stream`, `head_finished_stream`, `have_limiting`, `buf_size_us`, `align_mask`, stream array).
- `frame_end()`: canonical end timestamp (`pts + duration`, or recomputed from sample count).
- `finish_stream()`: marks stream done; may cascade finish to streams already “ahead” of earliest finished limiting stream.
- `queue_head_update()`: picks limiting stream with smallest `head_ts` (global gating head).
- `overflow_heartbeat()`: if buffered tail lags too far behind head, synthesizes timestamp progress on lagging streams to unblock output.
- `receive_samples()`: enforces fixed output audio frame size; uses zero-copy fast path when alignment allows, otherwise alloc/copy path.
- `sq_send()/sq_receive()`: main producer/consumer API implementation.

**Dependencies**
- Heavy `libavutil`: `container_fifo`, `avassert`, `mathematics` (`av_rescale_q`, `av_compare_ts`), memory, sample format, CPU alignment.
- Uses FFmpeg frame/packet memory semantics (`av_frame_ref/unref`, `av_packet_unref` via FIFO callbacks).

**Integration role**
- Sits in `fftools` as a synchronization primitive between ingest and mux/filter stages needing cross-stream pacing.
- Encapsulates ownership transfer and EOF propagation per stream.

**Risks / edge cases**
- Timebase changes after first queued item are asserted as invalid (`tb_update`), so callers must keep per-stream TB stable.
- `frame_samples` path mutates buffered source frame pointers (`offset_audio`); correctness depends on FIFO ownership and non-shared mutable frames.
- Heartbeat is synthetic progress; good for liveness, but can mask upstream timestamp sparsity/irregularity.
- Extensive `av_assert0` use means some malformed-input cases abort in debug/assert-enabled builds rather than graceful errors.

**Study notes**
- The top-of-file ASCII timeline is essential for understanding “head stream” gating.
- Read in this order: `stream_update_ts` -> `queue_head_update` -> `receive_for_stream` -> `overflow_heartbeat`.
- Distinguish `finished` semantics: per-stream finished vs queue finished vs “limiting” participation.

---

## `sources/multimedia/ffmpeg/fftools/sync_queue.h`

**Purpose**
- Public API for sync queue creation, stream registration, send/receive, per-stream frame limits, and fixed audio output frame sizing.

**Important symbols/config**
- `enum SyncQueueType`: `SYNC_QUEUE_PACKETS` / `SYNC_QUEUE_FRAMES`.
- `union SyncQueueFrame` + helpers `SQFRAME`, `SQPKT`.
- Contract highlights:
  - `sq_send`: ownership transferred on success; `NULL` payload marks stream EOF.
  - `sq_receive`: can target one stream or any (`stream_idx = -1`); returns stream index on success.
  - `sq_frame_samples`: only valid for frame queues/audio.

**Dependencies**
- `libavcodec/packet.h`, `libavutil/frame.h`.

**Integration role**
- Boundary between callers (fftools pipeline code) and queue internals; defines lifecycle and error protocol (`EAGAIN`, `EOF`, other negatives).

**Risks / edge cases**
- API relies on caller obeying type discipline (packet vs frame union field).
- EOF signaling is data-driven (`NULL` send), so accidental NULL sends can prematurely close streams.

**Study notes**
- Header comments are precise and should be treated as behavioral spec for ownership and EOF semantics.

---

## `sources/multimedia/ffmpeg/fftools/thread_queue.c`

**Purpose**
- Thread-safe MPMC-style queue for frames/packets with per-stream finish states and backpressure.
- Separates payload FIFO from parallel stream-index FIFO to preserve stream attribution.

**Important symbols/config**
- `struct ThreadQueue`: `fifo` (payload), `fifo_stream_index` (unsigned stream ids), mutex/cond, `finished[]`, `choked`.
- Finish flags:
  - `FINISHED_SEND`: producer side closed stream.
  - `FINISHED_RECV`: consumer side closed stream.
- `tq_send()`: blocks when full unless receiver finished; returns `EOF` if receiver closed stream.
- `receive_locked()`:
  - Drains payloads while skipping streams already recv-finished (and unref-ing dropped data).
  - Emits one `AVERROR_EOF` per stream when send-finished is first observed.
  - Emits global EOF (`stream_idx = -1`) only when all streams done.
- `tq_choke()`: temporary read suppression; forces `EAGAIN` path and waiting behavior.

**Dependencies**
- `libavutil`: `container_fifo`, `fifo`, threading wrappers + pthread primitives, frame helpers.
- `libavcodec/packet.h` for packet unref path.

**Integration role**
- Cross-thread transport primitive in `fftools`, likely between demux/decode/filter/encode worker threads.
- Handles per-stream shutdown handshake without needing out-of-band control messages.

**Risks / edge cases**
- Correctness depends on lock-step between two FIFOs; code maintains this under same mutex.
- Blocking behavior (`pthread_cond_wait`) assumes counterpart eventually signals; misuse can deadlock.
- `choke` can intentionally stall consumers; if not unchoked, pipeline appears hung.
- Consumers must handle per-stream EOF events (non-negative `stream_idx` with `AVERROR_EOF`) distinctly from global EOF.

**Study notes**
- EOF semantics are subtle: “EOF per stream once” then eventual “all done EOF”.
- Follow locking boundaries carefully; almost all state transitions are under `tq->lock`.

---

## `sources/multimedia/ffmpeg/fftools/thread_queue.h`

**Purpose**
- Declares thread queue API and documented producer/consumer semantics.

**Important symbols/config**
- `enum ThreadQueueType`: frame vs packet storage.
- Core API: `tq_alloc/free`, `tq_send`, `tq_send_finish`, `tq_receive`, `tq_receive_finish`, `tq_choke`.
- Docs clarify return contract, especially `AVERROR_EOF` dual meaning in `tq_receive` (per-stream vs global).

**Dependencies**
- Minimal (`<string.h>` + opaque type), implementation hides pthread/libav details.

**Integration role**
- Stable interface for threaded pipeline components to exchange media objects with bounded buffering.

**Risks / edge cases**
- Caller must pair finish calls correctly; inconsistent send/receive finish usage can cause unexpected EOFs or blocked sends.
- `queue_size` sizing directly affects throughput vs blocking.

**Study notes**
- Treat header as required protocol spec; implementation behavior maps tightly to these comments.

