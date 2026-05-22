# Research: sources/base-system/bash/lib/intl/langprefs.c
- Purpose: Determines OS-level default language preference list when environment variables are insufficient.
- Important symbols/config: `_nl_language_preferences_default`; platform helpers for macOS CoreFoundation and multiple Win32 API eras (MUI, ME, 95, system fallback).
- Dependencies: CoreFoundation (macOS) and Win32 registry/API functions, locale-name canonicalization helpers.
- Integration role: Supplies fallback multi-language preference chain consumed by `dcigettext` locale resolution.
- Risks: Platform APIs are complex and version-dependent; some branches are gated (`GETTEXT_MUI`) due limited testing.
- Study notes: Caches results statically to avoid expensive repeated platform calls.
