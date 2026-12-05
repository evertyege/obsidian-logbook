---
name: logbook
description: At the end of a meaningful agent session (code, research, decisions), write one summary note into the user's Obsidian vault and backlink it from the project note and daily note. Use when the user says "summarize this session", "log this to my vault", or when a session produced real work. Skip for greetings and one-line Q&A.
---

# Obsidian session summary

Turn the work done in this session into **one** Markdown note in the user's Obsidian vault, then link it into the notes that already exist. Append only: never rewrite or delete existing notes.

## 1. Find the config

Look for `.logbook.yml` in the vault root, then in the current directory. If neither exists, ask once for the vault path, use the defaults in `config.example.yml`, and offer to save the file. Never guess a vault path.

Config keys (all optional except `vault`): `vault`, `folder`, `filename`, `locale`, `frontmatter`, `protected`, `link`, `daily_note`. See `config.example.yml`.

## 2. Hard rules

- **Protected notes:** never open, read, search inside, link to by content, or edit any note whose frontmatter contains the configured `protected.frontmatter_key` (default `protected: true`), or anything under `protected.paths`. If a search hit lands on one, skip it silently.
- **No secrets in the note.** No passwords, API keys, tokens, Wi-Fi credentials, home addresses, phone numbers, card numbers, private keys. Describe them ("rotated the API key") instead of quoting. Before writing, run `scripts/scan_secrets.py <draft-file>` if Python is available; fix anything it flags.
- **Append-only** for existing notes. Changing an existing note means adding a line or a section at the end.
- Do not create stub notes just to have something to link to.

## 3. When to write

Write a note when the session produced something: files changed, a decision made, research concluded, a bug found. Do not write one for chit-chat or a single quick answer. If a note for the same work already exists today, append a new `##` section to it instead of creating a second note.

## 4. The note

Before choosing tags, run `scripts/vault_tags.py <vault> --skip <protected paths>` (if Python is available) and reuse existing tags instead of inventing near-duplicates. It never reads protected notes.

Path: `<vault>/<folder>/<filename>` (defaults: `Sessions/{date} - {title}.md`). Title: 3 to 7 words, the outcome, not "Session summary".
For `locale: tr` the section headings are Turkish and the default folder is unchanged unless configured.

Use the template in `locales/<locale>.md` (default `en`). Sections: **What was done** (3 to 7 outcome bullets), **How** (path taken, key decisions and why, dead ends in one line each), **Outputs** (files, PRs, links), **Open items** (checkboxes), **Links**.

Write for someone who was not there and reads it in six months. Summarize; do not paste the conversation.

## 5. Link it in

1. Search the vault for the matching project, area, source or MOC notes by name and tags, in the folders listed under `link.search_folders`. Link only to notes that exist, with `[[wikilinks]]`. Put the best match in the `up` frontmatter field.
2. In the matching project note, add `- [[<note name>]]` under a `## Sessions` heading (create the heading at the end if missing).
3. If today's daily note exists, append one line linking the session note. If it does not exist, do not create it.
4. For person notes, link only; never touch their content.

## 6. Finish

Reply in one line: the note's name and the notes it was linked from.

## Rollup mode

When the user asks for a weekly or per-project rollup ("what did I do this week", "recap project X"):

1. Run `scripts/open_items.py <vault> --folder <folder> --since <date> [--up "<Project>"]` to gather open items deterministically.
2. Read only the session notes in range (never protected ones) and write one note `Rollups/{date} - Week recap.md` (or `<Project> recap`) with: outcomes grouped by project, decisions worth remembering, and the open-items list from step 1. Link each session note.
3. Append only. If the rollup note exists, add a new section.

An optional dashboard (Dataview) is in `templates/dashboard.md`; copy it into the vault if the user wants one. Do not create it unasked.
