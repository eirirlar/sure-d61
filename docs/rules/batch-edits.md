# Batch in-place edits require dry-run + backups

When writing a script that transforms many files with regex/pattern replacement, the default must be a non-destructive mode (write to `<name>.cleaned.<ext>` sibling files, or a separate output folder). Only overwrite originals after a dry-run has printed per-file word-count / line-count deltas and a human has confirmed none of them are surprising.

Any single file that shrinks below ~70% of its original size is a red flag until inspected — an over-broad regex can silently truncate content.

Line endings: since 2026-12-18 every text file is stored and checked out with LF (`* text=auto eol=lf` in `.gitattributes`, the same rule as in `../stotte` and `../fjordgata30`). Git stores LF also when a tool has written CRLF on disk, so line endings no longer show up in a diff. To keep the files on disk LF as well, a script that writes a text file opens it with `newline="\n"`; Python's default text mode writes CRLF on Windows. To check, with git permission: `git ls-files --eol` shows the committed and the working-copy endings, and every text file should read `i/lf w/lf`. Before the rule the repo held both LF and CRLF files and git converted nothing (`core.autocrlf` is false), so a tool that rewrote the endings turned a one-line change into a whole-file diff. Precedent (T174, 2026-12-18): a one-pattern `sed -i`, which writes LF in Git Bash, flipped `docs/scripts.md` from CRLF to LF, and the check that followed found three older whole-file diffs of this kind.

Convention exists because of the T73 investor-update incident where two files silently lost ~90% of content to a signature-start regex that matched markdown horizontal rules.
