# Research: sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GLib/GLibSharp.AsyncReadyCallbackNative.cs

Source group: `group-025168-ccad5e1c5e0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/GLib/GLibSharp.AsyncReadyCallbackNative.cs`

### Purpose
Generated interop glue between unmanaged GLib async callback signatures and managed C# delegates. It lets gstreamer-sharp/GES code pass callbacks across the native/managed boundary safely enough for common async completion patterns.

### Important symbols and configuration
- `AsyncReadyCallbackNative`  
  Cdecl unmanaged delegate signature: `(IntPtr source_object, IntPtr res, IntPtr user_data)`.
- `AsyncReadyCallbackInvoker`  
  Adapts a native callback into a managed `GLib.AsyncReadyCallback` (`Handler` property).
  - Stores `__data` and optional `GLib.DestroyNotify __notify`.
  - Finalizer `~AsyncReadyCallbackInvoker()` invokes `__notify(__data)` if provided.
  - `InvokeNative(...)` converts managed `GLib.Object` / `GLib.IAsyncResult` back to native handles.
- `AsyncReadyCallbackWrapper`  
  Adapts managed callback to native-callable delegate.
  - `NativeCallback(...)` converts native pointers to managed objects, invokes `managed`, reports exceptions via `GLib.ExceptionManager.RaiseUnhandledException`.
  - `PersistUntilCalled()` pins wrapper via `GCHandle` and frees it on first callback when `release_on_call` is set.
  - `GetManagedDelegate(...)` recovers original managed delegate from native wrapper target when possible.
- `[UnmanagedFunctionPointer(CallingConvention.Cdecl)]`  
  Critical ABI detail for native GLib/GObject callback compatibility.

### Dependencies
- `System`, `System.Runtime.InteropServices`, `GCHandle`.
- GLib-sharp types: `GLib.AsyncReadyCallback`, `GLib.Object`, `GLib.IAsyncResult`, `GLib.AsyncResultAdapter`, `GLib.DestroyNotify`, `GLib.ExceptionManager`.

### Integration role
Sits in generated GLib bindings layer for GES in gstreamer-sharp. It is infrastructure code used by higher-level async APIs so those APIs can:
1. pass managed callbacks to native code (`Wrapper` path), and
2. expose native callbacks as managed delegates (`Invoker` path).

### Risks
- Finalizer-based cleanup (`DestroyNotify` in `~AsyncReadyCallbackInvoker`) is nondeterministic; timing-sensitive native resources may outlive expectations.
- `PersistUntilCalled()` assumes callback fires once; if callback never fires, `GCHandle` can leak for process lifetime.
- `InvokeNative` has type-branching on `res` (`GLib.Object` vs `AsyncResultAdapter`); unexpected implementation types could fail cast assumptions.
- Exception handling prevents crashes by routing through `ExceptionManager`, but may hide callback failure semantics from caller flow.

### Study notes
- This file is generated; manual edits are not durable.
- Callback lifetime and ownership are central: track where `PersistUntilCalled()` is used and whether native side guarantees callback invocation.
- When debugging async issues, inspect both conversion directions:
  - native pointer -> managed object in `NativeCallback`,
  - managed object -> native handle in `InvokeNative`.

