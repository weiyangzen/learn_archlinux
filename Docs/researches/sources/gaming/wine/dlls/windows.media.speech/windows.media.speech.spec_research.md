# Research: sources/gaming/wine/dlls/windows.media.speech/windows.media.speech.spec

Source group: `group-019679-864d7f5f77f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/windows.media.speech/Makefile.in`
- **Purpose:** Build recipe for `windows.media.speech.dll` in Wine.
- **Key config:** `MODULE = windows.media.speech.dll`, `IMPORTS = combase uuid`.
- **Compiled units:** async plumbing, WinRT class registration IDL, recognizer/synthesizer/list-constraint logic, event helper, vector helpers.
- **Integration role:** Defines the module composition boundary for Windows Media Speech WinRT surface.
- **Risk/study note:** Source list shows this DLL is mostly self-contained; behavior gaps are likely from stubbed methods in the C units, not missing link inputs.

### `sources/gaming/wine/dlls/windows.media.speech/async.c`
- **Purpose:** Internal reusable WinRT async framework backing `IAsyncAction`, `IAsyncOperation<boolean>`, and `IAsyncOperation<IInspectable>`.
- **Important symbols:** `struct async_info`, `IAsyncInfoImpl` vtbl, `async_info_complete()`, `async_info_create()`, `async_action_create()`, `async_operation_boolean_create()`, `async_operation_inspectable_create()`.
- **Dependencies:** `async_private.idl` contract, threadpool APIs (`CreateThreadpoolWork`), COM/WinRT (`IInspectable`, `PROPVARIANT`), Wine helper macros.
- **Integration role:** Recognizer/synthesizer async APIs call these constructors and provide callbacks returning `PROPVARIANT` results.
- **Risks:** `Cancel` sets `Canceled`, but completion path later overwrites status to `Completed/Error`; cancellation semantics are weak. `async_action_GetRuntimeClassName()` returns `IAsyncOperation<Boolean>` string (likely copy/paste mismatch). Many trust/IIDs methods are `E_NOTIMPL`.
- **Study notes:** Handler assignment uses sentinel `HANDLER_NOT_SET` to enforce single delegate assignment; completion handler invocation is guarded against re-entrancy by nulling the handler before invoke.

### `sources/gaming/wine/dlls/windows.media.speech/async_private.idl`
- **Purpose:** Defines internal (`Wine.Internal`) async abstraction used by C implementation.
- **Important symbols:** `AsyncOperationCompletedHandlerImpl` delegate, `IAsyncInfoImpl` interface, `async_operation_callback` typedef.
- **Dependencies:** Imports `propidl.idl`, `inspectable.idl`, `asyncinfo.idl`, `windowscontracts.idl`.
- **Integration role:** Gives typed IDL contract for `async.c` and consumers in this DLL.
- **Risk/study note:** Callback ABI is central: `HRESULT (*)(IUnknown *invoker, IUnknown *param, PROPVARIANT *result, BOOL called_async)`; all async producers must honor pending-vs-complete contract.

### `sources/gaming/wine/dlls/windows.media.speech/classes.idl`
- **Purpose:** Declares WinRT runtime classes exposed by this DLL.
- **Important symbols:** `SpeechRecognizer`, `SpeechRecognitionListConstraint`, `SpeechSynthesizer`.
- **Dependencies:** Speech recognition/synthesis public IDLs.
- **Integration role:** Registration metadata for activation and class identity.
- **Risk/study note:** Only class declarations here; runtime support depends entirely on `DllGetActivationFactory` mappings and concrete factory implementations.

### `sources/gaming/wine/dlls/windows.media.speech/event_handlers.c`
- **Purpose:** Shared utility for WinRT typed event handler registration/removal/notification.
- **Important symbols:** `typed_event_handlers_append/remove/notify/clear`, global `handlers_cs`, `next_token`.
- **Dependencies:** Wine `list` helpers, `ITypedEventHandler_IInspectable_IInspectable`.
- **Integration role:** Used by recognition session events (`Completed`, `ResultGenerated`).
- **Risks:** `typed_event_handlers_clear()` frees entries without releasing handler refs (leak). Global token counter is process-wide for this module; acceptable but not per-event-source scoped.
- **Study notes:** Notify copies handlers under lock, then invokes outside lock to avoid lock-held callbacks and mutation hazards.

### `sources/gaming/wine/dlls/windows.media.speech/listconstraint.c`
- **Purpose:** Implements `SpeechRecognitionListConstraint` object plus its activation/factory surface.
- **Important symbols:** `struct list_constraint`, `ISpeechRecognitionListConstraint`, `ISpeechRecognitionConstraint`, `ISpeechRecognitionListConstraintFactory`, `listconstraint_factory`.
- **Dependencies:** `vector_hstring_create_copy()` for command storage, WinRT activation patterns.
- **Integration role:** Supports recognizer constraint list creation from `IIterable<HSTRING>`.
- **Risks:** Many API members are stubs (`Tag`, `Type`, `Probability`, class metadata). `CreateWithTag` ignores `tag`. `IActivationFactory::ActivateInstance` is `E_NOTIMPL`.
- **Study notes:** `get_Commands` returns a copy vector (not direct mutable backing), reducing aliasing issues.

### `sources/gaming/wine/dlls/windows.media.speech/main.c`
- **Purpose:** DLL entrypoints for COM/WinRT activation.
- **Important symbols:** `DllGetActivationFactory`, `DllGetClassObject`.
- **Dependencies:** Factory globals from recognizer/listconstraint/synthesizer units.
- **Integration role:** Routes class-name activation strings to the correct static factory.
- **Risks:** `DllGetClassObject` is unimplemented (`CLASS_E_CLASSNOTAVAILABLE`), so classic COM class-object paths are unsupported; activation relies on WinRT factory path only.

### `sources/gaming/wine/dlls/windows.media.speech/private.h`
- **Purpose:** Internal shared header for this DLL.
- **Important symbols/config:** factory externs, `vector_iids`, async/vector/event helper prototypes, `DEFINE_IINSPECTABLE*` macro family.
- **Dependencies:** Windows/Foundation/Speech generated headers, `async_private.h`, Wine list utilities.
- **Integration role:** Central contract aligning COM interface delegation and helper APIs across all source files.
- **Risks/study notes:** Macro-based delegation reduces boilerplate but can hide ownership/control flow; tracing `expr` target is important when debugging refcount routing.

### `sources/gaming/wine/dlls/windows.media.speech/recognizer.c`
- **Purpose:** Main implementation of `SpeechRecognizer`, `ISpeechRecognizer2`, continuous session, and related factory/statics.
- **Important symbols:** `struct recognizer`, `struct session`, worker thread `session_worker_thread_cb`, `recognizer_factory_Create`, `recognizer_compile_constraints_async`.
- **Dependencies:** WASAPI (`IAudioClient`, `IAudioCaptureClient`, MMDevice APIs), shared async/event/vector helpers.
- **Integration role:** Provides microphone capture/session lifecycle and recognizer WinRT object model.
- **Risks:** Recognition pipeline is incomplete (`TODO` for processing captured audio); many methods `E_NOTIMPL`. Async start/stop actions complete via generic async helper but are not tied to real recognition progress/results. Potential handle/resource lifecycle edge cases around worker thread and events.
- **Study notes:** Constraints are stored as generic inspectable vector with speech-specific IID mapping; compile constraints returns success-only placeholder result.

### `sources/gaming/wine/dlls/windows.media.speech/synthesizer.c`
- **Purpose:** Implements `SpeechSynthesizer`, `SpeechSynthesisStream`, voice metadata/static voice provider, and synthesizer options interfaces.
- **Important symbols:** `voice_information_*`, `synthesis_stream_*`, `synthesizer_*`, `IInstalledVoicesStatic`, `synthesizer_factory`.
- **Dependencies:** Shared async/vector helpers, Windows string/locale APIs.
- **Integration role:** Exposes synthesis APIs and installed voice discovery for WinRT consumers.
- **Risks:** Synthesis currently returns placeholder streams (no real audio generation). Many stream operations are stubs (`IRandomAccessStream`, async progress handlers). `synthesis_stream` destructor does not release `markers` vector (leak). Voice provider is dummy single voice and not feature-complete.
- **Study notes:** Options interfaces (`ISpeechSynthesizerOptions/2/3`) are mostly in-memory state holders and can be used for API compatibility tests despite limited backend behavior.

### `sources/gaming/wine/dlls/windows.media.speech/vector.c`
- **Purpose:** Generic in-module implementations for WinRT-style vectors/views/iterators for `HSTRING` and `IInspectable*`.
- **Important symbols:** `vector_hstring_create`, `vector_hstring_create_copy`, `vector_inspectable_create`, iterator/view/vector vtbls.
- **Dependencies:** WinRT string APIs, COM refcounting, `vector_iids` dynamic interface ID mapping.
- **Integration role:** Foundation container layer used by constraints, voices, markers, and other runtimeclass properties.
- **Risks:** `InsertAt` functions lack explicit bounds checks; index misuse could lead to invalid memmove spans. `vector_hstring_create_copy` can treat empty-capacity `realloc(...,0)` as failure path. HSTRING `IndexOf` uses handle identity rather than string-value comparison.
- **Study notes:** Inspectable vector path is template-like via runtime IID bundle (`vector_iids`), allowing reuse for different projected generic interfaces.

### `sources/gaming/wine/dlls/windows.media.speech/windows.media.speech.spec`
- **Purpose:** Export table for the DLL.
- **Important symbols:** private exports `DllCanUnloadNow`, `DllGetActivationFactory`, `DllGetClassObject`.
- **Dependencies:** Implementations in `main.c` (and default DLL plumbing for unload now).
- **Integration role:** Declares ABI-facing entrypoints used by Wine loader/WinRT activation.
- **Risk/study note:** Exports are marked `-private`; external behavior mainly depends on runtime activation semantics rather than public user-callable API surface.

