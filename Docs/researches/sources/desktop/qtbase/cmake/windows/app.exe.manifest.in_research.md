# Research: sources/desktop/qtbase/cmake/windows/app.exe.manifest.in

Source group: `group-013365-3d26af48b752`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/cmake/windows/app.exe.manifest.in`

**Purpose**
- Template for a Windows application manifest used during Qt/CMake builds.
- Declares app identity, OS compatibility, long-path support, and requested execution level (UAC behavior).

**Important symbols / configuration**
- `@QT_WINDOWS_APP_PROJECT_IDENTIFIER@`: substituted into `<assemblyIdentity name=...>`.
- `@PROJECT_VERSION@`: substituted into manifest version.
- `@QT_WINDOWS_APP_PROJECT_EXECUTION_LEVEL@`: substituted into `<requestedExecutionLevel level=...>`.
- `supportedOS` GUID `{8e0f7a12-bfb3-4fe8-b9a5-48fd50a15a9a}` marks Windows 10/11 compatibility.
- `<ws2:longPathAware>true</ws2:longPathAware>` enables long path awareness in manifest metadata.

**Dependencies**
- Windows manifest schemas/namespaces:
  - `asm.v1`, `asm.v2`, `asm.v3`
  - `compatibility.v1`
  - `SMI/2016/WindowsSettings`
- CMake/template substitution pipeline that replaces `@...@` tokens.
- Windows linker/resource embedding flow that attaches this manifest to `app.exe`.

**Integration role**
- Acts as a build-time input for Windows executable packaging in Qt Base CMake logic.
- Influences runtime platform behavior (UAC prompt level, long-path handling, OS compatibility reporting).

**Risks / caveats**
- Unresolved template tokens would produce an invalid or incorrect manifest.
- Mis-set execution level can cause unexpected privilege prompts or denied operations.
- Declaring long-path awareness without consistent path-handling assumptions in code can expose path-related edge cases.

**Study notes**
- Trace where the three template variables are defined in Qt’s CMake files.
- Verify how this template is configured and embedded (resource step vs linker manifest option).
- Compare with other Qt Windows manifest templates to understand when different execution levels/identity values are chosen.

