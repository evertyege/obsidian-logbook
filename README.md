# obsidian-logbook

![ci](https://github.com/evertyege/obsidian-logbook/actions/workflows/ci.yml/badge.svg) ![license](https://img.shields.io/badge/license-MIT-blue)

An agent skill that ends a work session by writing **one summary note** into your Obsidian vault and linking it into the notes you already have. No plugin, no server, no sync layer: the agent reads and writes Markdown files.

Your agent sessions disappear into chat history. This turns each meaningful one into a note you can search, link and revisit: what was done, how and why, outputs, open items.

## What it does

- Writes `Sessions/YYYY-MM-DD - <outcome title>.md` with frontmatter and five fixed sections ([example](examples/session-note.md)).
- Finds the matching project/MOC note and sets it as `up:`, appends `- [[note]]` under `## Sessions` in the project note, and adds one line to today's daily note if it exists.
- Appends to today's note instead of creating a duplicate when the work is the same.

## Extras

- **Tag reuse:** `scripts/vault_tags.py` lists tags your vault already uses, so notes don't get `billing`, `Billing` and `payments` for the same thing.
- **Rollups:** ask for a weekly or per-project recap; `scripts/open_items.py` collects open checkboxes deterministically, the agent writes the recap.
- **Dashboard:** `templates/dashboard.md` (Dataview): recent sessions, open items, in-progress, sessions per project.
- **Tests + CI:** the scripts are unit-tested, including that protected notes and paths are never read.

## What it refuses to do

- Touch notes marked `protected: true` (key configurable) or anything under protected paths.
- Write secrets. `scripts/scan_secrets.py` checks the draft for keys, tokens, credentials, card numbers and IBANs before it is saved.
- Rewrite or delete existing notes. Existing notes only ever get an appended line.
- Create stub notes just to have a link target, or the daily note.

## Install

**Claude Code**
```bash
git clone https://github.com/evertyege/obsidian-logbook
cp -r obsidian-logbook/skills/logbook ~/.claude/skills/
```
Then say "summarize this session to my vault", or let it trigger itself at the end of real work.

**Codex / any agent that reads `AGENTS.md`**: copy the skill folder into your repo (or anywhere on disk) and append `adapters/AGENTS.md.snippet` to your `AGENTS.md`, fixing the path.

**Cursor**: copy `adapters/cursor-rule.mdc` to `.cursor/rules/` and the skill folder next to it.

**Gemini CLI**: add the same text as the AGENTS snippet to `GEMINI.md`.

Only the Claude Code path loads `SKILL.md` natively. The others work by pointing the agent at the same file, so they depend on the agent following the instruction.

## Configure

Copy `skills/logbook/config.example.yml` to your vault root as `.logbook.yml`:

```yaml
vault: ~/Documents/MyVault
folder: Sessions
filename: "{date} - {title}.md"
locale: en            # en | tr
protected:
  frontmatter_key: protected
  paths: ["Private/"]
link:
  search_folders: ["Projects", "Areas", "MOCs"]
```

You can rename frontmatter keys to match your own vault. Without a config file the agent asks for the vault path once and uses the defaults.

## Locales

`locales/en.md` and `locales/tr.md` are the note templates. To add a language, copy one, translate headings, and set `locale`.

## Limits

- The agent decides what counts as a "meaningful" session; the skill gives it criteria, not a guarantee.
- Link discovery is name and tag search over the folders you list. It will miss notes with unrelated names.
- The secret scanner is a regex safety net, not a guarantee. Read the note once in a while.

## License

MIT
