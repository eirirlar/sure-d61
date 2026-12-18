---
name: create-task
description: Create a new T-numbered task in `TASKS.md` with the correct next T-number, activity tag and insertion position. Trigger when the user asks to "create a task", "add a task", "track this as a task", "make this T-whatever", or similar. Enforces archive-first search, the single continuous T-sequence across activities, and ascending-ID sort order.
---

# create-task

## When to use

- User says: "create a task", "add this as a task", "track this", "T-this", "add it to TASKS.md".
- A piece of work is being deferred and the user wants it captured for later.
- Processing the `## New items (unprocessed)` section at the top of `TASKS.md`.

## Procedure

1. **Search the archive first** for anything that already closes the request: look in `ARCHIVE_INDEX.md` and `TASKS_INDEX.md`, then search `ARCHIVE.md` with `grep -n "<term>" ARCHIVE.md | cut -c1-300`. Never read `TASKS.md` or `ARCHIVE.md` whole (commands for pulling out one task are in `docs/rules/agents.md`). If a closed task covers the same ground, surface it to the user before creating a duplicate.

2. **Find the next T-number** across *both* `TASKS.md` and `ARCHIVE.md`:

   ```bash
   grep -h "^### T" TASKS.md ARCHIVE.md | grep -oP 'T\d+' | sort -t T -k2 -n | tail -1
   ```

   The T-sequence is continuous across all activities (`[SURE]`, `[GEN2]`, `[COM]`, `[FUND]`, `[GENERIC]`). Use the next free integer. For a subtask of an existing parent, use `T<parent>.NN` (e.g. T106.07) and sort it under its parent.

3. **Pick the activity tag:**
   - `[SURE]` — SuRE WP6 (Horizon Europe FPV model chain, D6.1/D6.2 side).
   - `[GEN2]` — Gen 2 product development.
   - `[COM]` — Commercial.
   - `[FUND]` — Funding / EU reporting.
   - `[GENERIC]` — Cross-cutting / infrastructure / repo management. Use only when the task genuinely spans multiple activities or lives outside the main streams.
   - `[SUREWAVE]` is reserved and not yet in use — do not introduce it unilaterally.

   If the task spans two activities, pick the primary one.

4. **Write the task block** with the template in `docs/rules/agents.md` (section "Step 1: Write the task"). The heading keeps the form:

   ```markdown
   ### T<N> `[ ]` [TAG] <Title>
   ```

   The fields below it are Filed, Goal, Background, Decided with the user, Read, Steps, Division of work, Checking, Stop and ask, Verification, Done when, Estimated effort, Depends on / delivers to and Files affected, separated by blank lines. A small task needs only Goal, Read, Done when and Estimated effort. The estimate is one of 3, 5, 8, 13, 21, 34, 55 or 89 minutes (see the *Estimates and actual effort* rule in `CLAUDE.md`). The task is good enough when an agent can solve it without the conversation it came from. If blocked, use `**[BLOCKED — needs input from PERSON/ORG]**` on its own line.

5. **Insert at the right position.** Tasks in `TASKS.md` are sorted ascending by T-number — never append to the bottom without checking. Consult `TASKS_INDEX.md` (script-maintained flat TOC) to find the right insert point, then insert the task block into the `## Tasks` section between the preceding and following `### T<n>` headers. Subtasks sort under their parent.

6. **Regenerate the indexes.** Run `python scripts/rebuild_task_indexes.py`. This rewrites `TASKS_INDEX.md` and `ARCHIVE_INDEX.md` from the master task files. Never hand-edit the index files — the next regeneration will overwrite the edit. See the *Task index files* rule in `CLAUDE.md`.

7. **Confirm with the user.** Report the new T-number, the chosen tag, and the insert position.

## Applicable rules

- `docs/rules/agents.md` — the task template, and who writes `TASKS.md` (the main session only; an agent never files a task).
- CLAUDE.md "**Task numbering**" — grep command above.
- CLAUDE.md "**Activity tag**" — every title starts with a bracketed tag.
- CLAUDE.md "**Task sorting**" — ascending by T-number across the file and the Index.
- CLAUDE.md "**Archiving tasks**" — never archive on your own initiative; search ARCHIVE before creating.
- CLAUDE.md "**Do not start tasks automatically**" — creating the task is the end of this skill. Do not start the work the task describes without a separate explicit instruction.
- CLAUDE.md "**File changes require confirmation**" — do not create a task from a casual mention. Wait for a clear "add this as a task" or equivalent.

## Historical references

- T173 — the first task written with the template in `docs/rules/agents.md` (division of work between the main session and agents).
- T125 — an earlier task (EUPI-PV budget position) in the free form used before 2026-12-18; older tasks keep that form.
- T126 — a closed meta-restructure task in `ARCHIVE.md`, uses the subtask form (T126.01/T126.02/T126.03) under a parent.
- T106 — large multi-subtask thread (T106.01 through T106.08), useful reference for how subtasks sort under their parent.
- T104 — in-progress (`[~]`) task with ongoing iteration under one entry, useful reference for when a task should stay open rather than being split.

## Known pitfalls

- **Appending to the end** instead of inserting in ID order — the file is sorted, not chronological.
- **Reusing an archived T-number** — the grep must cover both `TASKS.md` and `ARCHIVE.md`, not just one.
- **Wrong activity tag** — `[GENERIC]` is a catch-all, but overusing it hides real activity signal. Prefer the specific activity tag when the task is anchored in one stream.
- **Starting the task immediately after creating it** — these are two separate user instructions; wait for the second one.
- **Forgetting to regenerate the indexes** — `TASKS_INDEX.md` and `ARCHIVE_INDEX.md` are script-maintained. After inserting a new task block, run `python scripts/rebuild_task_indexes.py`. `--check` surfaces drift without writing.
