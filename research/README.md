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

---

# Across four datasets (Dec 5, 2026)

Script: `cross_dataset.py` (loaders in `datasets.py`). Results: `cross_dataset_results.json`.

| Dataset | Who | Students | Answers |
|---|---|---|---|
| ASSISTments 2009 | middle-school math | 4,151 | 325,637 |
| ASSISTments 2015 | middle-school math, another year | 19,840 | 683,801 |
| ASSISTments 2017 | students followed for years | 1,709 | 942,816 |
| STATICS 2011 | college engineering (CMU OLI) | 333 | 189,297 |
| **Total** | | **26,033** | **2,141,551** |

## Findings that held in all four

**1. Learning numbers per skill beats one-size defaults, everywhere.** AUC on held-out students:

| | 2009 | 2015 | 2017 | STATICS |
|---|---|---|---|---|
| BKT, AEE defaults | 0.677 | 0.640 | 0.574 | 0.538 |
| BKT, fitted per skill | 0.713 | 0.705 | 0.634 | 0.694 |
| PFA (logistic model) | 0.715 | 0.704 | 0.629 | 0.690 |

Fitting gains 0.04–0.16 AUC. PFA, a different model family, ties fitted BKT (within 0.005 everywhere), so
AEE keeps BKT, which is easier to explain to students. On the college data the defaults are barely better
than chance (0.54), because guessing is far more common there (median 0.46).

**2. Students slip more than the default assumes.** The median fitted slip was 0.21, 0.14, 0.26 and 0.11,
versus the default 0.10.

**3. Ideas build on each other.** For each skill, the training data picks the earlier skill whose mastery
best predicts first-try success on it. On held-out students:

| | 2009 | 2015 | 2017 | STATICS |
|---|---|---|---|---|
| First try right, prerequisite mastered | 67.8% | 72.7% | 51.9% | 77.5% |
| First try right, prerequisite tried but not mastered | 56.4% | 50.8% | 36.8% | 70.1% |
| AUC from general ability alone | 0.677 | 0.670 | 0.680 | 0.570 |
| AUC adding "prerequisite mastered" | 0.683 | 0.684 | 0.683 | 0.572 |

That's a 7–22 point gap, and the prerequisite adds information beyond general ability in all four
(small but consistent). **Change:** when a student is stuck, AEE points to the earlier idea they're
shakiest on ("Step back first?"). Notes are now split into key ideas in foundation-first order, and AP
units use course order.

**4. The second question on an idea gives the biggest improvement.** Error rate on the 1st vs 2nd
question, among runs of 8 or more:

| | 2009 | 2015 | 2017 | STATICS |
|---|---|---|---|---|
| 1st question | 48.2% | 55.5% | 77.7% | 24.1% |
| 2nd question | 39.0% | 50.0% | 70.0% | 21.6% |

**Change:** after a miss, AEE offers "Try a similar one now" when it has an unseen saved question, so
there's no AI cost.

## Mixed

**Stuck.** The chance of eventually mastering after more misses falls in the ASSISTments sets (2015: 82% →
70% from 1 to 10 misses; 2009: 58% → 43%), but stays flat in 2017 and STATICS. What rises everywhere is
the cost: the median extra questions needed grows from 4 to 7 (2009), 4 to 6 (2015) and 7 to 11 (2017).
The 3-miss card stays, framed as "more questions alone often won't do it."

## Did not hold, so no feature

**Quitting after wrong streaks.** We tested whether students abandon a skill more often right after two
wrong answers. In these datasets they don't. Quitting was as likely or more likely after a right answer,
probably because of how the assignments were set up. AEE does not add an "encouragement after a wrong
streak" feature based on this data.

## Also new: the open learner model

Every mastery bar now links to "Why it says X%": each answer, how much it moved the estimate, and why in
plain words (a strong-evidence right answer, a slip on something already solid, and so on). There's also
a "How you learn" page: speed versus accuracy, how many questions ideas take the student to click
compared with the 2–4 typical in these datasets, slips, mistakes fixed, and strongest areas. Open learner
models (Bull & Kay) are well studied in research but rare in consumer tutoring apps.

---

# Round 3: forgetting, question difficulty, personal pace (Dec 5, 2026)

Script: `round3.py`. Results: `round3_results.json`. Five datasets, adding **KDD Cup 2010** (Carnegie
Learning's Cognitive Tutor for high-school algebra; 559 students, 510,749 answers), for **26,592 students
and 2,652,300 answers** in total. KDD replicated the main findings: per-skill fitting beat the defaults
(0.755 vs 0.686), PFA tied (0.760), and the second question gave the biggest drop (39.6% → 28.9% errors).
The prerequisite effect was weaker there (52.1% vs 47.8%).

## A. Students forget

Answers on a skill after many other questions in between, compared with what fitted BKT expected:

| Other questions in between | 2009 | 2015 | 2017 | STATICS | KDD |
|---|---|---|---|---|---|
| 0 (next question) | +0.4 | +1.2 | −1.0 | −0.9 | +1.9 |
| 21 or more | **−2.8** | **−9.2** | **−6.2** | **−2.9** | **−6.4** |

(points, actual minus expected). Adding a forgetting term to BKT improved prediction in 4 of 5 datasets
(+0.002 to +0.018 AUC; 2017 slightly worse). **Change:** a solid idea not practiced for a week is marked
"Fading" on the knowledge map and gets a modest boost in daily review. The boost is kept smaller than a
genuinely weak idea's, to match the 3–9 point effect.

## B. Questions within one skill differ a lot

| | ASSISTments 2009 | ASSISTments 2017 |
|---|---|---|
| Median spread, easiest vs hardest question in a skill | 53 points | 53 points |
| PFA AUC | 0.714 | 0.629 |
| PFA + question difficulty | 0.730 | 0.690 |

**Change:** AEE learns each question's success rate from its own students. After a miss it serves the
easiest unseen question on that idea; after two right in a row, the hardest. Questions most students miss
(under 40% after 10+ answers) are labeled "Challenge question."

## C. Students have a consistent personal pace

Pace = questions needed to master a skill, relative to that skill's median. Each student's skills were
split randomly in half and the two halves' pace compared:

| | 2009 | 2015 | 2017 | STATICS | KDD |
|---|---|---|---|---|---|
| Spearman correlation | 0.50 | 0.39 | 0.62 | 0.28 | 0.57 |
| Slowest quarter's pace on the other half (1.0 = typical) | 1.35 | 1.30 | 1.74 | 1.13 | 1.40 |

All p < 10⁻⁵. **Change:** after 3 solid ideas, AEE estimates the student's pace (limited to 0.7–1.5) and
scales the learning rate in their BKT updates, so it's individualized BKT (Yudelson, Koedinger & Gordon,
2013). Slower learners aren't called "solid" before they've shown it, faster learners move on sooner, and
AP practice bursts lengthen or shorten (3–6 questions). The "How you learn" page explains this to the
student.

## Limits

None of the reachable datasets have timestamps, so "gap" is measured in questions, not days. The one-week
fading rule is a reasonable translation, not something these data prove. Pace and difficulty effects are
observational.

---

# Competitor check: AskSia (Dec 5, 2026)

AskSia is a large AI study platform (web, desktop, mobile, browser extension) with lecture transcription,
photo solving, summaries, cheat sheets, flashcards, quizzes, a course mind map, school-system sync and a
homework solver. Plans start around $9/month.

**Added to close real gaps:** photos of notes (up to 6 pages, transcribed once), flashcards from the
student's own checked questions (missed ones first), and a personal study sheet built around what the
student keeps missing. The knowledge map covers the course-map idea, with prerequisite order and mastery.

**Where AEE is deliberately different:** it teaches rather than solving homework; every AI-written question
is independently re-solved before students see it; mastery is explained ("Why it says X%") and every
teaching rule is backed by studies on 26,000+ real students; and it's free.

**Not copied:** lecture transcription, YouTube summaries and school-system sync. They cost a lot of AI
credits per use and are about summarizing material rather than learning it.

## Round 4: fitting AEE on many more students, and a full question bank (Dec 2026)

Prompted by replaying 60 real students through the live site, which found students
seeing the same question again 67% of the time with the AI off, a challenge label that
never appeared, an underconfident model for new students, and pace values stuck at a limit.

**Starting numbers** (`round4.py`). Fitted on 2,468 training students (286,411 answers)
pooled from all five datasets, checked on 1,358 test students never used in fitting.
New defaults init 0.551, learn 0.036, guess 0.311, slip 0.149, replacing the textbook
0.2 / 0.15 / 0.25 / 0.1.

| on test students | old defaults | fitted |
|---|---|---|
| AUC | 0.709 | 0.732 |
| log loss | 0.633 | 0.599 |
| right after "Solid" | 80.5% | 83.5% |
| said 85%+, actually right | 80% (said 89%) | 85% (said 85%) |

The first run of this study returned the optimizer's starting point for three datasets
(Nelder-Mead from x0 = 0 takes 0.00025-sized steps); fixed with a real starting simplex.

**Where a student starts** (`aee/start.py`). A student's first-try accuracy on half their
skills, used as the starting estimate on the other half: AUC 0.729 → 0.750, log loss
0.603 → 0.586, "Solid" just as reliable (83.8%). Blend weight 0.8, chosen on training students.

**Pace.** Scaling the learning rate to a student's pace did not help on held-out skills at
any limits (log loss 0.5479 → 0.5488), so it no longer touches the estimates. Pace now only
sets burst length; limits 0.67–1.75 from the measured spread (10th–90th percentile 1.0–1.67).

**Question bank** (`bank/`). 222 new multiple-choice questions, 8+ per unit for all five
hand-written subjects, BC also gets every AB unit. `bank/build.py` re-solves the 161
computational ones with sympy and rejects any where the key is wrong, another choice also
equals the answer, choices repeat, or a wrong choice has no explanation. It caught 4 errors
while writing (a rounded key, a checker blind spot for −x/y vs −y/x, two unreadable units).
Answer positions are shuffled (seeded) so the key isn't always A.

**Replay, same 500 real students** (100 per dataset, test split, `make_replay_set.py`), AI off:

| | before | after |
|---|---|---|
| answers replayed | 21,322 | 26,967 |
| same question as last time on that unit | 15,233 (71%) | 1,157 (4%) |
| served a different unit than asked | 5,945 | 0 |
| challenge labels shown | 0 | 5,420 |
| prediction AUC | 0.698 | 0.747 |
| right when AEE said Solid | 84.1% | 87.5% |
| stuck runs that later reached 3 in a row | 38.6% | 45.6% |
| HTTP errors / grading mismatches | 0 / 0 | 0 / 0 |

The replay also caught a bug in this round's own change: BC copies of AB questions shared
ids, so a BC student's answer was credited to the AB course. Fixed (own `bc-` ids) with a test.

**Live replay, same 500 students, on the production database** (which holds saved AI
questions the local run doesn't): 0 HTTP errors, 0 grading mismatches, AUC 0.745, 87.5%
right when Solid, but 721 serves of a different unit and 1,752 unit repeats. Cause: with
the AI off, a used-up unit jumped to any saved AI question in the subject before reusing
its own questions. Fixed (stay on the unit, oldest-seen first) with a test that fails on
the old code.
After the fix, same 500 students live: 0 wrong-unit serves, 1,132 unit repeats (4%), AUC 0.747,
87.5% right when Solid, 0 HTTP errors, 0 grading mismatches. Live and local now agree.

## Round 5: every student in the datasets, and banks for 12 more subjects (Dec 2026)

**Fit on all of it** (`round5.py`). Every training student in the five datasets (16,628
students, 1,964,115 answers), checked on all 6,758 test students (679,540 answers):

| on all test students | textbook | round 4 (2,468 students) | round 5 (all) |
|---|---|---|---|
| AUC | 0.696 | 0.727 | 0.729 |
| log loss | 0.630 | 0.587 | 0.585 |
| right after "Solid" | 79.5% | 81.9% | 82.0% |
| said 70–85%, actually right | 74.0% (said 79%) | 78.8% (said 79%) | 80.8% (said 80%) |

New defaults: init 0.627, learn 0.020, guess 0.325, slip 0.173. The gain over round 4 is
small, which says 2,468 students was already enough to pin these four numbers down.

**Banks for 12 AI-only subjects.** Statistics, Physics 1, Macro, Micro, Biology, Environmental
Science, Psychology, US Government, US History, World History, Human Geography, Computer
Science A: 434 new questions, 5–8 per unit. The checker now also runs every CS code-tracing
question in Java (29) and rejects any wrong-answer note under 3 words; that rule caught 162
one-word notes like "No.", and the US and World History sets were rewritten with real
distractors from nearby periods. Total bank: 689 questions across 17 subjects, 274 verified
by computation or execution.

**Replay, 500 real students across all 17 subjects, AI off (no credits):**

| | before | after |
|---|---|---|
| answers replayed | 8,137 | 25,904 |
| "Couldn't load a question" (HTTP 503) | 11,699 | 0 |
| grading mismatches | 0 | 0 |
| prediction AUC | 0.741 | 0.749 |
| right when AEE said Solid | 87.0% | 87.7% |
| same question as last time on that unit | 339 | 2,078 (8%) |

Repeats rose because far more answers now get served at all; the 12 new subjects have 5 per
unit, so students who do many questions on one unit see older ones again (oldest first).

## Round 6: 8 questions per unit everywhere, plus English (Dec 2026)

- 213 more questions bring every unit of the 12 round-5 subjects to 8.
- New banks for AP English Language (32 questions on 4 skill units; every passage is original
  to AEE) and AP English Literature (40 questions on 5 units; every quoted excerpt is from a work
  published before 1929).
- Bank: **1,007 questions across 19 subjects**, 302 verified by computation or by running the code.
  The checker caught 53 too-short wrong-answer notes and 2 unreadable checks in this round.

Replay, 500 real students across all 19 subjects, AI off: 25,317 answers, 0 HTTP errors,
0 grading mismatches, AUC 0.749, 87.7% right when Solid, and repeats of the last question on a unit
down from 8.0% to 4.8%.
