# ViceHook API reference

I use the ViceHook API reference as the catalog of every function ViceHook.dll gives to C and C++ plugins, and every `vh` function a Lua mod can call: 358 exports and 286 Lua functions. Each function has its own page on the source site with its first release.

## Sections

| Section | Scope | Functions |
| --- | --- | --- |
| [Lua functions](lua.md) | The `vh` API, grouped by the official Lua guides | 286 |
| [C++ exports](cpp.md) | ViceHook.dll exports, grouped by subsystem | 358 |

## How I read the version column

The version beside each name is the first ViceHook release that introduced it. My installed ViceHook reports 0.34.0, so a function marked above 0.34.0 is not available to my current runtime until I upgrade. I confirm availability with `vh.version` or `getHookVersion` before relying on a newer function.

!!! note "Catalog versus behavior"
    A name in this catalog proves the function exists, not its return semantics or ABI. For game-state reads I require a corroborated native definition and a controlled test, as described in [Provider signals](../javimap/signals.md) and [Evidence standards](../field-notes/evidence.md).

## Starting points

For learning the API in order, the source site recommends the first Lua mod or the first C++ plugin, plus the Lua cookbook, the native list and the stability notes.

## JaviMap relevance

JaviMap uses the ViceLua `vh` API for native calls and frame callbacks. The functions I track most closely for read-only progress detection are `vh.native`, `vh.native_id`, `vh.buffer`, `vh.joaat`, `vh.on_frame`, `vh.game_state`, `vh.on`, `vh.version` and `vh.on_unload`. I keep input-related functions out of scope for progress detection so the mouse-input and controller work stays intact.

## Related research

- [Provider signals](../javimap/signals.md)
- [Research tooling](../tooling/index.md)
- [Source register](../field-notes/sources.md)
