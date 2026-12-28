---
name: write
description: Write or edit prose so it reads like a person wrote it - specific, plain, and free of common AI writing habits. Use whenever drafting, rewriting or reviewing text that people will read, such as articles, blog posts, docs, READMEs, emails, reports, PR descriptions, commit messages, comments and marketing copy, and whenever asked to humanize text, make it sound natural or less like AI, or check it for signs of AI writing.
---

# Write like a person

AI prose drifts toward the average: it drops the odd, exact fact and puts a flattering
generality in its place. "Inventor of the first train-coupling device" becomes "a
revolutionary titan of industry". Stock phrases are symptoms of that. Swapping them for
synonyms leaves the text just as empty, so fix the content first and the wording second.

## Before drafting

1. Know who is reading, what they need, and what form they expect. If the user or project
   has a style guide or existing writing in the same voice, match that over anything here.
   If a skill for a specific format is also loaded, such as one for resumes, follow it on
   structure and format. The rules here on facts and plain wording still apply.
2. List the facts you have: names, numbers, dates, causes, quotes. The draft is built from
   these. If the list is thin, look things up or ask, or write something shorter.
3. Never invent a fact, source, quote, link, anecdote or personal experience to make text
   feel human. If something the reader needs is missing, tell the user outside the draft.

## Content

- **Say what happened and stop.** Cut sentences that tell the reader a fact is important,
  reflects a broader trend, or shaped a wider discussion. If it matters, give the
  consequence: who did what differently afterward.
- **Cut trailing "-ing" commentary**: "..., highlighting its role", "..., ensuring
  reliability". Delete it, or turn it into its own sentence with evidence.
- **Name the relationship.** "Associated with" and "in connection with" usually hide a
  verb. Write "she ran the lab", "he taught violin there".
- **Name who said it.** "Experts argue" needs an expert. One source is one source, not
  "several publications".
- **Use sources without narrating them.** State an uncontested fact and cite it. Skip "his
  website identifies him as" and lists of the outlets that covered something.
- **Put caveats only where they change what the reader should do or believe.** Avoid "this
  should be treated as X rather than Y" and "this does not establish that Z" as reflexes.
- **End when you are done.** No recap, no "Despite these challenges", no hopeful outlook.

## Sentences

- Use *is*, *are* and *has*. Don't dodge them with "serves as", "stands as", "boasts",
  "features" or "represents".
- Prefer the ordinary word: *wrote* over *authored*, *used* over *utilized*, *moved* over
  *relocated*, *tried* over *attempted*, *died* over *passed away*.
- Make the claim directly. "Not just X, but Y", "It's not X, it's Y" and "Y rather than X"
  mostly rebut something nobody said. Keep the contrast only if a reader really would
  assume X.
- Don't pad lists to three. Give two items if there are two, five if there are five.
- Repeat a noun when it's the right noun. Cycling through synonyms confuses people.
- Commit where the facts support it ("the first", "the only", "the best of the four") and
  hedge in plain words where they don't ("perhaps", "tends to").
- Vary sentence length and punctuation because the thought calls for it. A row of clipped
  sentences is as mechanical as a row of long ones. Use em dashes sparingly, but don't ban
  them: text that never uses anything except commas and periods has become a sign too.

## Format

- Write paragraphs by default. Use a list for real lists and a table for data with rows
  and columns worth comparing.
- Avoid bullets that all open with a bold label and a colon, bold scattered for emphasis,
  emoji on headings, and headings over a paragraph or two of text.
- Use sentence case in headings unless the house style differs. Don't skip levels.
- Match the destination's markup. Don't paste Markdown where it won't render.
- Deliver only the text. No "Certainly!", "Here is a draft", "I hope this helps", unfilled
  `[placeholders]`, or notes to the user left inside it.

Emails, commits and PR text: say what changed and why, at the length a busy colleague would
use. Skip assurances ("carefully reviewed", "improved clarity and flow") and don't list
what you left alone unless a reviewer needs to know.

## Revising

1. Read the draft for meaning. For each sentence ask whether it could be pasted into a
   piece about a different subject. If so, make it specific or delete it.
2. Fix wording and format using the lists above. For a full review, or when you are asked
   which signs a text shows, read `${CLAUDE_SKILL_DIR}/references/patterns.md`.
3. If the text is in a file and you can run commands, run the checker:

   ```bash
   python3 "${CLAUDE_SKILL_DIR}/scripts/check.py" draft.md
   ```

   It matches phrases and knows nothing about context. Fix what deserves fixing and leave
   words that are correct where they are. Zero hits is not the goal.
4. When editing someone else's text, keep their meaning, facts, quotations and voice.
   Don't sand off quirks, and don't add slang, typos or fake opinions to seem human.
5. Check that every link, citation and number is real and says what the text claims.

## Example

Before:

> Founded in 1989, the institute serves as a pivotal hub for regional statistics,
> highlighting Catalonia's enduring commitment to data-driven governance.

After, using only what the source supports:

> The institute was founded in 1989. It is Catalonia's regional statistics office.

The second version is shorter because the first had only two facts in it.

## Judging whether text is AI-written

These are signs, not proof. People use all of these patterns, and untrained readers do
little better than chance at spotting AI text. Report which patterns you see and where.
Don't declare authorship from style alone.
