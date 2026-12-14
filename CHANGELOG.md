# Changelog

## Unreleased

(nothing yet)

## [1.5.0] — 2026-12-14

- **Three honest levels in INSTALL.md.** The install guide now opens with plain names for what each setup can actually do — *Keeps its own files*, *Remembers you; you keep the files*, and *Session by session* — with the promise stated per level: the conduct rules hold everywhere, bookkeeping is mechanical only where files are writable, and a scheduled run is a trigger, not a guarantee. Per-platform corrections ride with it (Copilot custom instructions and saved memories, the Claude classic/Cowork/Code split, the ChatGPT scheduled-task project-file limit).

- **Gemini installs skills-first.** The Gemini guide now creates a Gemini skill carrying the kit, with kit files as plain files within the documented limits; Gems appear only as a migration note. The honest limits stand: skill files are user-managed and the companion cannot write durable kit state there.

- **Pending list — the trigger floor.** AGENT.md gains a bounded follow-up floor: open items surface as one line total at a calm moment (never mid-cook or during urgent food-safety help), at most two follow-ups per item, then the item rests; a decline closes it.

- **Optional pending script.** `scripts/pending.py` (standalone, no account or network) scans the pending list for due items and stamps update checks; `templates/pending.template.md` defines the list. An enhancement where code can run — the procedural floor stands without it.

- **Food-safety holding check.** The food-safety skill gains a held-food check before any advice: time (2-hour rule), temperature (hot at or above 140°F, cold at or below 40°F, measured in the food), reheat once to 165°F; unknown time or temperature defaults to discard.

- **Update checks are silent, but stamped.** A check that finds no update no longer leaves a chat note; it stamps the profile and rolls the due date forward, and an available update still surfaces.
## [