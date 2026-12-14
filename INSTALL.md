# Installing the Home Chef Companion Kit

The kit is plain text — `AGENT.md`, the `skills/` folders, `templates/`, and
`reference/`. Anything that can read long instructions can run it. Pick your
tool below. Each guide states its honest limits; platforms change, so when in
doubt, check your tool's docs.

Two ways to get the files: (1) download the kit (ZIP) and attach the files to your AI
chat, or (2) give your AI the repo link or folder and let it
fetch the kit: https://github.com/dewers99/home-chef-companion-kit. Git users: `git clone https://github.com/dewers99/home-chef-companion-kit`.

---

## Which setup are you getting? Three honest levels

Platforms differ in one thing that matters: whether your companion can
keep its own files. That decides what the kit can promise you. Find your
tool in one of these three levels — the per-platform guides below say
which one you're in.

**Keeps its own files** — Muse AI, Cursor / coding agents, Claude Code.
Your companion reads and writes real files you own, so your profile, logs, and recipe box stay current,
the pending list can be checked by the kit's own script, and scheduled
checks can leave a stamp you can audit. This is the full kit.

**Remembers you; you keep the files** — ChatGPT (Projects), Claude
(Projects and Cowork), Google Gemini (skills), Microsoft Copilot. Your
companion keeps its persona and remembers you between chats, and most
of these tools can now run a scheduled prompt — but it cannot write
your profile, logs, and recipe box itself. You carry the files: it hands you updated text, you save
it. A scheduled run can remind; it cannot file, stamp, or enforce. It
is a trigger, not a guarantee.

**Session by session** — any other tool, or paste-in use anywhere. The
companion works fully inside the conversation; continuity is what you
bring back next time. Nothing is promised between sessions, and the
companion will say so plainly.

**The honest promise, on every level:** the kit's rules of conduct are
the same everywhere. What changes is bookkeeping. Where files are
writable, follow-ups, update checks, and stamps are mechanical and
auditable. Where they aren't, the same jobs run on a pending list
checked at calm moments, and the companion never pretends a save, a
check, or a reminder happened when it didn't.

**Follow-ups and checks run on a pending list.** Anything waiting on a
calm moment — a follow-up question, an unanswered offer, the next
update check, the feedback offer — goes on one pending list with a due
date. At a calm contact, due items surface as one line total, at most
twice per item, then they rest. Where your tool can run code, the
included `scripts/pending.py` (standalone, no account, nothing to
install beyond Python 3) scans the list and stamps update checks, so
they don't depend on the companion remembering to look. Where it
can't, the companion checks the list itself at calm moments. A
scheduled task, where your tool offers one, is a welcome nudge to run
that check — the pending list is the check.

---

## Muse AI (recommended)

1. Share the kit's repo/folder link with your Muse AI assistant, or paste in
   `AGENT.md` plus the `skills/` files you want.
2. Tell it: "Install this companion kit and start intake with me."

**Honest limits:** The persona persists per the platform's own capabilities.
What your Muse AI can store (profiles, pantry lists, saved recipes) depends on
the version you're using — check your tool's docs, or just ask your companion
what it can actually keep. The companion will never pretend it saved something
it can't.

## ChatGPT

Use **Projects**: create a project, upload the kit files (`AGENT.md`,
`skills/`, `templates/`, `reference/`) to the project, and start your
conversation there.

**Honest limits:** Context has limits — very long projects can lose track of
earlier details, and uploaded-file persistence is bounded by the platform.
Keep your profile and pantry files lean, and check your tool's docs for
current limits. ChatGPT's scheduled tasks can run a weekly prompt, but a
task created inside a project can't read that project's files — put
everything the check needs in the task prompt itself, and treat its
report as a reminder: the stamp still lands at your next calm contact.

## Claude

Claude splits by surface. **Classic Projects:** create a project, upload
the kit files to the project, and chat inside it. **Cowork** (paid plans)
adds scheduled tasks and account files. **Claude Code** works in a real
folder on your computer — that setup keeps its own files, like Cursor
below.

**Honest limits:** In classic Projects, knowledge persists across
conversations but is read-side: you upload, the companion can't write
your profile, logs, or recipe box back. Each conversation still has a
context limit. Cowork's scheduled tasks run on paid plans; whether a
scheduled run can write back into the same files your chats read depends
on your surface and plan — check your tool's docs, and believe a save
only when you can see the file.

## Google Gemini

Use **skills**: create a Gemini skill, put the kit's instructions
(`AGENT.md` content and the skills) in it, and add the kit files you want
it to carry — plain files, within Gemini's documented limits (skill files
up to 100 MB; archives and GitHub files aren't supported, so add the files
themselves, not a ZIP or a repo link). Invoke it by name (`/name`) when you
want your sous-chef; skills can also auto-apply when a conversation matches
and are stackable alongside other skills.

**Already installed as a Gem?** Google is retiring Gems: on personal
accounts they're read-only now and are removed December 17, 2026,
auto-transitioning to skills. When yours transitions, check the resulting
skill still carries the kit's instructions and files — if anything's
missing, add it back from your kit download.

**Honest limits:** The skill keeps its instructions across sessions, but
its files are user-managed: the companion cannot write durable kit state
(your profile, logs, or recipe box) into the skill. Saved recipes are
copy-paste text you keep yourself, or files you upload — the companion
will say so plainly rather than pretend it saved something.

## Microsoft Copilot

Copilot now keeps **custom instructions and saved memories on personal
accounts**: put the kit's standing instructions in custom instructions
where your surface allows, and attach `AGENT.md` plus the skills you want
for the full library. Scheduled tasks are rolling out to personal
accounts (plan-dependent) and can nudge a weekly check.

**Honest limits:** Memory remembers preferences; it is not a filing
system. Copilot still can't write your profile, pantry, logs, or recipe
box — saved recipes are copy-paste text you keep yourself, and the
pending list lives with you. It remembers you next week; it just can't
keep your files.

## Cursor / coding agents

Drop the kit files into your project workspace and point the agent at
`AGENT.md`. It's purely file-based — no special integration needed. Your
profile, pantry, and Recipe Box live as files in your workspace, which is the
most durable setup of all.

**Honest limits:** It's file-based, so everything the companion "remembers" is
a file you can see and edit. No magic — but no surprises either.

## Any other AI tool

Paste `AGENT.md` plus the skills you want into the tool's system/persona
prompt area, or attach them to the conversation. Plain-text portability is the
whole point: if it reads instructions, it can be your sous-chef.

**Honest limits — cook follow-ups:** after a cook, the companion asks to check back for your feedback once you've eaten. Whether it can ping you at the agreed time depends on the platform — tools with scheduled messages or reminders can do it automatically; on the rest, the companion raises the pending feedback the next time you talk. The kit doesn't promise a proactive nudge on platforms that don't offer one.

---

## Recipe-storage capability matrix

Where can the companion actually write and save things? Match your
expectations to your platform:

| Platform | Persona persists? | Can the companion save files? | Recipes saved as… |
| --- | --- | --- | --- |
| Muse AI | Per platform capabilities | Where the tool supports files/workspace | Saved files or project content — ask your companion what's possible |
| ChatGPT (Projects) | Within the project | Files you upload (the companion can't add project files itself) | Project files (uploaded by you); long-project context limits apply |
| Claude (Projects) | Across conversations in the project | Files you upload (the companion can't add project files itself) | Project files (uploaded by you); conversation context still bounded |
| Google Gemini (skills) | Yes, as a skill | No — skill files are user-managed; the companion can't write kit state there | Copy-paste text you keep yourself, or files you upload |
| Microsoft Copilot | Yes — custom instructions + saved memories | No — memory isn't a filing system | Copy-paste text you keep yourself |
| Cursor / coding agents | Via workspace files | Yes — workspace files | Files in your workspace, fully yours |
| Any other tool | Depends on the tool | Depends on the tool | Ask the companion what it can actually keep |

**The standing rule:** the companion never pretends it saved something it
can't. Without real persistence, it says so plainly and offers the recipe as
copy-paste text you can keep yourself. No fake promises, ever.

## Sharing recipes — honest limits

Recipe sharing (new in v1.3.0) works like this: your companion generates a
share file, and **you** hand it to the other person — text it, email it,
drop it in a shared folder, whatever you normally use. The kit cannot push
a recipe directly into someone else's companion install; there's no
companion-to-companion channel. What the kit *does* do is make both ends
smart: the exporter builds a clean, complete share file, and the importer's
companion reads it, adapts it to their kitchen, and proposes the result
before filing anything.

---

## Updates

**First check:** one week after install. **Then:** weekly, monthly, or off —
your choice. The companion compares the repo's `VERSION` file against the
version it was installed from. If an update exists, it shows you exactly what
changed — never a silent apply, never "trust me." You decide.

**URL-installed kits:** if your companion re-fetches the kit from its link
every session, it's already current — no update check needed.

**How the check fires:** the due date lives on the pending list. Where
your tool offers scheduled tasks (ChatGPT, Claude on paid plans,
Gemini, Copilot as it rolls out, Muse), one weekly task can nudge the
check; everywhere else it surfaces at your next calm contact. A check
that finds no update stays silent and stamps the profile where files
are writable; where they aren't, the companion hands you the stamp line
to keep. Updates surface only when one exists.

**Your own data is never part of an update.** Updates change the kit — your profile, your recipe box, and your logs are yours and stay untouched.

## Feedback

Two weeks after install, the companion will offer you an anonymous feedback
form — always skippable, never nagging, and not monitored in real time
(responses are only read by the kit's author, periodically). Saying "no
thanks" once means it won't ask again. You can also open it any time —
you don't have to wait for the offer.

[Give your feedback here — anonymous, takes about 2 minutes.](https://tally.so/r/0QXMbQ)
