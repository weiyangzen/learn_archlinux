# Research: `sources/base-system/bash/alias.c`

## Purpose
Implements Bash alias storage and expansion logic (hash table CRUD plus token-aware line expansion for readline builds).

## Important symbols/config
- Globals: `HASH_TABLE *aliases`, `int alias_expand_all`.
- Core API: `initialize_aliases`, `find_alias`, `get_alias_value`, `add_alias`, `remove_alias`, `delete_all_aliases`, `all_aliases`, `alias_expand_word`, `alias_expand`.
- Flags in `alias_t`: `AL_EXPANDNEXT`, `AL_BEINGEXPANDED`.
- Readline-only tokenization helpers: `skipquotes`, `skipws`, `rd_token`.

## Dependencies
- `hashlib` interface (`hash_create/search/insert/remove/flush/dispose`).
- Parser callback `clear_string_list_expander` when deleting currently expanding aliases.
- Optional programmable completion integration (`set_itemlist_dirty(&it_aliases)`).

## Integration role
Backs `alias` builtin state and parser expansion behavior. `alias_expand` performs command-position aware expansion and supports chaining when alias values end in whitespace.

## Risks
- Manual token scanning is subtle; quoting/escaping edge cases can regress expansion behavior.
- Memory ownership is delicate around `hash_insert` keys and `alias_t` lifecycle.
- Feature split by `#if READLINE` means non-readline builds follow different paths.

## Study notes
- Track expansion control flow: `command_word`, `expand_next`, and backslash/quote handling.
- Verify interactions with parser state when alias entries are removed during expansion.
