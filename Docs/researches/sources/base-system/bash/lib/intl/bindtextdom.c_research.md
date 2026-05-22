# Research: sources/base-system/bash/lib/intl/bindtextdom.c
- Purpose: Implements `bindtextdomain`, `bind_textdomain_codeset`, and (Win32) `wbindtextdomain` domain binding state updates.
- Important symbols/config: `set_binding_values()` (core mutator), global list `_nl_domain_bindings`, default dir `_nl_default_dirname`, cache-bump counter `_nl_msg_cat_cntr`, lock `_nl_state_lock`.
- Dependencies: `gettextP.h` (`struct binding`), threading locks (`lock.h` or libc locks), platform branches for EMX/Win32.
- Integration role: Supplies runtime domain->directory/codeset mapping used by `dcigettext` and domain loading.
- Risks: Memory ownership is subtle (shared default-dir pointer vs strdup’d paths); mistakes can cause leaks/UAF. Relative path and platform path handling add portability edge cases.
- Study notes: List is maintained sorted by domainname to allow ordered insertion/lookup short-circuiting.
