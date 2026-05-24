# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-1/src/org/freedesktop/gstreamer/tutorials/tutorial_1/Tutorial1.java

Source group: `group-023802-3b833de982a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-1/src/org/freedesktop/gstreamer/tutorials/tutorial_1/Tutorial1.java`

**Purpose**
- Minimal Android `Activity` showing how to initialize GStreamer and call into native code.
- Displays a greeting in a `TextView` using a JNI-returned GStreamer info string.

**Important symbols / configuration**
- `class Tutorial1 extends Activity`: app entry screen for tutorial 1.
- `nativeGetGStreamerInfo()`: JNI bridge; expected to be implemented in native library (`tutorial-1`).
- `onCreate(Bundle)`: lifecycle hook performing init and UI update.
- `GStreamer.init(this)`: required runtime initialization before native/media use.
- Static loader block:
  - `System.loadLibrary("gstreamer_android")`
  - `System.loadLibrary("tutorial-1")`
- UI resources expected:
  - layout `R.layout.main`
  - `TextView` id `R.id.textview_info`

**Dependencies**
- Android framework: `Activity`, `Bundle`, `TextView`, `Toast`.
- GStreamer Android Java binding: `org.freedesktop.gstreamer.GStreamer`.
- Native shared libs packaged with app: `libgstreamer_android.so`, `libtutorial-1.so`.
- Generated Android resources (`R`).

**Integration role**
- Serves as Java-side bootstrap between Android lifecycle and GStreamer native stack.
- Demonstrates failure handling path for GStreamer init (toast + `finish()`).
- Confirms JNI/native linkage by using native-provided info in UI text.

**Risks / fragility**
- Library load failures (`UnsatisfiedLinkError`) if ABI packaging or names are wrong.
- `nativeGetGStreamerInfo()` may crash if JNI symbol/signature mismatches.
- `findViewById` assumes layout/id correctness; resource mismatch causes runtime issues.
- Error reporting is user-visible but minimal (toast only), no structured logging.

**Study notes**
- This file is intentionally simple: init, load libs, call one JNI method, update UI.
- Good first checkpoint when debugging Android+GStreamer integration: verify `GStreamer.init`, library loading, then JNI call sequence.


