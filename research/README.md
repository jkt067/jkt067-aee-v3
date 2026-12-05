# How accurate is AEE's mastery model?

Experiment run Dec 5, 2026. Scripts in this folder, results in the `*_results.json` files.

## Question

AEE uses Bayesian Knowledge Tracing (BKT) to estimate whether a student knows each skill. It shows those
estimates as mastery bars and calls a skill "mastered" at 95%. Out of the box, every skill uses the same
four textbook numbers: start 0.20, learn 0.15, guess 0.25, slip 0.10. **How good are those estimates on
real students, and does learning the numbers from data help?**

## Data

ASSISTments 2009–2010 skill-builder data, the `assist2009_updated` train/test split used in
knowledge-tracing papers (copy from github.com/jennyzhang0215/DKVMN). Real middle-school math students:

- 2,921 training students (224,218 answers); 1,230 test students (101,419 answers)
- 110 skills

Test students were never used for fitting. For every test answer, each model predicts the chance of a
right answer before seeing it, using the same update rule as `aee/bkt.py`.

## Results (test students)

| Model | AUC | RMSE | Log loss |
|---|---|---|---|
| No learning: each skill's average correct rate | 0.620 | 0.464 | 0.621 |
| **AEE today: same defaults for every skill** | **0.677** | 0.465 | 0.633 |
| One better default set, fitted globally | 0.685 | 0.450 | 0.594 |
| Per-skill fitted with pyBKT (EM) | 0.713 | 0.440 | 0.571 |
| **Per-skill fitted with AEE's own method (`aee/fit.py`)** | **0.709** | 0.441 | 0.574 |
| Per-skill fitted, slip capped at 0.10 | 0.698 | 0.453 | 0.610 |

AUC 0.5 is coin-flipping and 1.0 is perfect. BKT on this dataset usually lands around 0.69–0.73 in the
literature, so these numbers are in the normal range.

## What it means for AEE

1. **The defaults are overconfident.** When AEE's defaults predicted an 85–95% chance of a right answer,
   students were right 77.5% of the time. Students marked "mastered" (after 3 right answers in a row)
   got the next one right 78% of the time.
2. **Real students slip about twice as often as the default assumes.** Across fitted skills, the median
   slip was 0.21 versus the default 0.10. Capping slip at 0.10 made the model worse, which confirms it.
3. **Per-skill fitting fixes the honesty problem.** Fitted predictions match reality in every bin, for
   example 63% predicted versus 63% actual, and 78% versus 77%. That's a 0.03 AUC gain over the defaults.
4. **Swapping in a different one-size default doesn't help much** (0.685). The gain comes from treating
   skills differently.

## What changed in the app

- Every answer now stores the model's prediction made before the answer, plus the choice picked, the
  time taken and the hints used. So accuracy can be measured on AEE's own students, not only on
  ASSISTments.
- `aee/fit.py` learns per-skill numbers once a skill has 150 answers from 15 students. Skills with less
  data borrow from their family (all AP, all notes, all olympiad), then fall back to the defaults. It
  refits weekly with the site check, at no AI cost.
- The founder stats page has a "Where the app falls short" panel. It shows the prediction score on real
  students, whether "mastered" holds up, questions to check (likely wrong keys, common traps, very hard,
  slow), and where tutor chats stop. All of it is aggregated, and nothing reads a student's chat.

## Limits

- ASSISTments is middle-school math with mostly open-response questions. AEE has high schoolers,
  multiple choice (guessing is easier) and AP and olympiad content. The direction of the findings should
  carry over; the exact numbers won't.
- BKT can fit degenerate parameters, such as a skill "learned" by guessing. AEE's fit caps guess and slip
  at 0.30 to prevent that.
- AEE's notes skills are unique to each upload, so they only ever borrow family-level numbers.

## Possible next experiments (EDM/AIED-style)

- Rerun on AEE's own data once it has a few thousand answers, and compare against these numbers.
- Add forgetting (BKT with forgets) and test whether AEE's spaced review helps.
- Compare against a deep model (DKT or SAKT) as the strong baseline papers use.
- Require "mastered" to hold across two separate days, and test whether that predicts retention better.

---

# Teaching studies (Dec 5, 2026)

Script: `teaching_studies.py`. Results: `teaching_results.json`. Same ASSISTments data, split into 39,309
"practice runs" (one student practicing one skill). "Mastered" here means 3 right in a row, which is
ASSISTments' own completion rule.

## 1. When is a student stuck?

| Misses so far, not yet mastered | Runs | Eventually mastered | More questions needed by those who do (median) |
|---|---|---|---|
| 0 (start) | 39,309 | 53% | |
| 1 | 21,711 | 58% | 4 |
| 2 | 12,457 | 54% | 4 |
| **3** | 8,045 | **50%** | **5** |
| 4 | 5,699 | 48% | 6 |
| 5 | 4,171 | 46% | 6 |
| 10 | 1,301 | 43% | n/a |

After 3 misses, more practice alone works only about half the time, and the odds keep falling while the
cost keeps rising. **Change:** after 3 misses on an idea without getting solid, AEE stops drilling it. It
shows worked solutions to the questions the student missed, then offers the tutor, explaining it back, or
moving on and coming back later (`aee/coach.py`). This matches the "wheel-spinning" findings of Beck &
Gong (2013).

## 2. What should "mastered" mean?

| Rule (test students) | Runs reaching it | Median questions to get there | Right on the next answers |
|---|---|---|---|
| 2 right in a row | 69% | 2 | 75.9% |
| 3 right in a row | 54% | 4 | 75.7% |
| 4 right in a row | 36% | 5 | 79.7% |
| AEE defaults, p ≥ 0.95 | 55% | 4 | 75.8% |
| Fitted per skill, p ≥ 0.95 | 67% | 2 | 77.0% |

No rule gets much past 80%, because students slip on things they know. Fitted per-skill BKT is the most
efficient: it gets there in a median of 2 questions with better accuracy than 3-in-a-row. **Change:** the
test page now says what "solid" honestly means (expect about 4 in 5 right), and per-skill fitting (see
above) kicks in as data arrives.

## 3. How long should practice on one idea be?

Error rate by question number, among the 13,967 runs with 8 or more questions (the same students at every
point):

| Question | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Error rate | 48% | 39% | 37% | 35% | 37% | 36% | 33% | 31% |

The biggest drop comes in the first 2–4 questions; after that the curve is nearly flat. **Change:** AP
practice rotates to another unit after 4 questions in a row on one unit and comes back later, instead of
grinding. Daily review and test sessions already ask one question per idea and cycle through ideas.

## Limits

ASSISTments skill builders stop students once they hit 3 in a row and cap problems per day, so these runs
are shaped by that design. No timestamps are in this split, so forgetting and spacing can't be tested here.
