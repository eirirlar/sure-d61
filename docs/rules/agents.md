# Division of work between the main session and agents

Applies from 2026-12-18. Adapted from `../stotte/docs/agents.md` and `../fjordgata30/docs/arbeidsregler/agenter.md`, which hold the same setup for those projects.

This file governs the division of work, reading, the use of agents and checking. `CLAUDE.md` governs permissions (git and gh, files outside the project, installs, deletion, conversion to docx and PDF) and the writing rules, and those apply in full. If the two disagree on the division of work, this file applies and `CLAUDE.md` is corrected, with the user's approval.

**Departures.** The user can depart from the setup at any time: skip the checking, use other models, or have the main session do everything. A message in the conversation is enough and goes before this file. Claude does not depart on its own initiative, but suggests it when the setup suits the job badly. A departure from the checking level is noted in the task's solution. Nothing here is enforced technically.

## How it is used

Everything happens in one conversation. The user says in ordinary words what is to be done. The main session proposes who does what, takes changes, and starts the agents itself.

The user never has to restart Claude, switch model, choose an agent type or write commands, and Claude does not ask for it.

> **User:** I am thinking of solving the task about the Enova application for Skien havn. How would you do it?
>
> **Claude:** I suggest one Opus agent to write the application text, two Sonnet agents to pull the scheme's requirements and the cost figures from the stored documents, and one Opus and two Sonnet agents to check the result. Estimate: 21 minutes. Should the wave attenuators be in the cost base?
>
> **User:** Yes. One Sonnet is enough for the checking. Otherwise as you suggested. Solve it.
>
> **Claude:** *(starts the agents, and reports when the task is solved)*

| Step | Who | Result |
|---|---|---|
| 1. Write the task | Main session, with Sonnet for wide searches | A task in `TASKS.md`, once the user has said to file it |
| 2. Propose | Main session | A short plan with agents, checking and estimate |
| 3. Solve | `implementer` (Opus), with `worker` (Sonnet) for routine work | Finished text, calculation, model or script, with the task's verification green |
| 4. Check | `reviewer` (Opus) and `checker` (Sonnet) | A list of findings, no changes |
| 5. Close | Main session | The task recorded and closed, a short answer to the user |

The main session is the conversation the user sits in. From 2026-12-18, Opus with medium effort is the default, and the user picks Fable at start-up for heavy tasks. The setup works the same whichever model it runs on.

Four principles govern the rest:

1. The main session plans, delegates and decides. The agents do the heavy work, so the most expensive model reads least and the conversation stays short.
2. The user decides the setup. Numbers, models and checking in a proposal are recommendations.
3. Each file has one writer.
4. **No agent without a reason.** What the main session can settle with three or four lookups, it does itself. If more reading, searching or web fetching is needed, it goes to a `worker`.

## Permission to start agents

- The user's "solve it" (or "do it", "proceed", or a yes) to a proposal or a filed task that names the agents covers those agents, their checking and a second round with the same agents.
- A request to write or file a task covers one `worker` for the search in step 1.
- More agents than that, or agents for something else, need a new yes. An agent that failed may be started again without asking. A fork is also an agent.
- The approval holds until the task is closed, also when the user writes other messages in between. It is for that task only and does not carry over to the next task or the next conversation.
- It never covers what `CLAUDE.md` gates separately (git and gh, installs, deletion of the user's files, writing outside the project, conversion to docx or PDF). An agent has no wider permissions than the main session, and no agent asks the user directly: it stops, and the main session asks.

## Step 1: Write the task

1. Look in `TASKS_INDEX.md` and `ARCHIVE_INDEX.md`, and search `ARCHIVE.md`, for earlier work on the subject. Check `cases/<case>/INDEX.md` when the subject belongs to a case.
2. If a wide search through many or large files is needed, a `worker` does it. It answers with file, line and one short summary per hit. The built-in `Explore` agent is not used for this, because it can run on a more expensive model.
3. Read the few sources that decide what the task is about.
4. Ask the user open questions in chat, with a recommendation.
5. When the user has said to file it and the open questions are answered, file the task with the template below, at its place in the T-sequence, and run `python scripts/rebuild_task_indexes.py`. A task is never filed from a casual mention, and it is not solved before the user asks for it.

### Template

```markdown
### T<n> `[ ]` [TAG] <Title that says what the task is about>

**Filed <date>** on the user's instruction ("<quote>").

**Goal.** <the result, in one or two sentences>

**Background.** <only what is needed to solve the task>

**Decided with the user.** <decisions, with date>

**Read.** <files and sections, and what each is for>

**Steps.** <numbered>

**Division of work.** <what Sonnet does, and which files each agent writes to>

**Checking.** <level 0–3, the roles, and what each one checks>

**Stop and ask.** <steps that cannot be undone, and choices that are the user's>

**Verification.** <numbered, cheapest first: tests, a run on real input, the check-deliverable list, the rendered file>

**Done when** <requirements that can be checked afterwards>

**Estimated effort:** <3, 5, 8, 13, 21, 34, 55 or 89> minutes.

**Depends on / delivers to.** <tasks, each with its title>

**Files affected.** <files that will change>
```

The fields are separated by blank lines. A subtask has the heading `#### T<n>.<mm>` and sits under its parent. A small task needs only goal, read, done when and estimate. The numbering, tag, sorting and estimate rules are in `CLAUDE.md`. Tasks filed before 2026-12-18 keep their form.

At close the solution goes under the task as `**Solution (<date>).**`, followed by `**Actual effort:** Xm Ys (wall-clock)` and the `**Agents:**` line from step 5.

The task is good enough when Opus can solve it without the conversation it came from. Deletion, renaming in bulk, batch in-place edits and anything touching a document under "Locked documents" in `TASKS.md` always go under "Stop and ask", with a dry run or a copy required first.

For a deliverable, "Verification" names the `check-deliverable` skill, and opening the rendered file when the user has ordered a conversion. For a model or a script it names the tests and a run on real input. Verification comes before the checking and is not replaced by it.

## Step 2: Propose how the task is solved

When the user asks how a task can be solved, the main session reads the task and answers with a short proposal. Nothing is started. The proposal has:

- how the task is solved, in a few steps
- who does what: number of agents, model, what each reads and delivers
- the checking: how many, which model, what they look for
- the estimate, from "Actual effort" on similar tasks
- questions and choices that are the user's, with a recommendation

Agents are described by model and job ("two Sonnet agents that check the figures"), so the user need not know the names of the agent files.

Changes from the user apply without another round. Only what the user mentions changes; the rest of the proposal stands. If a change is unfortunate, say so in one sentence before starting, but follow the user's choice.

"Solve it" approves the plan and the estimate. Ask again only if the estimate has to rise substantially. If the user asks for a task to be solved without having seen a proposal, it depends on the task text:

- The task carries the estimate, and names the agents if it needs any (the template's "Estimated effort", "Division of work" and "Checking"). The plan is shown in two or three lines and the work starts at once, unless something under "Stop and ask" must be settled first.
- The task lacks the estimate, or needs agents it does not name, as with every task filed before 2026-12-18. If the work is under about two minutes and needs no agents, the main session solves it. Otherwise it shows the plan with agents and estimate and waits for one yes.

From that yes the task runs to a finished result before hand-over, as the *Autonomous tasks* rule in `CLAUDE.md` says: no stops between rounds.

If the user wants another model than the one in the agent file, set `model` when starting the agent.

## Step 3: Solve the task

1. The main session notes the start time (`date +%s` in Bash, the number written down, since shell variables do not survive to the next command) and starts the agents by the plan. Independent agents are started in the same message.
2. The `worker` agents first finish what the `implementer` needs.
3. The `implementer` does the judgement, the calculations, the code and the text, runs the part of the task's verification it has been given, and writes the solution text to `temp/<task>/solution.md`.
4. The main session looks over the result and runs or confirms the rest of the verification before the checking. It does not redo the work.
5. If an assumption fails, or a choice is needed, the agent stops and the main session decides. It makes the call itself when a reasonable interpretation exists, and asks the user in chat only for what is the user's to decide. The answer goes to the same agent with `SendMessage`.

Small tasks with no need for checking are solved by the main session itself.

### What Sonnet and Opus do

| Suits Sonnet (`worker`) | Needs Opus (`implementer`) |
|---|---|
| Pull requirements, amounts and quotations from named files | Decide which source applies when sources disagree |
| Convert inbox files and download law text with the project's skills | Interpret law, grant conditions and funders' criteria |
| Find every place an old figure, name or file name occurs | Set assumptions and conclusions in a model or a calculation |
| Run tests, scripts and builders and report the result | Change a cost model, a workbook builder or a conversion script |
| Sort images or files by fixed criteria | Choose the figures and the argument for a deliverable |
| Update documentation from an exact description | Text to funders, CINEA, consortium partners, authorities, the bank, the auditor, investors and customers |

Counts, sums, link checks and text searches are done with a script or `grep`, without an agent.

### When an agent pays off

Use an agent when at least one of these holds:

- The work produces much text the main session does not need afterwards, such as test logs, conversions and searches through large files.
- Two or more parts are independent and can run at the same time.
- The result is to be checked by someone who did not make it.
- More than three or four lookups are needed to find something out. A measurement on 2026-12-17/18 across the user's projects showed that the main session's own commands and their output were close to half of what filled the largest conversation, while replies from agents were under 1 %.

One linear chain of changes in the same files is not such a case; the main session or a single `implementer` takes it. Small, similar jobs go to one agent together. Normally two or three agents run at once, more only when the task has several clearly separate parts.

### The order to an agent

A new agent has not seen the conversation, so the order contains everything it needs:

```markdown
**Task:** <one bounded result>
**Read only:** <files and sections>
**Write only to:** <files, or "no files">
**Locked:** <documents under "Locked documents" in TASKS.md that are near the work, or "not relevant">
**Run:** <the scripts, tests and skills this agent runs, or "none">
**Rules that apply:** <rules from CLAUDE.md the job needs, written out>
**Stop and ask:** <the task's points, and what to do when something is missing or wrong: stop and report / small fixes allowed>
**Answer:** <form and maximum length, with file and line for each finding>
**Done when:** <requirements>
```

For an `implementer`, "Write only to" includes the solution file, `temp/<task>/solution.md`. The `implementer` loads `CLAUDE.md` itself. The other three do not, so "Rules that apply" carries what they need beyond their own file: the language of the text, the tone rules that matter for the job, the facts file as the canonical source.

Long results are written to `temp/<task>/`, and the agent answers only with the path and a short conclusion. A `reviewer` cannot write files and gives its findings in the answer. It reads text files only: no PDF, docx, xlsx or pptx. The main session makes sure what it needs exists as text first: the Markdown source, a workbook dumped with `scripts/xlsx_to_md.py` under `temp/<task>/`, or the builder script that defines the model.

## Step 4: Checking

Checking and verification are two things. The verification (tests, a run on real input, the `check-deliverable` list, the rendered file) is run first and must be green. The checking comes after it, is done by agents who did not make the result, and never replaces it.

The files are not changed while the checking runs. The level follows from what a mistake would cost:

| Level | Applies to | Opus `reviewer` | Sonnet `checker` |
|---|---|---|---|
| 0 | Lookups, small corrections, filing a task, index rebuilds | None | None; the main session checks it itself |
| 1 | Conversion and inbox processing, data extraction, documentation, internal notes. A short message to a partner or supplier who knows the matter, with no new figures, commitments or positions on money, terms or IP | None | One, against the original or the sources |
| 2 | Calculations, cost models and workbooks, scripts and skills. Technical notes and inputs to a partner's work (figures, geometry, load cases) | One | Two |
| 3 | Deliverables, applications, reports and formal letters to a funder, CINEA, the consortium, an authority, the bank, the auditor, an investor or a customer, and anything that cannot be undone | One | Two to three |

Every email or letter gets the genre check, at whatever level: at level 1 the single `checker` does it along with the facts, and from level 2 one `checker` has it as its part.

### Roles

| Kind of work | `reviewer` judges as | Each `checker` takes one part |
|---|---|---|
| EU deliverable or consortium report (SuRE, SUREWAVE) | The CINEA reviewer or the project officer: does the document answer what the grant agreement asks for | Figures and statements against the sources and `docs/project_facts.md`. Cross-references, figure numbers and the stand-alone rules. Genre |
| Grant application or report to a funder | Case officer at the funder, scoring against the scheme's criteria | Figures against the budget or the model. Statements against the sources and the scheme's rules. Genre, including field limits |
| Letter or email to an authority, the bank, the auditor, a partner or a customer | The recipient: credit officer, auditor, case officer with a legal eye, partner engineer | Quotations against the stored law text. Dates, amounts and names against `docs/project_facts.md`. Genre |
| Cost model, workbook, yield estimate or other calculation | The engineer or analyst who would audit it: method, assumptions, conclusion | Figures against the inputs and the verified original. Tests and edge cases. Knock-on errors in the documents that quote the model |
| Technical note or input to a partner's simulation | Structural or marine engineer at the partner | Numbers and geometry against the specification sources in `gen2/` and `sure/`. Genre, when it goes out as an email or a letter |
| Slide deck | A member of the audience it is for | Figures against the sources. Layout and missing content, seen on pages rendered to images under `temp/`; only when the user has ordered the deck built, and the main session or a `worker` renders the pages before the checking starts |
| Script, skill or repo tooling | Developer: logic, loss of data | Tests and edge cases. `docs/scripts.md` against the code |
| Conversion, documentation | None | Against the original |

The genre check is the one the *Review rounds include a genre reviewer* rule in `CLAUDE.md` asks for: one `checker` judges only the form against how a normal text of that kind looks (a normal email from a small company to its bank, a normal letter to an authority, a normal board paper), and leaves the content to the others. For Norwegian text the same `checker` also checks the translated terms and the number format in `CLAUDE.md`.

If two professions are both decisive, for example a credit officer and an auditor, the task may ask for two `reviewer` agents, with the reason given.

### How it is done

1. Start all the checking agents at once. They get the task, the files and the requirements, but not the maker's reasons for why the solution is right.
2. Each finding has a severity (MATERIAL or MINOR), file and line, what is wrong, and a short suggestion. "No findings" is a valid answer.
3. The main session verifies every material finding against the primary source, as [`subagent-outputs.md`](subagent-outputs.md) requires: a finding is a hypothesis, whatever role the agent was given. What holds goes to the same `implementer` for correction. The rest is rejected with a reason.
4. A finding that asks for a caveat, a hedge, an open question to a partner or a placeholder is weighed against the *No defensive caveats* and *Drafts are finished before review* rules in `CLAUDE.md`. It is taken in only when it changes what the reader should conclude or do. A statement from the user or from Sunlit Sea's own people is not weakened without asking the user.
5. A second round is taken only when material findings have been corrected, and covers only the corrections. The verification steps the corrections touch are run again first. One `checker` is enough for figures and text; the `reviewer` is used again when the method or the conclusion has changed.
6. Stop after two rounds. The main session settles what it can settle itself and lists those calls in the hand-over; what is the user's to decide is put to the user there.

In the second round the same agents continue, by `SendMessage`, so they need not read everything again.

## Step 5: Close

The main session puts the solution text into the task, records actual effort and status, considers `README.md`, `docs/` and `docs/project_facts.md`, and runs:

```bash
python scripts/rebuild_task_indexes.py
python scripts/rebuild_task_indexes.py --check
```

If agents were used, `.claude/worktrees/` is checked too (see [Worktrees](#worktrees)). The user takes care of git.

Cleaning up is part of the task. Before the task is reported as done, the main session makes sure that:

- no agent, shell or script from the task is still running. The message that an agent has finished can say that it still has work in the background; that is looked into at once, and what hangs is stopped
- what must survive from `temp/<task>/` (findings, reusable scripts, outgoing text) is moved into the repo proper, and the rest of the task's `temp/` subfolder is deleted
- what is left on purpose is named in the answer to the user

Only what was made in the task is deleted.

The user gets a short answer: what the result is, what the checking found, which calls the main session made, and what remains.

The solution gets one line on the agents, so it can be seen what pays off:

```markdown
**Agents:** 1 implementer, 2 workers, 1 reviewer, 2 checkers. Material findings: 2 accepted, 1 rejected. Rounds: 1. No worktrees left.
```

A role that repeatedly finds nothing material in one kind of task is left out of the proposal for that kind.

## Read as little as possible

`ARCHIVE.md` is about 0.6 MB and `TASKS.md` about 0.25 MB (2026-12-18). They are never read whole. The session-start checks in `CLAUDE.md` are for the main session only; agents read their task and the files in the order.

The way in is `TASKS_INDEX.md` and `ARCHIVE_INDEX.md`. One task with its subtasks, here T171:

```bash
awk '/^### T171 /{p=1;print;next} /^### T/{p=0} p' TASKS.md
```

Subtasks have `#### T<n>.<mm>` headings under their parent and are not listed in the index files. The subtasks of a parent, and one subtask alone (a full stop is written `\.`):

```bash
grep -n "^#### T106\." TASKS.md | cut -c1-200
awk '/^#### T106\.03 /{p=1;print;next} /^###+ T/{p=0} p' TASKS.md
```

The unprocessed bullets under "New items" in `TASKS.md`:

```bash
awk '/^## New items/{p=1;next} /^## /{p=0} p' TASKS.md
```

The documents under "Locked documents":

```bash
awk '/^## Locked documents/{p=1;next} /^## /{p=0} p' TASKS.md
```

Search with shortened lines, because the lines can be very long:

```bash
grep -n "search term" TASKS.md ARCHIVE.md | cut -c1-300
```

`README.md` (about 40 KB) and `docs/scripts.md` (about 65 KB) are looked up by section, not read through. `docs/project_facts.md` is read before drafting anything that names a proper noun or a figure.

A file that has been read in the session and has not changed is not read again. It counts as changed when an agent has written to it, or when the user has edited it or said they are editing it. The exception is source material for a deliverable, which is read again immediately before drafting, as the *Re-read source material* rule in `CLAUDE.md` says.

Command output goes to a file, and scripts are written to files. Both rules are in the user-level `~/.claude/CLAUDE.md` and in the `worker` and `checker` agent files.

## Keeping agents out of each other's way

- Written only by the main session: `TASKS.md`, `ARCHIVE.md`, `README.md` and `CLAUDE.md`. `TASKS_INDEX.md` and `ARCHIVE_INDEX.md` are written only by the script, run by the main session. Task numbers are given out only by the main session.
- `docs/project_facts.md`, `docs/scripts.md` and the case indexes are written by the main session, or by one `implementer` that has been assigned them.
- A deliverable has one writer at a time. Checking agents deliver findings, never edits.
- Locked documents. The order to any agent working near a document under "Locked documents" in `TASKS.md` names it. No agent edits, regenerates or converts it or its companions.
- Scripts that write many files are run by one agent at a time: the workbook and deck builders, the batch converters, the inbox pipeline. Batch in-place edits follow the dry-run rule in `CLAUDE.md` and stand under "Stop and ask".
- What builds on something else goes in sequence. The model comes before the documents that quote it, and the facts file before the deliverable. Separate deliverables, funders and work packages can go at the same time.
- If two agents need the same file, they run after each other, or they deliver text the main session puts in.
- Only one session at a time writes to `TASKS.md`. If several conversations are open, new tasks are kept in `temp/tasks/<name>.md` until the other is finished.
- Agents do not use git or gh, install nothing, and convert nothing to docx, PDF or pptx unless the user has ordered the conversion and the order says so. They never run LibreOffice.
- Agents read outside the project folder (for example `../thepressing` or `../stotte`) only when the order names the path, never write outside it, and do not start agents of their own.

## Agents and background work

Claude Code starts agents in the background and reports when each one finishes. The main session waits for the report; it does not poll, and it does not guess the result.

Commands an agent runs are run in the foreground. An agent leaves nothing running when it delivers. If a command it started has moved to the background and it cannot stop it, the agent reports the task ID and the main session stops the command.

## Cost and cache

Per token, Opus costs about half of what Fable costs and Sonnet about a quarter (Anthropic's price list as recorded in `../stotte/docs/agents.md`, checked there 2026-12-17). With a subscription the prices only serve to compare the choices.

**Measured usage.** One day (2026-12-17 to 2026-12-18) was measured across all projects: main sessions accounted for 89 % of the cost and agents for 11 %. Details: `docs/tokenforbruk.md` in the fjordgata30 repo (`C:/dev/src/fjordgata30`).

The cache reuses only an identical beginning of a conversation. That one agent has read a file does not make it cheaper for a new agent. Hence:

- The main session does not switch model. The whole conversation would have to be processed again. Other models are used through agents.
- **Several tasks can be handled in one conversation, but the conversation grows with everything the main session itself reads and runs.** Every call re-reads the whole conversation. In the measurement, conversations started at about 57,000 tokens and grew to 240,000–560,000.
- **A pause of more than an hour is expensive in a large conversation.** The main session's cache lasts one hour. After that, the whole conversation is written to the cache again on the next message. In the measurement that cost about 8 USD at API prices for a 500,000-token conversation on Fable.
- Take the second round soon. An agent's cache lasts 5 minutes after its last use by default. The agent still remembers the conversation after that, but it is processed again at full price.
- Use a fork only exceptionally. A fork inherits the whole conversation and runs on the main session's model. It suits a side job that needs most of what has already been read. It is never used for checking, because it inherits the reasoning to be checked.

Sources: Claude Code on [the cache](https://code.claude.com/docs/en/prompt-caching) and on [agents](https://code.claude.com/docs/en/sub-agents).

## Worktrees

Start agents without `isolation: "worktree"`, unless the agent's changes must be kept apart from the main folder. Without it the agent works directly in the project folder and no git copy is made. After every agent run, check `.claude/worktrees/` and note the result in the task's solution. The check and the cleanup are in [`agent-worktrees.md`](agent-worktrees.md).

## The agent files

The model, tools and standing rules of each agent are in `.claude/agents/`, and only there:

| File | Model | May change files |
|---|---|---|
| `implementer.md` | Opus | Yes, the files it is assigned |
| `worker.md` | Sonnet | Yes, the files it is given |
| `checker.md` | Sonnet | No. It has no editing tools, but it has Bash for running tests, so there it is the instruction that applies |
| `reviewer.md` | Opus | No, it has reading tools only |

The role of a `reviewer` (CINEA reviewer, case officer, credit officer, auditor, partner engineer, developer and so on) is given in the order.

The `implementer` loads `CLAUDE.md`, because it writes text and code that must follow the project's rules. The other three do not (`omitClaudeMd`, which needs Claude Code 2.1.271 or newer), so the hard stops they need are in their own files; any other rule they need goes in the order. When a hard stop in `CLAUDE.md` changes, the agent files are updated in the same change.

A new agent file reaches a session that is already running only after a delay. On 2026-12-18, when the four files were created, the running session answered "agent type not found" for the first few minutes and then listed the four types by itself; a session started after the files exist has them at once. Whether the four load can be tested without waiting, with a separate headless run: `claude -p --model sonnet --no-session-persistence < prompt.txt`, where the prompt asks for each agent to be started once with a one-line order.

`worker` and `implementer` have the `Skill` tool, so an order can name a project skill (`process-inbox`, `extract-pdf-with-images`, `last-ned-paragraf`, `check-deliverable`).
