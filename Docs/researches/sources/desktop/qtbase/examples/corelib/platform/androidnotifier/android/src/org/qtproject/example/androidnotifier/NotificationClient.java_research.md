# Research: sources/desktop/qtbase/examples/corelib/platform/androidnotifier/android/src/org/qtproject/example/androidnotifier/NotificationClient.java

Source group: `group-013464-4e4a280f430a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `NotificationClient.java` (`sources/desktop/qtbase/examples/corelib/platform/androidnotifier/android/src/org/qtproject/example/androidnotifier/NotificationClient.java`)

### Purpose
Provides a single static entry point (`notify(Context, String)`) to post a local Android notification for the Qt Android notifier example.

### Important Symbols / Configuration
- `NotificationClient` class: utility-style class with only static behavior.
- `notify(Context context, String message)`: builds and posts notification content from Qt-provided message text.
- Notification channel setup (Android O+):
  - Channel ID: `"Qt"`
  - Channel name: `"Qt Notifier"`
  - Importance: `NotificationManager.IMPORTANCE_DEFAULT`
- Notification visual/content fields:
  - Small + large icon: `R.drawable.icon`
  - Title: `"A message from Qt!"`
  - Body: `message` argument
  - Sound default: `Notification.DEFAULT_SOUND`
  - Accent color: `Color.GREEN`
  - Auto-cancel: `true`
- Fixed notification ID: `0` in `m_notificationManager.notify(0, ...)` (new posts replace prior ID-0 notification).

### Dependencies
- Android framework APIs:
  - `android.app.Notification`, `NotificationManager`, `NotificationChannel`
  - `android.content.Context`
  - `android.graphics.Bitmap`, `BitmapFactory`, `Color`
- App resource dependency:
  - `R.drawable.icon` must exist and be valid for both small and large icon usage.

### Integration Role
Acts as the Java-side notification bridge in the Qt Android example stack. Likely invoked from Qt/C++ (via JNI or Qt Android binding path) when the example wants to emit a system notification.

### Risks / Caveats
- Broad `catch (Exception)` only logs stack trace; no structured error reporting back to Qt side.
- Reusing notification ID `0` prevents multiple concurrent notifications from this client.
- Channel creation is repeated on each call (functionally safe, but redundant).
- `setDefaults(Notification.DEFAULT_SOUND)` uses older defaults API behavior; platform behavior can vary by Android version/channel settings.
- Color/icon rendering behavior differs by Android OEM/version; small-icon requirements are strict.

### Study Notes
- Good minimal reference for handling pre-O and O+ notification API split in one method.
- Demonstrates required channel-based builder constructor on Android 8.0+.
- Useful to compare with modern `NotificationCompat` patterns if expanding beyond example scope.

