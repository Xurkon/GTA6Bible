# Building a story progress catalog

I used vicerpf 0.17.1 to inspect build 1.0.2.1 offline. I started with zero named entries across 22 archives. After building the filename table I resolved **1,233,114 of 1,255,039 entries (98.3%)** with zero reported mismatches. I still have 21,925 unnamed entries, including 6,109 paths in my metadata and extensionless review list.

## What I could count

I found **1,085 distinct item identifiers** in the story collectible table. I counted definitions once per identifier. I inferred some family names by comparing groups with independent local observations.

| Family I identified | Definitions | How I interpret the count |
| --- | ---: | --- |
| Cards | 480 | I followed 18 category references. Victor has one definition despite two physical pickups. |
| Street art | 112 | I still need to verify individual scans. |
| Basketball hoops | 100 | I need a separate position crosswalk. |
| Style magazines | 45 | I keep these separate from generic reading material. |
| Watches | 34 | I cannot infer a combined style requirement from this table. |
| Reading material | 34 | I found two groups of 27 and 7. |
| Underwater discoveries | 33 | I matched Find 31 to the wreck location. |
| Ocio doubloons | 4 | I matched four position vectors to LC. |
| Other definitions | 243 | I left these unclassified. |

I found usable nonzero positions in 119 definitions across two vector attributes. I treat missing positions as unknown. For Victor I still need an independent physical pickup signal. A shared count of one cannot identify which copy I collected.

[Review the Ocio crosswalk →](../javimap/ocio.md){ .md-button .md-button--primary }

## How I reproduce the review

1. I verify the release checksums and match the CLI and Python package versions. I use the read-only MCP server for small inspections and the CLI for bulk conversion.
2. I compare `names stats` before and after `names build`, then inspect `names stats --unnamed`. I refresh the recursive path list when the build finishes. A partial cache can make a numeric filename match an unrelated search term.
3. I search metadata paths across nested archives with 30 overlapping filters. I preserve every matching category and count each file once. For example, a search for car also matches card.
4. I use decoded bytes for type inspection. I reserve `cat --raw` for stored bytes. I check the payload before choosing a decoder because a metadata extension alone does not identify the format.
5. I follow typed arrays from item to group and from each attribute selector to its value. I keep the source path and record index privately so I can audit every candidate. I leave missing requirements, names and prerequisites unknown.

## What still needs evidence

I reviewed a snapshot of 18,539 candidate files. I extracted records from 1,265 files, decoded 13,560 without classifying their contents, and left 3,714 binary files pending. Of 352,475 candidate records, 348,692 were generic scenario points. I found 212 entries in the story challenge array. I have yet to identify the subset that counts toward completion. I decoded progression and stat metadata, but have no verified weights, chapter gates, character restrictions or reward rules. My generic scenario coordinates include ambient activity. I need an explicit link from a point to an event definition before I count it as a random encounter.

I keep the archive extracts and searchable record dump off this site. I publish the method and aggregate findings so the search index stays small.

## Runtime checks

I distinguished the VISE 1.2.1 compatibility bridge from the standalone ViceHook runtime. They share a DLL filename. Loading ViceLua from the 0.38.0 package does not establish which bridge is active or whether its console tracer works. I check the loader log and a known positive trace before interpreting silence. I use local logs only.

[Read-only methods](../field-notes/methods.md) · [Validation checklist](../field-notes/validation.md)
