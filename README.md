# Part 107 Field Prep

Independent study app for the FAA Part 107 Remote Pilot certificate knowledge test (Unmanned Aircraft General – Small, UAG). Live at the URL in `site.config.json`.

Not affiliated with or endorsed by the FAA. All practice questions are original.

## Contents

- `index.html`, `app.js`: the study app (diagnostic, topic practice, timed 60-question/2-hour practice exams with a 70% pass mark, missed-question review, weak-area review, printable cheat sheet).
- `questions.js`: 200 original questions with explanations and citations, built from `questions_src/` by `python3 build_questions.py`.
- `core.js`, `license.js`, `styles.css`: shared study-app engine.
- Study pages: `part-107-practice-test`, `part-107-study-guide`, `part-107-airspace`, `metar-taf-decoder-guide`, `remote-id-rules`, `part-107-recurrent-training`, `sources`.
- `site.config.json`: the single site origin used for canonical URLs, the sitemap, robots.txt, and llms.txt. After changing it (for example, when a custom domain is added), run `python3 set_site_url.py`.
- `unlock.html`, `unlock.js`: verifies Stripe purchases through `https://license.608fieldprep.com` and restores a purchase using the checkout email and card digits or checkout code.

## Free and Pro

Free: 31 practice questions, a 16-question diagnostic, the cheat sheet, and all study pages.
Pro (one-time purchase): all 200 questions, unlimited timed practice exams, and weak-area review.

## Test and deploy

```
python3 test_part107.py
export WRANGLER_CACHE_DIR=/home/box/.cache/wrangler
wrangler pages deploy . --project-name part107-prep --branch main
```
