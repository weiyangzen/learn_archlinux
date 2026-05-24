# Research: sources/desktop/qtbase/src/android/templates/res/values/libs.xml

Source group: `group-014122-89d49ce7eab6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/android/templates/res/values/libs.xml`

### Purpose
Template Android resource file for Qt-on-Android deployment. It defines resource entries that are auto-filled by the deployment tool with library-loading metadata.

### Important Symbols / Configuration
- `array` `bundled_libs`: placeholder `%%INSERT_EXTRA_LIBS%%` for additional packaged native libs.
- `array` `qt_libs`: placeholder `%%INSERT_QT_LIBS%%` for Qt libraries to load.
- `array` `load_local_libs`: placeholder `%%INSERT_LOCAL_LIBS%%` for local/native libs load list.
- `string` `use_local_qt_libs`: placeholder `%%USE_LOCAL_QT_LIBS%%` (toggle-like config).
- `string` `bundle_local_qt_libs`: placeholder `%%BUNDLE_LOCAL_QT_LIBS%%` (packaging behavior).
- `string` `system_libs_prefix`: placeholder `%%SYSTEM_LIBS_PREFIX%%` (name/prefix resolution for system libs).
- Explicit warning comment: file is generated; manual edits are not intended.

### Dependencies
- Android resources system (`res/values` XML schema).
- Qt Android deployment tooling that replaces `%%...%%` tokens.
- Downstream Android/Qt runtime components that read these resources for native library loading behavior.

### Integration Role
Sits at the handoff point between build/deployment metadata and app runtime loading logic: deployment injects concrete lib lists/config, runtime consumes them to decide what to load and from where.

### Risks
- Manual edits are likely overwritten during deployment.
- If token substitution fails, arrays/strings may remain empty or unresolved, causing missing-library load failures.
- Incorrectly populated prefixes/toggles can shift loading from bundled to local/system libs unexpectedly.

### Study Notes
- This file is a pure template, not final runtime config.
- To understand real behavior, trace where deployment populates each `%%...%%` token and where Android-side Qt loader reads these resource names.

