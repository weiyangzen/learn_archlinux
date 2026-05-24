# Research: sources/desktop/gtk/gdk/android/utils/deprecation-checker.java

Source group: `group-010466-2fea30178bf4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gdk/android/utils/deprecation-checker.java`

### Purpose
A small Java-based static checker that scans JNI ref-cache setup code (from `gdkandroidinit.c` via `stdin`) and reports when referenced Android APIs are marked `@Deprecated`.

### Key symbols and configuration
- `patFindClass`: extracts JNI class names from `FindClass(env, "...")`.
- `patMethod` / `patStaticMethod` / `patMember` / `patField`: parse ref-cache macros in C source.
- `signaturePartToArg`, `signatureToArgs`: convert JNI method descriptors (including arrays/object refs) into Java `Class<?>[]` for reflection lookup.
- `isMethodDeprecated`, `isFieldDeprecated`: reflective checks using `Class.forName`, `getMethod`/`getConstructor`, `getField`.
- Input scope is gated by comment markers:
  - `BEGIN DEPRECATION CHECK`
  - `END DEPRECATION CHECK`
- Run mode (from file comment):  
  `java -cp $ANDROID_HOME/platforms/android-$SDKVER/android.jar gdk/android/utils/deprecation-checker.java < gdk/android/gdkandroidinit.c`

### Dependencies
- Java runtime with reflection support.
- Android platform jar selected by `$SDKVER` in `$ANDROID_HOME`.
- C source text containing expected JNI/macro patterns and marker block.

### Integration role
Acts as a build-time/maintenance guardrail for GTK’s Android backend JNI bindings: it flags deprecated Java APIs referenced by native-side cached methods/fields before runtime issues or long-term API drift accumulate.

### Risks and limitations
- Regexes are permissive (`.*`) and format-sensitive; macro/layout changes may break detection or overmatch.
- Uses `getMethod`/`getField`/`getConstructor` (public members only); non-public APIs would not be handled.
- Fails hard on first unresolved class/member/signature (`throws ...` from `main`), so one mismatch can stop the whole scan.
- `patField` assumes `"I"` in `isFieldDeprecated(..., "I")`; signature is effectively ignored for field lookup anyway.
- Uses class name from JNI string; missing class in selected `android.jar` causes immediate failure.
- Potential filename/class-name mismatch risk (`deprecation-checker.java` vs public class `DeprecationCheckParser`) depending how the file is actually stored/executed.

### Study notes
- Output is sent to `stderr` (`System.err.printf`), not `stdout`.
- The tool is intentionally narrow: it only inspects lines inside the explicit deprecation-check block.
- Good candidate for hardening: tolerant error collection, stricter regex groups, and explicit handling/reporting for unresolved symbols.

