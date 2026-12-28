# Signs of AI writing: pattern reference

Adapted from [Wikipedia:Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
and its [Style](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing/Style) and
[Markup](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing/Markup) subpages, by
Wikipedia contributors, read in December 2026. Licensed
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Condensed and reworded for
general writing, with fixes added. The original describes what editors observe on
Wikipedia; it is not a style guide, and some signs matter less elsewhere.

One match means little. Several in one passage are worth acting on.

## Contents

- [Content](#content)
- [Language](#language)
- [Format](#format)
- [Leftovers from a chat](#leftovers-from-a-chat)
- [Citations](#citations)
- [Summaries of changes](#summaries-of-changes)
- [Older signs](#older-signs)
- [What does not indicate AI](#what-does-not-indicate-ai)

## Content

| Pattern | Typical wording | Fix |
| --- | --- | --- |
| Inflated significance | stands as a testament to, pivotal moment, key turning point, reflects broader, setting the stage for, indelible mark, evolving landscape | Delete, or state the concrete consequence |
| Influence on "discussions" | has shaped debate about, contributed to wider discussions | Say who argued what |
| Proving notability | independent coverage, featured in, profiled in, national media outlets | Use what the coverage said and cite it |
| Narrating sources | records identify him as, is listed in, her profile lists | State the fact and cite it |
| Online presence filler | maintains an active social media presence | Delete |
| Tacked-on analysis | ..., highlighting / underscoring / reflecting / fostering / ensuring ... | Delete, or support it in its own sentence |
| Vague connection | associated with, in connection with, connected to | Name the relationship |
| Vague authority | experts argue, observers have noted, industry reports, some critics | Name the source; don't inflate one into many |
| Challenges formula | Despite its success, X faces several challenges... Despite these challenges... | Put real problems where they belong in the text |
| Generic sections | Awards and recognition, Challenges and legacy, Future outlook | Use a heading that describes the content, or none |
| Reflexive caveats (common since mid-2026) | should be treated as X rather than Y, does not by itself establish that, should not be confused with | Keep only caveats that affect the reader |
| Announcing gaps | not widely documented, based on available information, details are limited, maintains a low profile | Leave it out; never guess what is "likely" |

"Such as" before a list that is in fact complete is a smaller version of vague authority:
it implies more examples exist.

## Language

**Overused words.** Studies found these far more often in text written after 2022:
additionally (opening a sentence), align with, boasts, bolstered, crucial, deep dive, delve,
emphasizing, enduring, enhance, fostering, garner, highlight (verb), interplay, intricate,
landscape (abstract), meticulous, pivotal, robust, showcase, tapestry (abstract), testament,
underscore (verb), valuable, vibrant.

Take the list literally. Density matters more than any single use, the words change with
each model generation, synonyms are not implicated, and literal uses (a landscape painting,
a robust estimator) are fine.

**Avoiding "is" and "has".** Serves as, stands as, functions as, marks, represents, boasts,
features, offers, holds the distinction of being, refers to. More elaborate versions include
"ventured into politics as a candidate" for "was a candidate".

**Negative parallelism.** Not only X but also Y; it's not just X, it's Y; not X, but Y; no X,
no Y, just Z; Y rather than X; rather than X, Y. The "rather than" form is the common one in
recent output. The pattern can also stretch across two sentences.

**Rule of three.** Three adjectives or three short phrases in a row, used to make thin
analysis look thorough. It stands out most in places nobody writes with flourish, such as
commit messages.

**Elegant variation.** The painter, then the artist, then the creative visionary, all for one
person. Repeat the name or use a pronoun.

**Titles treated as things.** "The list of songs about Mexico is a curated compilation of..."
Open with the subject itself.

**What people do more than models.** Plain "there is a" and "it has a"; short everyday verbs
(wrote, moved, used, tried, died); definite claims (the only, was the first, one of the
best); qualifiers (very, perhaps, tends to); the occasional wordy phrase (in order to, the
fact that). These are normal and don't need editing out. Don't sprinkle them in either.

## Format

- Title Case In Headings where sentence case is normal
- Bold on many phrases, or on every mention of a term
- Vertical lists in which each item is a bold label, a colon, then a sentence
- Emoji in front of headings or bullets
- Small tables holding facts that fit in a sentence
- A heading repeating the document's title, several level 1 headings, skipped levels, or
  headings that contain only other headings
- Horizontal rules between sections
- Curly and straight quotes mixed together. Curly quotes alone mean nothing; word processors
  and publishers use them.
- Markdown in a place that doesn't render it

**Em dashes.** Models used them heavily, often with spaces around them and for a
sales-pitch beat, where people would use a comma, colon or parentheses. Since about
September 2026 many models avoid them entirely, and the resulting diet of commas and periods
is noticeable as well. Choose the punctuation the sentence needs.

## Leftovers from a chat

These are plain mistakes in finished text. Remove every one.

- Talking to the requester: Certainly!, Of course!, You're absolutely right, I hope this
  helps, Would you like me to, Let me know, Here is a
- Model disclaimers: as an AI language model, as of my last knowledge update
- Unfilled blanks: `[Your Name]`, `[Describe the section]`, `2026-XX-XX`,
  `INSERT_SOURCE_URL`, `example.com/source1`
- Drafting notes in comments: "verify before publishing", "add if available"
- Tool residue: `contentReference[oaicite:0]`, `turn0search0`, `utm_source=chatgpt.com`,
  `utm_source=openai`, `utm_source=copilot.com`, `referrer=grok.com`, stray `↩` marks
- A code fence wrapped around the whole text
- Text that stops mid-sentence

## Citations

Invented or mismatched sources do more damage than any stylistic habit. Check that:

- each link opens, and goes to the cited page and not the site's home page
- each DOI resolves to the cited work and each ISBN has a valid checksum
- the source says what the sentence claims
- book citations give page numbers
- every listed reference is used in the text

If you can't check a source, tell the user which one.

## Summaries of changes

Applies to commit messages, PR descriptions, edit summaries and changelogs. Watch for:

- assurances of quality or compliance: ensured neutrality, improved clarity and flow, in line
  with guidelines
- listing what was preserved, retained or avoided
- announcing that sources exist or are reliable
- itemizing every parameter or symbol touched
- "addressed reviewer feedback" with no word on what changed

A person writes "Fix typo in install steps" or "Add source for the 1975 date".

## Older signs

Less common in current models but still worth removing: travel-brochure language (nestled, in
the heart of, rich cultural heritage, breathtaking, renowned, groundbreaking, diverse array,
commitment to), didactic asides (it's important to note, it is crucial to remember), and
closing summaries (in summary, in conclusion, overall).

## What does not indicate AI

Perfect grammar, formal or academic vocabulary, dry prose, mixed casual and formal tone, a
few transition words, and missing citations all occur in ordinary human writing. Don't
"fix" them on those grounds. Text dated before 30 November 2022 is almost certainly human.
Automated detectors make real errors and shouldn't be the only evidence.
