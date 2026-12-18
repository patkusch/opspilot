# Changelog

## December 2026
- "Do not write off anything" was read as "write off", and the agent wrote off 15 items. An instruction with "not", "never" or "except" is now refused, with a message asking for only what to do.
- An empty instruction was taken as "sort out everything", and the agent cleared 30 items. It is now refused.
- "Between £100 and £500" was ignored, so the agent worked on items of every size. Ranges of amounts and of ages are now read.
- An instruction naming two kinds or two currencies, such as "EUR and USD", used only the last one, and "europe" counted as EUR. Every one named now counts, as a whole word.
- "Older than 6 weeks" was ignored; only ages in days were read. Weeks, months (30 days) and years now work, and so do "at least" and "more than" with an age.
- "Under 30 days old" was ignored, so the agent worked on items of every age. It is now an upper age limit.
- A limit written as "£5k" or "£1m" was ignored, so the agent worked on every item, and "£249.99" was cut to £249. Amounts are now read whole.
- "No more than £100" was read as "more than £100", so the agent worked on exactly the items it was told to leave. It, "at most", "up to" and "at least" are now read correctly.

## November 2026
- A citation file and a contributing guide.
- README test count updated to 33.

## October 2026
- Tests for the API layer: a refused request comes back as a 400, a plan changes nothing until it is approved, and reset puts the data back.
- CI tidied: read-only access, a 15-minute limit, superseded pull request runs cancelled. Weekly Dependabot, a security policy and a CI badge.

## September 2026
- The guardrails are tested from the outside. That found a bug: the age filter was also being used as an amount limit. Fixed.
- A failed verification no longer says "Verified, not asserted".
- The README opens with one real run: asked to write off everything, what the app does and what it refuses.
- MIT licence, and CI on every push.

## July 2026
- First version: a back-office assistant for reconciliation work, built on FastAPI.
