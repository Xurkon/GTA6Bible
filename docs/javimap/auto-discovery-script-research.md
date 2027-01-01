# My offline script investigation

## What I verified

I used OpenRAGE 0.2.0's Windows x64 CLI in an isolated research folder. I checked
the release ZIP against the publisher's SHA-256 file. I did not install the
mod loader, change game files, or deploy JaviMap. My archive test used build
1.0.2.1 and the executable belonging to that installation.

I found the story programs one archive level below
`pack/story000/story000_script.rpf`. Its second top-level entry (index 1 in my
build) is an unnamed nested archive. OpenRAGE listed 745 programs in it.
The named `scriptdata_story000_final` entry is a different archive containing
2,309 resources; its empty program list does not mean the story has no scripts.
Likewise, the named `parseddata_final` archive contained resources, not programs.

I surveyed the native lists of all 745 extracted programs. All 745 commands
returned success. `discoverables` references the collectible count getter,
increment and time setter. `shared` references those functions and generic
UI notification natives. `shared.story000` and `gamemodes` also reference
collectible getters. These are static references, and do not establish which
function runs when I pick up Victor's card. I have not identified the actual
toast or proven a per-location key.

My literal byte search for the Victor key was inconclusive. One match in the
large `native` program was not found as a literal in its lifted output. It may
be incidental. Byte searches miss computed constants, table lookups and
indirect calls. I will not use this match as a mapping.

## Reproducing the read-only inspection

I used the official OpenRAGE release and its script decompiler documentation.
I inspected archive listings before selecting nested entries. I checked command
exit codes and kept extracted programs and raw logs outside the website.

## What I learned from following the callbacks

I first searched for direct calls to the increment helper. That missed method
references assigned to callbacks. I now search for the method name without
requiring parentheses, find its containing class, then follow allocations of
that class and assignments to the allocated object. Searching for writes to
`this` alone missed the initialization performed through local variables.

### Correction to my earlier receiver notes

I previously described a shared data type as the callback receiver. I had
followed a field used inside the callback. The enclosing class is in
`discoverables`. I found five allocations of that class there. All five use
the same initialization helper and assign a selector, together covering 0
through 4. Three initialize the optional reference to null. Two supply an
object. I found no direct notification call in the increment helper.

Both count reads and the increment use the same fixed key, which differs from
Victor’s. The surrounding logic references an underwater research facility.
As a cross-check, I interpreted the five nearby triples as IEEE 754 floats.
All five have negative elevations and each lies over 4 km horizontally from
both Victor markers under that interpretation. I treat the coordinates as
supporting evidence only. I am setting this callback aside for Victor.

In `shared`, the increment instead reads an instance field. The surrounding
code tests a broken entity bone and registers an entity destruction event.
I have no evidence tying that path to a card pickup. Repeated field offsets
in unrelated classes do not identify the same object.

## Reusable search checks

- I join extracted filenames to the program listing by archive hash. A missing
  entry name can still have a program label. I treat labels as leads.
- I count call sites separately from distinct native names. Across the 745
  programs I found 12 with collectible references. Eight contain 27 increment
  sites including the flagged variant. The program labeled
  `treasurehuntercharter` accounts for 16 of those sites.
- I use linked project output for missing functions. A standalone decompile
  omitted the increment in `discoverables`. A successful command can still
  report missing bodies. I check the diagnostic summary.
- I checked the string listings across all 745 programs for Victor’s surname,
  team and several card spellings without a hit. An empty string pool can
  still produce a nonempty CLI summary. I do not use it to exclude a program.
- I compare raw bytes without case conversion. I rechecked the apparent
  Victor match in `native` at an unaligned position. It remains unconfirmed
  as an instruction operand. A raw byte match alone cannot establish a key.

I keep the two physical markers under review. The existing bundled Ambrosia
mapping can still show a false positive. These observations do not change
the runtime or prove the origin of a saved manual check.

## Increment audit on build 1.0.2.1

I checked the instruction listings for the eight programs above. I compared
32-bit operands as unsigned values, including negative decimal literals
converted modulo 2^32. I kept the project index local and reused it with
`script disasm <program> --project <index> -o <private-listing>`. I checked
the project against the same build and program set before reuse.

| Program or entry index | Fixed item operands | Dynamic item operands | What I observed |
| --- | ---: | ---: | --- |
| treasurehuntercharter | 16 | 0 | I counted three distinct immediate values. |
| discoverables | 1 | 0 | I traced the underwater context above. |
| deviantcomplete and transgressorcomplete | 2 | 0 | I found one immediate in each. |
| gamemodes | 0 | 5 | I saw one metal detector context, three sites in a category or single-item helper and one reward path. |
| shared | 0 | 1 | I found the damage and destruction context above. |
| shared.story000 and unnamed entry 531 | 0 | 2 | I saw local variables supply the item operands. |

I found no Victor key among the 19 immediate operands. At all three flagged
sites in `gamemodes`, the third operand was a constant 0 or 1. I cannot use
that operand as a location identifier. Two sites iterate a category list,
and the third is near a reward lookup. I found no evidence that the two
boolean values correspond to the two Victor copies.

I still have eight dynamic sites and no demonstrated link from a physical
card to one of those paths. This audit covers the two named increment natives
in the story programs. Engine-side updates and other APIs remain possible.
I would prioritize tracing the origin of the item on a natural pickup and
checking for a separate persistent instance flag. I will keep any runtime
test passive until I can corroborate a getter and its argument types.

## Dynamic operands and the collection event

I followed the eight remaining increment sites in linked OpenRAGE 0.2.0
output for build 1.0.2.1. I distinguish a dynamic operand at the instruction
from the values that can actually reach it.

| Sites | Source I traced | Limitation |
| ---: | --- | --- |
| 1 | Entry 531 selects one of three nonzero constants and skips zero. | I excluded Victor from those three values. |
| 1 | The story helper takes the item from an event parameter, tests tally groups and increments only at count zero. | I cannot explain a second increment from one to two with that branch alone. |
| 1 | The shared destruction handler reads an inherited item field. | I have no link between the entity damage test and either card. |
| 1 | A game mode reads the item from the object passed by its caller and records metal detector use. | I found no card association. |
| 3 | One helper takes item, category and subcategory from the same input record. It either uses the item directly or iterates category entries. | I found the flag changes for the final iteration. I would not interpret it as a location. |
| 1 | A reward handler reads the item from a record supplied to its base class. | I found an early return for an already positive count. I cannot explain both increments with that branch alone. |

### A possible discovery signal

I found the same item field passed to the native labeled
`_SET_DISCOVERED_CONTENT_LOCATION` before the single-item or category
helper. The same class checks `_IS_DISCOVERED_CONTENT_LOCATION` with that
field under a script-area condition. I found no independent location key in
that pairing. The class also creates script areas from derived values. I have
no evidence those area identifiers persist. I did not invoke either native.

### Reproducing my event search

I used the archive entry hash to join the program list to extracted filenames.
I searched for references to each handler without requiring a call parenthesis,
then matched callback registrations by event type and numeric tag. I found
27 references to tag `0x24372C02` in the linked game modes program and one
in the linked shared program. Registration and removal can repeat the same
handler. These are separate counts from the 27 increment sites above.

I reproduced `0x24372C02` by applying lowercase JOAAT32 to
`EVENT_COLLECTIBLE_COLLECTED`. I treat that spelling as a hypothesis.
I did not find its literal ASCII name in the executable. I traced 11 distinct
game mode callback functions associated with this tag. Several compare a
single item argument to a configured key or read its category. I found no
separate location argument in those signatures. A callback signature alone
does not describe the entire underlying event buffer.

### Comparison with my existing passive capture

I found three sequences with Victor’s low 32 bits in an event-data buffer
match followed by two category reads and one subcategory read. Both wider
argument forms returned the same category each time, and the subcategory
was zero. One form is consistent with sign extension. The other has an upper
word of one. Both forms occur together in each sequence, so they do not
separate Ambrosia from the motel. I cannot attribute a particular event type
or successful buffer read from the filter match alone. I found no confirmed
link to a particular HUD toast.

I would next compare a location-specific persistent record between two
independent one-copy states, with a reload and an untouched control. I would
reject a candidate that follows only the shared count, nearby presence or
streaming. I have made no runtime changes or mapping promotions.

## Scenario points and physical pickup identity

I found a path in the linked game modes program that carries the scenario
point separately from the collectible key. I followed the callback through
the factory registered for collectible scenarios to its record builder.
I checked the coordinate native against the local build 1.0.2.1 catalog
and the instruction listing. The tools spell the name differently.

| Read I observed | Native ID | How I interpret the call |
| --- | --- | --- |
| Attached model set | `0xDA0E3E5D29E9B856` | I saw the handler reject a zero model set. |
| Scenario override | `0xAFE15833077E8610` | I saw a nonzero override take precedence over the model set. |
| Scenario coordinates | `0xDE9F8FD657BAD22C` | I found two sites in the constructed handler. Both use the point and a mode value of one. |
| Collectible GUID metadata | `0xB4FC8C80A0C07ECD` | I found a separate helper that reads the GUID attribute and checks whether the corresponding scenario point exists. |

I found the effective item key, position and rotation together in the
constructed record. I also found a point-indexed collection that is created
and cleared during the handler lifecycle. This gives me a way to look for
two placements sharing a key. I have no evidence that this collection is
saved. A single GUID attribute read by item key cannot by itself select
between two placements. I found no direct link from either Victor marker
to this handler yet.

I checked all 745 story program native lists by numeric ID. All returned
success. I found 17 pickup-item getter sites in two programs, including
inventory and selling logic, two GUID getter sites in the shared program,
and one entity persistence addition in game modes. I found no corresponding
per-placement completion read in those paths. I also saw a count helper
branch on pickup metadata and elapsed time. I cannot infer permanent
completion or a specific respawn interval from that branch.

### What I would capture next

I checked the previous ViceTrace log. Its point existence and activity
entries were frequency summaries. I found no argument records for the
three scenario reads above. I cannot tie that capture to a physical point.

I would first confirm passive trace readiness and take a short idle control.
I would capture the three scenario reads during approach to one visible
copy, before collection, with a checkpoint while tracing. I would repeat
at the other location and group calls by thread, point arguments and time.
I would check whether the tracer actually records the full coordinate
return and whether the effective key matches Victor. I would stop if those
values are unavailable. I would never invoke a guessed getter signature.

A positive match would establish placement identity only. To validate
completion I still need a persistent signal that differs between motel-only
and Ambrosia-only progress, survives reload and distance, and leaves the
untouched sibling unchanged. Missing, inactive or unloaded points stay
unknown. I made no game changes and promoted no mappings.

### Starlet Motel approach control

I confirmed that ViceHook 0.37.0 registered all three scenario filters and
stopped them after about 50 seconds. I approached the fridge without picking
up the card. My latest pre-trace Victor diagnostic was zero. ViceHook reported
zero calls and zero distinct records for each filter. I captured no point ID,
item argument or coordinates. I did not test a pickup or reload in this run.

I found a naming difference worth checking across tools. ViceHook calls the
first two targets population set and scenario point collectable, where the
local catalog says attached model set and scenario override. I match by
numeric ID and treat both sets of names as provisional.

I cannot distinguish earlier initialization, an unobserved engine path and
a tracing problem from this capture. I would first test a known active
scenario read as a positive control. If it logs calls, I would start the
three filters farther away before returning. I would keep the card untouched.

### Motel idle control

I counted 189,404 calls to 219 natives over 10.1 seconds beside the fridge.
Point existence and activity each ran 416 times. The collectible count
getter ran 293 times. This confirms script traffic during the control.
The totals cannot identify Victor. I will compare point arguments and
thread IDs during a short filtered capture before leaving the area.

### Filtered motel idle capture

I verified that all three filters stopped after about eight seconds. The
existence and activity checks each ran 288 times. Each logged one distinct
argument, the same point, and returned true in the recorded sample. The
collectible count getter ran 756 times and stopped logging new arguments
after 40 distinct calls. All 42 recorded calls used the same script thread.

I cross-checked those 40 item keys locally. The first matches a nearby Style
magazine and immediately precedes the point checks. The other 39 match
meteorite entries. I did not see Victor among the recorded keys. The cap
prevents me from ruling out other reads. Timing and shared thread alone
cannot assign the point to either the magazine or the card.

I will keep the point identifier private for comparison. I would move away
with tracing off and capture the approach from outside the immediate area.
I would look for a point whose model set or override returns the Victor key
and check coordinates independently before testing persistence.

### Gellhorn approach toward Starlet Motel

I verified a second approach capture lasting about 22 seconds. All three
filters stayed enabled until I stopped them. The model set, override and
coordinate reads each reported zero calls. No filter reached its logging
limit. I cannot infer a streaming boundary or exact arrival time from this
log. I will avoid repeating this route with the same filters. A short
key-filtered idle capture at the fridge can check for Victor without the
40-entry count getter limit observed above.

### Victor key idle control

I confirmed in the console log that the idle search watched 6,697 natives
for about nine seconds and stopped with zero matches. The trace file only
recorded the start for this empty search. I use the console log to verify
the stop. Zero matches does not establish that the card was missing.

I compared the three earlier Victor searches. All three contained the same
ten-call pattern by function and frequency. I counted one event-data match,
four category membership checks, two category reads, one subcategory read
and two metadata reads. The 11-call capture also had an earlier found-count
read. I cannot distinguish placements from that pattern. I would avoid
repeating the same idle test or collecting another copy for this filter.

## Persistence-oriented follow-up

I surveyed the native lists of all 745 story programs for a selected set of
discovery, loot, collection and persistence operations. I found matches in
66 programs. These are static references, not live call counts.

| Native | Sites | What I can conclude |
| --- | ---: | --- |
| `MISC::_SET_DISCOVERED_CONTENT_LOCATION` | 251 | I found discovery writes. |
| `MISC::_IS_DISCOVERED_CONTENT_LOCATION` | 104 | I found discovery reads. |
| `ENTITY::_SET_ENTITY_FULLY_LOOTED` | 60 | I found entity loot writes. |
| `ENTITY::_IS_ENTITY_FULLY_LOOTED` | 15 | I found entity loot reads. |
| `MISC::_GET_PERSISTENT_HASH_ACTIVE` | 4 | I found a possible persistence read. |
| `MISC::_SET_PERSISTENT_HASH_LIST_ACTIVE` | 10 | I found related list writes. |
| `MISC::_SET_PERSISTENT_HASH_LIST_INACTIVE` | 5 | I found related list writes. |

I have not established that any of these reads identifies Victor's physical
copies. Entity loot state may be transient, and discovery may precede pickup.
I would follow the persistent-hash arguments and their owners in linked
scripts, then look for a placement-specific read and a matching write path.
I would also establish whether the state survives a normal save reload.
I will not invoke an unverified native or treat absence of a streamed entity
as completion. Both Victor markers remain under review.

## Physical scenario flag follow-up

I scanned the native lists of all 745 story programs with OpenRAGE 0.2.0.
All commands succeeded. I found the following static call-site counts.

| Getter | Sites | Programs |
| --- | ---: | ---: |
| `TASK::_IS_SCENARIO_POINT_FLAG_SET` | 20 | 2 |
| `MISC::_GET_CONTENT_LOCATION_STATE` | 13 | 4 |
| `MISC::_GET_STATE_FLAGS_OF_CONTENT_LOCATION` | 39 | 6 |
| `MISC::_GET_PERSISTENT_HASH_ACTIVE` | 4 | 1 |

I linked the two programs containing the scenario flag getter. Nineteen
sites were in `gamemodes.story000` and one in an unnamed program.
I observed flag values 24, 27, 65, 78, 84 and 88. In the inspected
flag-24 paths I found scenario existence, ped task or scenario-type checks.
I did not find a link to Victor's collectible record in those contexts.
The flag numbers alone do not establish their meaning or persistence.

I also linked the program containing the persistent-hash getter. Its four
sites were in `gamemodes`. In the inspected paths I found conditional
activation of hash lists and corresponding deactivation. I could not tie
the hash to either Victor placement. This is not evidence of a saved
per-pickup flag.

I would next identify the scenario point's authored record in typed local
metadata and follow its identifiers to a read that distinguishes the two
placements. I would compare the result with the scenario handler's effective
item key and coordinates. If no persistent placement identifier is exposed,
I would leave the two markers under review and retain manual ticks. I have
not invoked any of these natives or changed the game.

To repeat the native-list scan locally, I run `openrage-cli script <program>
--natives --json` for each extracted story program and sum the `sites`
field by `hash`. I check exit codes and use numeric hashes when names differ.
I keep extracted programs and raw scan output outside the repository.

## Authored scenario-region search

I listed the nested Americas scenario-region archive in `levels.rpf` and
extracted its 1,000 records into private scratch space. I used OpenRAGE's
typed metadata decoder to inspect positions and fields. I used `--anyway`
for inspection because a GTA VI schema snapshot was unavailable. I have
not verified lossless round trips or resolved all hashed field names.

I decoded all 1,000 records without command failures and examined 231,675
position records. Within 15 metres of my approximate Ambrosia coordinate
I found nine positions; near Starlet Motel I found two. I found no GUID
field in those selected position records and no literal Victor item key
in the decoded XML, including its decimal representations. The positions
alone do not identify a card or a completion state.

I also checked `script.rpf` and `data.rpf` for checksum-verified PSIN
metadata and compared typed vector fields. I decoded 701 and 2,106 blocks
respectively without errors and found no vectors within 25 metres of the
two approximate targets in that pass. This does not exclude indirect
references, other metadata layouts or dynamically resolved keys.

I would next resolve the scenario-region field types and references for the
nearby records, then establish whether any record resolves to the effective
collectible key. I would require independent persistence evidence before
linking a marker. I kept raw metadata and decoded XML private, made no game
changes and promoted no mappings.

## Resolving scenario names

I compared the 11 nearby scenario positions against locally available names
using both the 32-bit case-folded Jenkins hash and the 64-bit case-folded
MurmurHash3 value described in OpenRAGE's hash implementation.
I checked the 64-bit implementation against its published `hello` vector.
One record resolved to the vehicle model `asterope2` by both hashes.
I could not resolve the other ten names or the five hashed field labels.
A name match identifies a candidate name, not a pickup or its saved state.

I found a more relevant asset in the local `data.rpf` listing,
`data/scenario/info/levdes_collectible_cards`. Its decoded metadata contains
480 distinct scenario names across 960 records, including 480 records with
model fields. None of the 480 scenario names matches the 480 bundled card
item keys. I found no direct reference to those scenario names in the
position records of the 1,000 scenario-region files. I also found no literal
Victor key in the card metadata. These searches leave indirect links open.

I would next resolve the model references in the card scenario definitions
and look for a placement or override that links one to the collectible key.
I would keep the two Victor markers under review until a controlled test
proves a persistent, independent state for each. I kept all decoded game
data private and made no game changes.

I also inspected the collectible prop-container metadata. Its 571 positions
fall within a small local coordinate range, consistent with container
transforms. I found no literal Victor key. I cannot use these positions as
world placements without the owning instance transform. The level-design
collectible archive contains drawable and fragment assets, while its metadata
archive contains map types. I found no direct pickup identity in that listing.

## Card model-reference follow-up

I examined the 480 full card scenario definitions and their paired
records. Each full definition has a nested pair of distinct 32-bit
references. Both reference fields contain the same set of 480 values in
different positions. I have not established their field names or whether
they represent model variants. The model pointer itself decoded empty.

I compared both reference fields and the scenario names against scalar
fields of the position records in all 1,000 scenario-region files.
Neither search found a direct match. The decoder used its inspection
override and I have not verified round-trip fidelity.

I would next inspect the level-design collectible map types and their
world-placement references. I would join model or archetype hashes to
typed placement records, retaining transforms and checking whether any
reference reaches the collectible item key. I would reject model-only
matches as evidence of saved completion. Both Victor markers remain
under review.

## World-index attempt

I tried OpenRAGE 0.2.0's world index against my install. It read one archive
and reported zero maps and zero archetypes. The query results therefore
provide no evidence about the GTA VI placements. I would use typed RPF9
listings and individual world files instead, after checking format support.
I kept the raw index and logs private.

## Collection browser hypothesis

I surveyed native references in 745 story programs without command failures.
The category enumeration native appeared in gamemodes, shared story logic
and one unnamed program. Category data getters appeared in gamemodes and
shared logic. I also found associated-item and part-found reads.

I have not identified the default collection browser’s rendering path or
confirmed that any of these reads supplies its entries. I would follow the
category enumeration callers into their consumers and look for UI bindings.
I would compare slot identity, associated items and any GUID metadata before
considering a physical pickup mapping. No native was invoked and no mapping
was promoted.

### Collection enumeration consumers

I followed two enumeration consumers in the linked story scripts. One
gamemodes path uses the returned items in a tracked-point context. Another
uses enumeration in an award-related path that increments found counts.
Shared story logic also iterates filtered results. These observations show
that enumeration is used for multiple purposes. I have not identified the
default menu renderer or demonstrated a Victor placement key.

I would next trace the shared logic's callers and its metadata fields toward
the menu data binding, then check whether Victor entries expose associated
item IDs or only a shared slot. I will keep any award paths read-only and
will not invoke them. Both markers remain candidate_review.

### Metadata and preview follow-up

I found a collection browsing candidate that cycles categories and items,
loads spawn models, and reads associated-item metadata. The linked calls
resolve to pickup-item and spawn-model readers. This supports the preview
interpretation, but I have not established that this is the default menu.

I also found a consumer that tries item metadata before category metadata.
A displayed title or model can therefore be inherited and is insufficient
to identify a physical pickup. I found a separate collection interaction
path that checks a found count for its item key. I have no evidence that
Victor's two locations receive distinct keys on that path.

I would next compare the menu candidate's item selection with the pickup
interaction's key source. I will keep both Victor mappings under review
until a controlled transition and reload distinguish them.

### Pickup key provenance

I traced the found-count check in the interaction candidate back to a field
assigned by its base object's initialization method. The same field supplies
the later found-count increment in that interaction. The preview path selects
a category item and resolves its pickup model. I have not traced the caller
that initializes the interaction field to a world placement.

The decompiler does not resolve that dynamic dispatch in this pass. I cannot
infer a location-specific key from the model or the preview. I would next
trace the interaction object's construction and initialization from the
world-placement path, then compare the resulting key for both locations.
Both Victor markers remain candidate_review.

### Interaction configuration field

I followed the interaction key's base type into its configuration reader.
The reader uses a 32-bit field hash. My case-insensitive JOAAT check matches
that hash to the candidate spelling `collectibleId`. The configuration
reader defaults the field to zero. This is a field-name hypothesis based on
hash equality, and I have not confirmed its schema name independently.

I found no matching named field or hash in the three previously exported
card/scenario/collectible-property samples. Those samples do not establish
where the interaction receives its configuration. I would inspect typed
interaction definitions for that field and follow their references to the
world instances. Both Victor markers remain candidate_review.

### Typed interaction-definition search

I extracted four local metadata bodies covering interaction definitions,
interaction type configuration, persistence mappings and collectible-card
scenario data. I found zero occurrences of the candidate field hash or the
shared Victor slot in their decoded body bytes.

I attempted an XML inspection of the interaction definitions. The converter
refused a lossless round trip because it could not represent one field's
attributes. I used its inspection override locally and treated the XML as
incomplete. I found no matching field name in that export.

This search does not exclude compressed, indirect or differently encoded
references. I would next inspect the scenario or placement configuration
reader that supplies the interaction object, using typed references where
available. I have no Victor placement proof and kept both mappings under review.

### Positive controls in placement data

I checked 480 candidate card keys against the decoded bodies. An aligned
little-endian scan found 13 distinct keys in the collectible-prop definition
and two distinct keys across 1,000 scenario-region bodies. I inspected two
prop matches in the XML and found them inside layout-slot metadata.

I found no direct occurrence of the shared Victor slot in those bodies.
The positive controls show that some candidate keys occur in these data
families. They do not establish the meaning of every match or link a key
to a world placement. The aligned scan can miss unaligned or indirect data.

I would follow the layout-slot metadata type and its references to container
instances, then check whether card placements use the same mechanism.
I have not established that this applies to Victor.

### Treasure tracing and LC behavior

I checked LC's doubloon implementation. Its ordinary doubloon rows use a
category total. When the found count rises by one, LC marks the nearest
eligible spot within its distance limit and saves that inferred tick.
The separate Ocio rows have individual keys and use the keyed reader.

I observed zero calls in the earlier short increment trace. That result
does not invalidate LC's count-based mechanism. I would reuse the count
reader for category totals and investigate individual keys before claiming
authoritative location completion. I would avoid another treasure trace
unless the exact treasure family or completion signal remains unclear.

### JaviMap category totals integration

I added separate game-category totals for Gold Doubloons, Cocaine Flamingos,
Basketball and Meteorites on the draft feature branch. I kept map ticks and
manual progress unchanged. The game category count is displayed separately
in the category detail panel after the initial scan.

I verified the map contains 103 Gold Doubloons markers. LC's ordinary
doubloon definition uses an aggregate count. Its four Ocio keys have no
separate matching map group, and only one Ocio position is within 10 metres
of a Gold Doubloons marker. I left those keys unlinked.

I ran 83 JaviMap tests successfully. I have not verified the new display
or native results in a live preview. I made no installation or game changes.

### Ocio Wreck preview integration

I added an optional Ocio Wreck group and keyed reader to the JaviMap
feature branch. I generated a local preview catalog from my LC source and
confirmed that the installed and fork definitions agree. I found no key
conflicts with the bundled JaviMap catalog.

I kept the generated data local because the source credits include separate
terms for treasure codes and map locations. I kept all four mappings at
candidate_review. I ran 86 JaviMap tests successfully, including mocked
found/missing reads and save invalidation. I have not installed the preview
or verified JaviMap's live display.

### Meteorites and Ocio listing correction

I found four existing Gold Doubloons markers explicitly named for Ocio and
one underwater-discovery marker named for the wreck. My earlier finding
covered the absence of a separate Ocio group and missed these named entries.
I have not proven the individual key assignments. I would review overlap
before installing the optional Ocio group.

I checked the latest trace. It reports call totals without the pickup's
arguments, so I cannot identify the traced meteorite from it. LC has 311
meteorite position rows without individual keys. JaviMap has 305 markers.
At 10 metres I found 277 mutually unique position candidates and three
ambiguous markers. These are review results, not verified identities.

I added a session notice for a valid +1 meteorite category count and a local
position-review tool. I kept individual pins manual. All 90 JaviMap tests
passed. I made no game or installation changes.

### Ocio overlap review

I compared all 24 one-to-one assignments between the four named gold markers
and the four LC positions. The best total distance is 75.6 metres and the
runner-up is 76.9 metres. They disagree on two assignments. Three LC
positions independently select the same nearest gold marker.

I found an underwater wreck marker 2.4 metres from one LC position. Its
label identifies the wreck. I have no evidence that it identifies a coin.
The named gold markers have some different descriptive cues, but I lack
game-side evidence linking a key to those landmarks.

I would keep the optional Ocio group uninstalled and verify existing markers
with a controlled pickup and reload. I saved the detailed comparison locally.

### Ocio supplemental progress

I incorporated the reported LC success as evidence for the four source
keys. I changed the JaviMap preview to show a supplemental Ocio progress
list without adding map pins or increasing global completion totals.
Existing named markers remain unchanged because I have not established
which key belongs to each one.

I ran 91 tests successfully and pushed the feature change at 556fb28.
The local catalog remains optional and uninstalled. I have not verified
the JaviMap display in a live preview.

### Controlled preview installation

I authorized the preview installation with the game closed. I backed up
the complete active JaviMap folder and separately preserved progress and
panel settings. I staged the committed files in an isolated preview folder,
then installed the reviewed Lua files and local Ocio catalog.

I verified that progress and panel settings remained byte-identical.
The local backup contains an installation receipt and the original mod.
Live validation remains pending until I launch the game normally.

### Discovery Watch

I am developing Discovery Watch as a separate verification tool. It records identifier, site, transition and character position for natural gameplay events. The source, generator and tests are on the `research/discovery-watch` branch and are intentionally excluded from the JaviMap PR code changes. Five watcher tests pass. Card transitions and save-reload persistence remain the next live checks.
