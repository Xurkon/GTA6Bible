# My auto-discovery research handoff

## Scope and evidence

I want story-mode completion from the game's own persistent state, with manual
ticks retained for anything I cannot identify reliably. My research targets
build 1.0.2.1. I have kept candidate mappings separate from live verification.
I have not certified any new mappings through this research.

My offline baseline covered 4,999 markers in 69 groups. I recorded 1,673
candidate mappings and 66 title-level book candidates, with zero new
`verified_live` entries. I classified 71 of 193 research inventory rows.
These counts describe my research, not confirmed individual completions.
I keep the underlying source-derived catalog and private evidence out of this PR.

## Provider findings

| Signal | How I would use it |
| --- | --- |
| Individual collectible count | Read a confirmed item key; check shared keys before assigning pins. |
| Multiple issue keys | Use a title-level OR only when the marker represents the title. |
| Qualified statistics | Require every necessary qualifier and threshold; preserve failed reads as unknown. |
| Content-location flags | Verify the flag's completion semantics and identifier before enabling a reader. |
| Burnt IPL | Preserve the full 64-bit hash and establish persistence independent of streaming distance. |
| Discovery names | Match species, model or kit semantics explicitly. Discovery alone does not complete every location. |
| Category totals | Display counts for context. I do not use totals to backfill individual pins. |

I found candidate identifiers for jumps, trials, races, venues, story tasks,
labs and other activities. Bridge and knife-flight anchors need geometry
review. For loot boxes, safes, SCOOP, hidden packages and events I still need
the actual persistent identifiers and completion semantics. I leave them manual.
I use category-total agreement as an observability check only.

## Validation and implementation plan

1. I review identifier provenance and marker identity before adding mappings.
2. I test unknown reads, shared keys, malformed hashes, multiple qualifiers,
   thresholds, 64-bit values and save-switch invalidation with offline fixtures.
3. I keep derived state session-only and preserve manual progress and settings.
4. I request an isolated preview with the game closed and backups made. I test
   a known collected item, an uncollected item, a natural pickup, a negative
   control, distance, loading and save reload before promoting a mapping.
5. I measure native calls and frame cost before enabling further providers.

## Victor and tracing

I observed the shared Victor key count move from 0 to 1 to 2 across two
physical pickups and persist after the tested reload. At 1, the count cannot
identify which location was collected. I keep the two markers separate until
I establish a persistent location-specific signal. My earlier VISE tracing
attempt did not establish a working dispatch hook. I will not bypass its guard.

I documented the offline OpenRAGE archive inspection in
[my script research](auto-discovery-script-research.md). My next step is to
resolve the relevant pickup callers and connect a specific notification to them.
Generic UI updates alone do not establish identity.

## Provenance

I use locally inspected sources for research and check licenses and source
terms before distributing any mappings. I exclude saves, raw logs, extracted
game scripts, proprietary assets and third-party datasets. I retain existing
license notices for material already bundled in this PR.

### Research location

I keep standalone research in GTA6Bible and implementation-specific guidance
in the relevant mod repository. I removed the two standalone research
documents from the current JaviMap PR diff. Their earlier commits remain in
the previous research history. I keep detailed evidence offline.

### Website preparation

I organized the research library into searchable project and methods
sections. I keep the detailed handoff in the ignored private archive.
I verified a strict site build and checked local links. I have not
published the site.

## Current publishing status

I published the sanitized research library through GitHub Pages. Updates to
the main branch now build and deploy automatically. I keep detailed evidence
and the full investigation handoff outside the published library.

The Victor placement investigation remains under review.

## Local identifier crosswalk

I matched 1,673 review mappings across 41 JaviMap groups against local LC
sources and the existing JaviMap associations. LC's keyed source includes
meteorites, even though the older installed data file alone does not provide
those keys. I retained the records locally because source redistribution
terms vary. Location identifiers alone do not establish completion masks.

I pushed a reproducible importer and tests to the draft feature branch.
All 93 JaviMap tests passed. I kept live verification at zero and left
the installed mod unchanged. I still need a controlled pickup, an unaffected
sibling and a save reload before promoting any mapping.

## Overlap audit

I checked 1,673 review mappings across their map groups. I found no duplicate
marker IDs or group mismatches. One collectible key is shared by four watch
markers, and one supplemental Ocio key also appears in a gold-doubloon
candidate. I have kept both cases unresolved.

I found 26 cross-group marker pairs within 5 metres in two dimensions. I treat
these as proximity observations only. I found no shared individual stat
qualifiers or conflicting assignments against the existing bundled
collectible associations. I kept the detailed audit local and pushed the
reproducible audit tool and tests. All 95 tests passed.

## LC coordinates and item previews

I recorded the reported successful Ocio completion and its approximate delay.
I moved the supplemental Ocio entries into the existing doubloon list and
added a 500 ms polling interval. I left the source-coordinate entries out
of global totals.

I generated a local review with 90 mutual unique gold/Ocio candidates, 266
meteorite candidates and 17 underwater-discovery candidates within 10 metres.
I kept ambiguous assignments unresolved. I added a disabled, bounded preview
for selected items using LC coordinates. I have not installed or live-tested
this revision. All 99 tests passed.

## Placement correction and shared card guard

I removed the supplemental Ocio placement and kept the existing map groups.
I generated a local Doubloons-only crosswalk with 89 mutual unique candidates
and 14 unmatched markers. I kept these associations at candidate review.

I added a shared-count threshold of 2 for the two Victor markers. I have not
observed the getter return 2 in game. The threshold cannot identify the first
pickup. I retained manual ticking if the getter never reaches 2.

I pushed 2670f71 after 97 tests passed. I left the installed mod unchanged.

## Named Doubloons and Victor descriptions

I added JaviMap names, descriptions and areas to the local Doubloons review.
I retained the 89 unique coordinate candidates for review and left 14 markers
unmatched. I added a note to both Victor descriptions explaining the missing
individual location identifiers and the shared count-of-two rule.

I pushed 89aebae after 99 tests passed. I have not installed the revision.

## Doubloons testing overlay

I added an optional amber highlight and an LC unmatched filter to the existing
Doubloons list. I generated the local coverage file for 14 markers without a
unique LC association. I kept the markings separate from completion state.

I pushed 5ea9326 after 101 tests passed. I have not installed or live-tested
the overlay.

## Installed testing preview

I installed the approved Doubloons testing preview with the game closed.
I verified the installed hashes and preserved progress and panel settings.
I removed the obsolete Ocio preview file after backing it up. I retained a
local rollback copy and receipt. I have not launched the game.

## Precise Doubloons matching

I refined the crosswalk to require a mutual nearest match within one metre
and a clear second-place separation. I found 99 distinct candidates within
0.64 metres and excluded four Ocio-named markers. I kept the candidates
unverified and staged a disabled one-item pilot locally.

I pushed a86c234 after 103 tests passed. The installed overlay still reflects
the earlier review. I will verify a natural pickup, an untouched sibling and
a save reload before promoting mappings.

## Key Lento pilot

I installed the approved one-item pilot while the launcher prepared shaders
and the game executable was absent. I verified the backups and unchanged
progress and settings. I will check one pickup, its untouched sibling and
save persistence before promoting the mapping.

## LeonidaMap resource review

I checked the local LeonidaMap license notices. Its code is MIT, while its
game identifier table is GPL-3.0 with additional source notices. Its map data
has separate third-party terms. I kept the source data local.

I found 99 shared Doubloons keys and all 297 LC meteorite keys in the
LeonidaMap pool, which contains six additional keys. I observed substantial
coordinate differences between the maps. The sources also share upstream
data, so I still require controlled live verification. LeonidaMap provides
only one Victor binding for the shared key.

I pushed a local comparison tool and tests at `e9cc2f5`. All 106 tests passed.
I made no installation changes.

## Three wrecks linked

I recorded each pickup in order with Dive Watch and matched the reported names to distinct 0→1 transitions. I linked and installed all 18 entries. The coordinates are my character positions at the transition and may differ from object centers. I have yet to verify the installed links after reload.

### Santa Sierra

| Item | Identifier | X | Y | Z |
|---|---|---:|---:|---:|
| Santa Sierra Bell | `0x2B02365A` | -1881.109 | -7013.377 | -15.064 |
| Dividing Compass | `0x68E510EF` | -1882.388 | -7021.268 | -14.649 |
| Ornate Pocket Watch | `0x521B7E54` | -1870.659 | -6998.555 | -14.843 |
| Worn Doubloon | `0x0F8AC5DD` | -1867.208 | -6984.474 | -14.84 |
| Silver Hip Flask | `0xC138C2C1` | -1866.293 | -7027.2 | -16.782 |
| Brass Spyglass | `0x2708959B` | -1875.962 | -7034.73 | -15.55 |

### Cinco Torres

| Item | Identifier | X | Y | Z |
|---|---|---:|---:|---:|
| Ceremonial Plate | `0x6C8870A3` | -2575.534 | -6797.115 | -4.618 |
| Golden Glove | `0x4254A188` | -2563.53 | -6805.219 | -5.527 |
| Ancient Ceremonial Mask | `0x82C98B2B` | -2574.545 | -6820.788 | -7.06 |
| Rusty Doubloon | `0x28B6D5CB` | -2577.172 | -6811.221 | -6.337 |
| Sacred Necklace | `0xEED658E3` | -2564.449 | -6815.87 | -6.391 |
| Jade-Eye Cup | `0x52CA3266` | -2586.706 | -6806.949 | -5.495 |

### Lujuriosa

| Item | Identifier | X | Y | Z |
|---|---|---:|---:|---:|
| Jade-Lobe Tankard | `0x653A219B` | -2795.779 | -6904.748 | -9.338 |
| Shiny Doubloon | `0x2E399177` | -2816.429 | -6895.848 | -8.334 |
| Ceremonial Knife | `0x6DAB17F2` | -2795.686 | -6888.001 | -8.238 |
| Golden Statuette | `0xCB19EC97` | -2783.105 | -6896.726 | -9.154 |
| Golden Llama | `0x691FE532` | -2771.704 | -6905.157 | -9.386 |
| Ceremonial Bowl | `0x97B48F8B` | -2763.538 | -6920.351 | -10.472 |

I ran 122 JaviMap tests successfully and installed only the bundled catalog, preserving progress and settings. Next I will check automatic ticks and save/reload persistence in game.

## Discovery Watch

I am developing Discovery Watch as a separate read-only verification tool for the identifier work. It covers keyed collectibles, card groups, style magazines, weapon variants and weapon discovery names, and keeps the fast nearby-wreck polling used during my underwater collection tests. It records natural transitions with the identifier, site and character position.

The current tool covers 32-bit collectible keys, 123 weapon-variant stat tuples and 72 weapon discovery names using the tested VISE buffer layout. State flags, burnt IPLs and multi-stat objectives remain disabled until I have a corroborated getter ABI and controlled negative controls. Five watcher tests pass. Live card verification and save-reload validation remain open.

## Kenton's Treasure count correction

I corrected the checklist after reconciling the wreck totals. Kenton's Treasure contains 41 entries across Noche (7), Laxa (5), Santa Sierra (6), Cinco Torres (6), Lujuriosa (6), Bobcat (6) and Belpoint (5). I recorded identifier transitions for all 41. The remaining verification item is the JM completion and save-reload check for the newly linked Bobcat and Belpoint entries. Ocio's four doubloons remain a separate Gold Doubloons set.

## Underwater Discoveries status

I have links for all 33 Underwater Discoveries entries. The checklist says Partial because the 33 links are not the same as 33 controlled live confirmations. Noche's site and treasures are confirmed, while the remaining individual discovery transitions and persistence checks are still open. Bobcat and Belpoint are open seabeds without an exploration objective, so their treasure groups do not create a missing exploration flag in this category.

### Discovery Watch position history

I added an eight-second position history sampled every 0.1 seconds for all watched providers. On a transition I log the samples since the last valid read, bounded to that window, alongside the existing detection position. Loading and invalid player state clear the history. These are character positions and cannot establish the exact pickup frame on their own. I copied the updated script to the installed location. A running VISE session may need a reload or restart to use it. Seven mocked tests pass, including movement and loading checks.

### Position history log truncation fix

I found VISE truncates long history messages. I split history into complete samples on lines of at most 200 characters, grouped by identifier. I copied the fix to the installed script. Eight mock tests pass. I still need a live reload and a moving pickup test to verify the full history in VISE. A detection position alone can lag the pickup.
