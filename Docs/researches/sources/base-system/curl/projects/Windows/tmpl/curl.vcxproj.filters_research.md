# Research: sources/base-system/curl/projects/Windows/tmpl/curl.vcxproj.filters

Source group: `group-001363-550ce3724981`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/curl/projects/Windows/tmpl/.gitattributes`
- **Purpose:** Enforces Windows line endings for solution templates in this directory.
- **Important symbols/config:** `*.sln eol=crlf`.
- **Dependencies:** Git attribute processing during checkout/commit.
- **Integration role:** Prevents EOL churn in generated Visual Studio `.sln` files.
- **Risks:** If not respected, CRLF/LF mismatch can create noisy diffs or VS parsing friction in legacy tooling.
- **Study notes:** Very targeted scope; only `.sln` is pinned, not `.vcxproj`.

## FILE: `sources/base-system/curl/projects/Windows/tmpl/README.txt`
- **Purpose:** Declares this directory as generator input, not directly edited/opened project files.
- **Important symbols/config:** Points to `generate.bat` in `projects/Windows` and legacy VS versions (2010/2012/2013).
- **Dependencies:** Generation pipeline outside this folder.
- **Integration role:** Acts as guardrail for contributor workflow.
- **Risks:** Manual edits here can be overwritten; misunderstanding can lead to editing generated outputs instead of templates.
- **Study notes:** Confirms `$...` placeholders in templates are intentionally unresolved in-source.

## FILE: `sources/base-system/curl/projects/Windows/tmpl/curl-all.sln`
- **Purpose:** Template solution that includes both `curl` app and `libcurl` library projects.
- **Important symbols/config:**
  - Placeholder: `Format Version $FORMATVER`.
  - Project GUIDs: curl `{5228...}`, libcurl `{DA6F...}`.
  - Explicit dependency: `curl` depends on `libcurl` via `ProjectDependencies`.
  - Large configuration matrix across `DLL/LIB`, `Debug/Release`, `Win32/x64`, and backend variants (`OpenSSL`, `libssh2`, `Windows SSPI`, `WinIDN`).
- **Dependencies:** `src\curl.vcxproj` and `lib\libcurl.vcxproj`; matching configuration names in both projects.
- **Integration role:** Top-level IDE entry point for building app+library together in legacy VS.
- **Risks:** High duplication in `ProjectConfigurationPlatforms`; generator mistakes can break one variant silently.
- **Study notes:** Naming conventions encode linkage and TLS/IDN backend choices directly in configuration names.

## FILE: `sources/base-system/curl/projects/Windows/tmpl/curl.sln`
- **Purpose:** Template solution for the `curl` executable project only.
- **Important symbols/config:** Same configuration matrix pattern as `curl-all.sln`, but only project GUID `{5228...}`.
- **Dependencies:** `curl.vcxproj` in same directory; relies on external `libcurl` artifacts via project settings rather than in-solution project reference.
- **Integration role:** Lightweight solution when developers only need tool-side build context.
- **Risks:** Without in-solution `libcurl`, dependency/version mismatches are easier if library outputs are stale.
- **Study notes:** Useful to compare with `curl-all.sln` to understand when project-level vs solution-level dependency is enforced.

## FILE: `sources/base-system/curl/projects/Windows/tmpl/curl.vcxproj`
- **Purpose:** Core MSBuild template for the `curl` executable with a large build-variant matrix.
- **Important symbols/config:**
  - Template tokens: `$TOOLSVER`, `$PLATFORMTOOLSET`, `$SUBDIR`.
  - Configuration matrix mirrored in `<ProjectConfiguration>` entries.
  - Output layout: `build\Win32|Win64\$SUBDIR\$(Configuration)\`.
  - Build mode switches:
    - `CURL_STATICLIB` set for `LIB ...` configs.
    - Debug links `libcurld.lib`; release links `libcurl.lib`.
  - Source placeholders: `CURL_LIB_CURLX_C_FILES`, `CURL_SRC_*` etc (injected during generation).
- **Dependencies:**
  - System libs: `ws2_32`, `iphlpapi`, `wldap32`, plus `secur32`, `bcrypt`, `crypt32`, optional `normaliz`.
  - Optional external stacks: OpenSSL (`libcrypto/libssl`) and libssh2 (`libssh2/libssh2d`), with relative library search paths.
  - Standard MSBuild imports: `Microsoft.Cpp.*`.
- **Integration role:** Encodes all compiler/linker rules for legacy VS project generation; bridges curl sources to selected TLS/SSH/IDN backends.
- **Risks:**
  - Very high duplication across `ItemDefinitionGroup`s increases drift risk.
  - Relative dependency paths (e.g., `..\..\..\..\..\openssl\...`) are brittle to directory layout changes.
  - Legacy flags/tooling assumptions (`ToolsVersion`, old VS compatibility) may not map cleanly to newer toolchains.
- **Study notes:** Best read by diffing one config family at a time (e.g., `LIB Release - LIB OpenSSL - LIB libssh2` vs base `LIB Release`) to isolate deltas in defines, deps, and lib directories.

## FILE: `sources/base-system/curl/projects/Windows/tmpl/curl.vcxproj.filters`
- **Purpose:** Visual Studio UI filter template for organizing files in Solution Explorer.
- **Important symbols/config:** Three filters with GUIDs and extensions: `Source Files (.c)`, `Header Files (.h)`, `Resource Files (.rc)`.
- **Dependencies:** Generated project item lists must map to these extension-based filters.
- **Integration role:** Cosmetic/developer-experience layer only; does not affect compile/link behavior.
- **Risks:** If item types/extensions diverge from expected `.c/.h/.rc`, files may appear ungrouped in VS.
- **Study notes:** Minimal and stable; usually low-maintenance unless new file types are introduced.

## FILE: `sources/base-system/curl/projects/Windows/tmpl/libcurl.sln`
- **Purpose:** Template solution for the `libcurl` project only.
- **Important symbols/config:** Same broad config matrix as other `.sln` templates; single project GUID `{DA6F...}`.
- **Dependencies:** `libcurl.vcxproj` in same directory with exact matching config names.
- **Integration role:** Dedicated library-focused build entry point for legacy VS users.
- **Risks:** Matrix consistency must be kept aligned with `curl-all.sln` and project template generation; mismatch can create unavailable configs.
- **Study notes:** Compare with `curl.sln` to confirm configuration naming parity across app/library-only solutions.

