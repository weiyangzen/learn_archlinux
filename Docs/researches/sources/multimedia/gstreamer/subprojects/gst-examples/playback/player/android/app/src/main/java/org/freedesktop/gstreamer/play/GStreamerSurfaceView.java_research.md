# Research: sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/android/app/src/main/java/org/freedesktop/gstreamer/play/GStreamerSurfaceView.java

Source group: `group-024020-9fca51749ca2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [GStreamerSurfaceView.java](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/android/app/src/main/java/org/freedesktop/gstreamer/play/GStreamerSurfaceView.java)
**Purpose**
Custom `SurfaceView` that sizes itself to video dimensions while respecting Android layout constraints.

**Important symbols / configuration**
- `media_width`, `media_height`: externally updated target media size (defaults `320x240`).
- `onMeasure(...)`: core sizing logic; handles `EXACTLY`, `AT_MOST`, `UNSPECIFIED` and preserves aspect ratio when both axes are flexible.
- `setMeasuredDimension(width, height)`: final measured view size.

**Dependencies**
- Android UI framework: `SurfaceView`, `View.MeasureSpec`, layout pass behavior.
- Upstream caller sets `media_width/media_height` (from `Play`’s video-dimension callback).

**Integration role**
Acts as the video rendering container for GStreamer output surface, adapting UI layout when stream dimensions change.

**Risks / caveats**
- Switch fall-through is intentional but non-obvious; easy to break during maintenance.
- Integer math may cause rounding/truncation in aspect ratio calculations.
- No guard against negative dimensions (only zero check), assuming upstream provides valid sizes.

**Study notes**
- Good example of Android measure-spec handling for media aspect-ratio views.
- Re-layout is triggered externally (`requestLayout`) after media size updates.

---

## [Play.java](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/android/app/src/main/java/org/freedesktop/gstreamer/play/Play.java)
**Purpose**
Main Android activity for sample playback: initializes GStreamer `Player`, binds UI controls, connects video surface, handles seek/time updates, and loads media URI from intent.

**Important symbols / configuration**
- `Player.init(this)` and `new Player()`: bridge into GStreamer playback stack.
- Wake lock: `PowerManager.FULL_WAKE_LOCK`, tag `"GStreamer Play"`, `setReferenceCounted(false)`.
- UI bindings:
- Play button: `player.play()` + `wake_lock.acquire()`.
- Pause button: `player.pause()` + `wake_lock.release()`.
- SeekBar listeners: progress display + `player.seek(progress * 1_000_000)`.
- Player callbacks:
- `PositionUpdatedListener` updates seek position.
- `DurationChangedListener` updates seek max.
- `VideoDimensionsChangedListener` updates `GStreamerSurfaceView` dimensions + `requestLayout`.
- Surface lifecycle:
- `surfaceChanged` => `player.setSurface(holder.getSurface())`
- `surfaceDestroyed` => `player.setSurface(null)`

**Dependencies**
- Android: `AppCompatActivity`, `SurfaceHolder.Callback`, `SeekBar` callbacks, `Intent`/`Uri`, `MediaStore`.
- GStreamer Java wrapper: `org.freedesktop.gstreamer.Player`.
- Layout/resource contract: `R.layout.main`, IDs for buttons/seekbar/surface/text.

**Integration role**
Coordinates Android UI/lifecycle with native playback engine: input URI -> player pipeline -> rendered video surface + transport controls.

**Risks / caveats**
- Time formatting bug: `updateTimeWidget()` feeds `Date(pos)`/`Date(max)` where values are seconds, but `Date` expects milliseconds.
- Wake-lock safety: `release()` can be called when not held (pause-before-play path), and lock is not explicitly released in `onDestroy`.
- Deprecated/legacy patterns: `FULL_WAKE_LOCK`; direct `MediaStore.Video.Media.DATA` access and file-path conversion from `content://`.
- Cursor handling lacks null/empty checks before `moveToFirst()`.
- Redundant nested `runOnUiThread` in video-dimension callback.

**Study notes**
- Callback threading pattern is explicit: player callbacks marshal to UI thread.
- `Player` time unit appears nanoseconds externally (seek/position/duration converted by `/ 1_000_000` for seconds in UI).

