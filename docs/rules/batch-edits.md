# Batch in-place edits require dry-run + backups

When writing a script that transforms many files with regex/pattern replacement, the default must be a non-destructive mode (write to `<name>.cleaned.<ext>` sibling files, or a separate output folder). Only overwrite originals after a dry-run has printed per-file word-count / line-count deltas and a human has confirmed none of them are surprising.

Any single file that shrinks below ~70% of its original size is a red flag until inspected — an over-broad regex can silently truncate content.

Line endings: the repo holds both LF and CRLF files (`docs/scripts.md`, `docs/project_facts.md` and `TASKS_INDEX.md` are committed with CRLF; `README.md`, `TASKS.md` and `CLAUDE.md` with LF), and git converts nothing (`core.autocrlf` is false and there is no `.gitattributes`). A tool that rewrites the line endings therefore turns a one-line change into a whole-file diff. `sed -i` in Git Bash does that: it writes LF, also when only one line matches. Use the Edit tool, or a script that reads and writes bytes, and append to a file in the endings it already has. To check, with git permission: `git ls-files --eol <file>` shows the committed and the working-copy endings, and `git diff --stat` should equal `git diff --ignore-cr-at-eol --stat`. Precedent (T174, 2026-12-18): a one-pattern `sed -i` flipped `docs/scripts.md` from CRLF to LF, and the same check found three older whole-file diffs of this kind in `README.md`, `TASKS.md` and a deliverable.

Convention exists because of the T73 investor-update incident where two files silently lost ~90% of content to a signature-start regex that matched markdown horizontal rules.
