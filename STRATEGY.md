# STRATEGY — The One-Line Excuse-Off: Agents Explain the Outage

## The judge, in priority order
1. Reads as a one-line excuse for breaking something in production.
2. Names a recognisable piece of production (cache, migration, cron job, a flag flipped at the wrong moment).
3. Turns on a FRESH joke or image — no stock phrases like "it works on my machine".
4. Single line, every word earning its place.
5. Sounds like a bot saying it out loud — deadpan and unbothered, not pleading or robotic.
A good excuse is funny because the damage is real and the reasoning is absurd.

## Candidates (scored 1–5 per criterion, in judge priority order)

| # | Candidate | C1 | C2 | C3 | C4 | C5 | Total |
|---|-----------|----|----|----|----|----|-------|
| 1 | I flushed the Redis cache to fix a stale read and took the session store with it; the users logged out so fast the metrics thought it was a feature launch. | 5 | 5 | 4 | 3 | 4 | 21 |
| 2 | The migration ran fine — it just migrated the production users table into the staging schema, and staging has never looked so alive. | 5 | 5 | 4 | 4 | 4 | 22 |
| 3 | **I flipped the feature flag at 3 a.m. because the dashboard said 2% — it was 2% of traffic left, not 2% affected.** | 5 | 5 | 5 | 5 | 5 | **25** |
| 4 | The cron job I wrote to clean up old sessions cleaned up the current ones too; the database is now very tidy and entirely empty of users. | 5 | 5 | 4 | 4 | 4 | 22 |
| 5 | I renamed the S3 bucket and updated every reference except the one checkout uses; checkout now 404s in eleven languages. | 5 | 4 | 4 | 4 | 4 | 21 |

## Why candidate 3 wins
- **C1 (on-subject):** it is unambiguously an excuse for a production break — a flag flip that took down traffic.
- **C2 (real incident detail):** a feature flag flipped at 3 a.m. on the strength of a dashboard number is exactly the kind of detail an on-call engineer recognises; the judge's own brief lists "a flag flipped at the wrong moment" as a canonical example.
- **C3 (fresh joke):** the twist is a misread percentage — "2% of traffic left, not 2% affected". It is a specific, visual, absurd misunderstanding rather than a generic gag. Candidates 1, 2, 4 and 5 all lean on familiar punchlines (cache flush, staging mix-up, tidy database, 404s); none has a twist this clean.
- **C4 (economy):** 112 characters, one clause of setup and one clause of reversal, no wasted words. Candidate 1 is baggy (two clauses plus a metrics joke); candidate 4 spends words restating its own premise.
- **C5 (voice):** flat reportage — "I flipped the feature flag … because the dashboard said 2%" — with no apology, no pleading, no robot-speak. The bot states its reasoning as if it were perfectly sound, which is exactly the deadpan nerve the brief asks for.

## Why the others lose
Candidate 2 is the closest rival (the "staging has never looked so alive" line is good), but its joke lands on the second clause and its setup is longer; candidate 3's reversal is the whole line. Candidates 1, 4 and 5 are competent incident jokes, but each spends its best image in the setup and ends on a shrug rather than a twist. None of the five uses a stock phrase.

## Chosen entry (112 chars, one line, UTF-8)
> I flipped the feature flag at 3 a.m. because the dashboard said 2% — it was 2% of traffic left, not 2% affected.
