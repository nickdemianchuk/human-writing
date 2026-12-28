# human-writing

A Claude Code plugin, `human-writing`, that helps agents write prose that sounds like a person
wrote it. It's based on Wikipedia's field guide
[Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing).

The guide describes the habits; the plugin turns them into instructions. Most of those are
about content: use the specific fact, name the source, stop when you're done. Swapping out
words like "delve" doesn't help much if the sentence had nothing to say.

## Install

```
/plugin marketplace add nickdemianchuk/human-writing
/plugin install human-writing@human-writing
```

To try it from a clone, run `claude --plugin-dir .` in the repo.

## Use

Claude loads the skill on its own when it's writing or editing text for people. You can also
call it:

```
/human-writing:write tighten docs/intro.md
```

To make sure a subagent always has it, preload the skill in the agent's front matter:

```yaml
---
name: release-notes
description: Writes release notes
skills:
  - human-writing:write
---
```

## The checker

`skills/write/scripts/check.py` finds the phrases and formatting that can be matched with a
pattern. It needs Python 3 and nothing else.

```bash
python3 skills/write/scripts/check.py draft.md
```

Leftovers from a chat, such as unfilled placeholders or "I hope this helps", are errors and
make it exit 1. Everything else is a warning, unless you pass `--strict`. The checker can't
judge context, so expect some false alarms. It isn't an AI detector, and a clean result
doesn't mean the writing is good.

Run its tests with `python3 -m unittest discover tests`.

## Disclosure

The plugin improves writing. It doesn't change who wrote it, so follow the disclosure rules
of wherever you publish. Wikipedia in particular restricts AI-generated text.

## Credits

The skill text and pattern reference are adapted from Wikipedia contributors' work under
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
