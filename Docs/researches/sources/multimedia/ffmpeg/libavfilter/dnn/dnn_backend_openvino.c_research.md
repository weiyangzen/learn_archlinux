# Research: sources/multimedia/ffmpeg/libavfilter/dnn/dnn_backend_openvino.c

Source group: `group-023536-ac1d2da0985a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavfilter/dnn/Makefile`
- **Purpose:** Build wiring for DNN support in `libavfilter`; always includes shared DNN core objects when `CONFIG_DNN` is enabled, then conditionally adds backend implementations.
- **Important symbols/config:** `CONFIG_DNN`, `CONFIG_LIBTENSORFLOW`, `CONFIG_LIBOPENVINO`, `CONFIG_LIBTORCH`; `DNN-OBJS-*` aggregated into `OBJS-$(CONFIG_DNN)`.
- **Dependencies:** FFmpeg configure-time feature flags and external backend libraries.
- **Integration role:** Compile-time gate that decides which backends are actually linkable through `dnn_interface.c`.
- **Risks:** Backend not enabled at configure time silently removes module availability; runtime option may exist but backend module not built.
- **Study notes:** Map configure flags to runtime backend selection path in `ff_get_dnn_module()`.

## `sources/multimedia/ffmpeg/libavfilter/dnn/dnn_backend_common.c`
- **Purpose:** Shared runtime helpers across DNN backends (param validation, task filling, async execution wrapper, common result dequeue, temp task setup for output probing).
- **Important symbols/config:** `ff_check_exec_params`, `ff_dnn_fill_task`, `DNNAsyncExecModule`, `ff_dnn_start_inference_async`, `ff_dnn_get_result_common`, `ff_dnn_fill_gettingoutput_task`.
- **Dependencies:** `queue.h`, FFmpeg memory/log/error APIs, optional pthread path via `HAVE_PTHREAD_CANCEL`.
- **Integration role:** Normalizes backend behavior so TF/OpenVINO/Torch only implement backend-specific infer/IO code.
- **Risks:** Async logic joins previous thread before starting next; wrong backend callback behavior can stall queue progression. Fallback non-pthread path is synchronous but still uses async API surface.
- **Study notes:** Track `inference_todo`/`inference_done` invariants; they gate result readiness.

## `sources/multimedia/ffmpeg/libavfilter/dnn/dnn_backend_common.h`
- **Purpose:** Shared types/macros for DNN backend implementations.
- **Important symbols/config:** `TaskItem`, `LastLevelTaskItem`, `DNNAsyncExecModule`, `DNN_DEFINE_CLASS*` macros, common helper declarations.
- **Dependencies:** `queue.h`, `../dnn_interface.h`, `libavutil/thread.h`.
- **Integration role:** Contract between generic DNN plumbing and backend-specific code.
- **Risks:** `TaskItem` ownership/lifetime must be coordinated across task queue and callback paths; mismanagement leads to leaks or use-after-free.
- **Study notes:** Understand how `do_ioproc` toggles frame preprocessing/postprocessing in each backend.

## `sources/multimedia/ffmpeg/libavfilter/dnn/dnn_backend_openvino.c`
- **Purpose:** OpenVINO backend implementation for frame processing, detection, and classification.
- **Important symbols/config:** `OVModel`, `OVRequestItem`, `dnn_openvino_options` (`batch_size`, `input_resizable`, `layout`, `scale`, `mean`), `init_model_ov`, `execute_model_ov`, `dnn_execute_model_ov`, `dnn_flush_ov`.
- **Dependencies:** OpenVINO C APIs (v2 and legacy branches), `safe_queue`, `queue`, `dnn_io_proc`, FFmpeg detection bbox APIs.
- **Integration role:** Most feature-rich backend here; handles request pooling, batching, preprocessing config, callbacks, output postprocessing, and dynamic resize flow.
- **Risks:** High complexity and dual API branches increase divergence risk. Visible code-level hazards include inconsistent identifiers in legacy branches (e.g., references like `output_name`, `input_shape`, `ov_model->model->func_type`) that look error-prone. Async/sync behavior differs by OV version in flush path.
- **Study notes:** Read with two mental tracks (`HAVE_OPENVINO2` vs legacy). Verify queue ownership transitions: `lltask_queue` -> request callback -> `request_queue` recycle.

## `sources/multimedia/ffmpeg/libavfilter/dnn/dnn_backend_tf.c`
- **Purpose:** TensorFlow C API backend with optional async execution.
- **Important symbols/config:** `TFModel`, `TFInferRequest`, `TFRequestItem`, `dnn_tensorflow_options` (`sess_config`), `load_tf_model`, `tf_start_inference`, `execute_model_tf`.
- **Dependencies:** TensorFlow C API, `dnn_backend_common` async wrapper, `dnn_io_proc`, `safe_queue`, `queue`.
- **Integration role:** Provides model load/session lifecycle, per-request tensor setup, execution, and callback-based output handling for TF graphs.
- **Risks:** Manual tensor/output allocation lifecycle is subtle; visible suspicious code in `tf_free_request` computes output count via `sizeof(pointer)` rather than tracked `nb_output`, which can cause partial cleanup/leaks. Async thread cleanup correctness depends on `ff_dnn_async_module_cleanup`.
- **Study notes:** Follow request object lifecycle end-to-end (`request_queue` reuse + `tf_free_request` per inference).

## `sources/multimedia/ffmpeg/libavfilter/dnn/dnn_backend_torch.cpp`
- **Purpose:** LibTorch backend for TorchScript inference (primarily frame processing).
- **Important symbols/config:** `THModel`, `THInferRequest`, `THRequestItem`, `dnn_th_options` (`optimize`), `th_start_inference`, `execute_model_th`, `dnn_load_model_th`.
- **Dependencies:** C++ Torch JIT/runtime, shared C-side queue/common helpers, `dnn_io_proc`.
- **Integration role:** Torch-specific load/device selection (`cpu`/`cuda`/`xpu`) and inference bridge into shared DNN task pipeline.
- **Risks:** Request queue initialized with a single request item, limiting concurrency regardless of `nireq`. Backend currently only handles `DFT_PROCESS_FRAME` path; other function types report missing feature. Cross-language ownership (C alloc + C++ `new/delete`) raises maintenance burden.
- **Study notes:** Check GPU tensor transfer points (`to(device)` in pre, `to(cpu)` before postproc) for performance impact.

## `sources/multimedia/ffmpeg/libavfilter/dnn/dnn_interface.c`
- **Purpose:** Backend registry and option/class plumbing for DNN subsystem.
- **Important symbols/config:** `dnn_base_options`, `dnn_backend_info_list`, `ff_get_dnn_module`, `ff_dnn_init_child_class`, `ff_dnn_child_next`, `ff_dnn_child_class_iterate_with_mask`.
- **Dependencies:** Backend module symbols (`ff_dnn_backend_*`), FFmpeg AVOptions/AVClass.
- **Integration role:** Central dispatcher: maps backend type to module vtable and exposes backend-specific option classes through child-class iteration.
- **Risks:** Ordering contract in `dnn_backend_info_list` must match `DNNOptions` layout; mismatch would corrupt option/class routing.
- **Study notes:** This is the key bridge between CLI/filter options and backend modules.

## `sources/multimedia/ffmpeg/libavfilter/dnn/dnn_io_proc.c`
- **Purpose:** Pixel/data conversion between `AVFrame` and backend `DNNData`, plus detection/classification crop/resize input prep.
- **Important symbols/config:** `ff_proc_from_frame_to_dnn`, `ff_proc_from_dnn_to_frame`, `ff_frame_to_dnn_detect`, `ff_frame_to_dnn_classify`, `get_pixel_format`.
- **Dependencies:** `libswscale`, `libavutil/imgutils`, detection bbox side data, DNN layout/order conventions.
- **Integration role:** Shared preprocessing/postprocessing default path used when backend/filter does not provide custom proc callbacks.
- **Risks:** Supports a constrained set of `(datatype, scale, mean)` combos; unsupported combos fail with `ENOSYS`. Layout assumptions (notably detection/classify rejecting `NCHW`) can break models expecting other layouts.
- **Study notes:** Good place to understand color/order semantics (`DCO_RGB` vs `DCO_BGR`) and swscale conversion chains.

## `sources/multimedia/ffmpeg/libavfilter/dnn/dnn_io_proc.h`
- **Purpose:** Public header for frame<->DNN conversion helpers and detect/classify preprocessing.
- **Important symbols/config:** Function declarations for the four conversion helpers.
- **Dependencies:** `../dnn_interface.h`, `libavutil/frame.h`.
- **Integration role:** Shared API consumed by backend files.
- **Risks:** None beyond keeping declarations synchronized with implementation signatures.
- **Study notes:** Use as index for where conversion behavior lives (`dnn_io_proc.c`).

## `sources/multimedia/ffmpeg/libavfilter/dnn/queue.c`
- **Purpose:** Simple intrusive-style doubly-linked queue implementation with sentinel head/tail nodes.
- **Important symbols/config:** `Queue`, `QueueEntry`, `ff_queue_*` create/destroy/peek/push/pop APIs.
- **Dependencies:** FFmpeg allocator (`av_malloc`, `av_freep`).
- **Integration role:** Base queue primitive used directly for task/lltask queues and wrapped by `SafeQueue`.
- **Risks:** API returns `0` on push when queue pointer is null, which can be confused with valid length semantics. No internal thread safety.
- **Study notes:** Sentinel-node design simplifies edge cases and is relied on by higher-level queues.

## `sources/multimedia/ffmpeg/libavfilter/dnn/queue.h`
- **Purpose:** Interface and behavior contract for non-thread-safe queue.
- **Important symbols/config:** `Queue` opaque type and all `ff_queue_*` declarations with documented return/value behavior.
- **Dependencies:** standard `stddef.h`.
- **Integration role:** Shared low-level container abstraction across DNN subsystem.
- **Risks:** Consumers must manage pointed-to payload lifetime separately.
- **Study notes:** Read comments for expected return contracts used in backend error handling.

## `sources/multimedia/ffmpeg/libavfilter/dnn/safe_queue.c`
- **Purpose:** Thread-safe queue wrapper around `Queue` with mutex + condition variable.
- **Important symbols/config:** `SafeQueue`, `ff_safe_queue_create/destroy/size/push_front/push_back/pop_front`; pthread fallback macros when `HAVE_PTHREAD_CANCEL` is absent.
- **Dependencies:** `queue`, `libavutil/thread`, pthread condition APIs (when available).
- **Integration role:** Synchronization backbone for request pooling across async backend execution paths.
- **Risks:** `ff_safe_queue_pop_front` blocks indefinitely when empty; callers must ensure producer progress. Non-pthread fallback condition wait is assert/unreachable, so async assumptions must be disabled upstream.
- **Study notes:** Critical to understanding why request queues are safe while task queues (`Queue`) are not locked.

## `sources/multimedia/ffmpeg/libavfilter/dnn/safe_queue.h`
- **Purpose:** Public API for thread-safe queue wrapper.
- **Important symbols/config:** `SafeQueue` opaque type and push/pop/size lifecycle functions.
- **Dependencies:** none beyond included headers in implementation.
- **Integration role:** Used by all backends for reusable infer-request pools.
- **Risks:** Only `pop_front` exposed; no timed wait/cancel path, so integration must avoid deadlock scenarios.
- **Study notes:** Pair with `safe_queue.c` to understand blocking semantics in backend execute/flush paths.

