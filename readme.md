# Belief Updating with Misinformation – oTree experiments

[oTree](https://www.otree.org) code for the two online experiments (run on
Prolific) of the project *Belief Updating with Misinformation*.

Working paper: https://www.elias-tsakas.com/papers/UpdatingMisinformation.pdf

## The task

One of two urns is picked at random (50/50). The red urn holds 3 red and 1 blue
ball, the blue urn the reverse. Its 4 balls go into a black box together with 6
**uninformative** balls (3 red, 3 blue). Each round a ball is drawn from the box
and participants report the chance (0–100 %) that the red urn was picked. One
round is paid with a quadratic scoring rule (max €3.00 bonus, €2.50 fee).
Participants must answer at least 5 of 6 comprehension questions correctly to
take part.

- **Experiment 1 – ex-post verification** (`belief_survey`, Dec 2021 – Jan 2022):
  9 balls, color only. For 3 consecutive balls, an extra round afterwards reveals
  whether that ball was informative or not (12 rounds).
- **Experiment 2 – combined signals** (`belief_survey_aggregate`, Nov 2022 – Jan 2023):
  9 rounds. In 3 consecutive rounds the ball is shown together with whether it is
  informative or not.

In both experiments, `treat` (random 1–3) sets what is shown as context: 1 = history of
balls, 2 = own previous belief, 3 = both.

## Structure

| Folder | Contents |
|---|---|
| `Intro/` | Welcome (blocks phones), consent |
| `belief_survey/` | Experiment 1 task |
| `belief_survey_aggregate/` | Experiment 2 task |
| `questionnaire/` | Memory questions, strategy, CRT, demographics, final page with Prolific link |
| `pilot_questions/` | Feedback form from the Dec 2021 pilot (not in any session config) |
| `_static/`, `_templates/` | Images, scripts, base template |

Each app has its logic in `__init__.py` (parameters at the top in `Constants`,
every data variable described with `doc=`), one `.html` file per page, and bots in `tests.py`.

## Running

Written for oTree 5. Tested with bots on oTree 5.11.8 / Python 3.13 (Dec 2026).

```bash
pip install -r requirements.txt
```

```bash
otree devserver
```

```bash
otree test
```

`otree test` runs bots through both session configs and needs the `requests`
package. The configs are `belief_survey` (Experiment 2, last deployed) and
`belief_survey_verification` (Experiment 1). For a public server, set
`OTREE_ADMIN_PASSWORD`, `OTREE_PRODUCTION=1`, `OTREE_AUTH_LEVEL=STUDY` and a new
`OTREE_SECRET_KEY`.

## Notes for reuse

- Prolific completion codes and amounts (€0.20 / €2.50 / €3.00) are hard-coded in
  page texts: `Intro/Welcome.html`, `questionnaire/FinalPage.html`,
  `*/InstructionsFeedback.html`.
- `belief_fake_blue` asks how likely an uninformative ball is *red*, and
  `belief_fake_red` asks about *blue*. The names are swapped but were kept to
  match the existing data.
- The questionnaire is in its Experiment 2 state: the memory questions (added Dec
  2022) were not shown in Experiment 1.
- In Experiment 2, `treat_ball_shown` was randomized from 19 Dec 2022 and fixed at
  1 (color of uninformative balls shown) from 11 Jan 2023.

## 2026 cleanup

Documentation-only cleanup. The state before it is commit `6db6d07`. What
participants see and the data recorded are unchanged. Changes:

- Session configs for both experiments, with all participant fields declared.
- Example rooms removed. The secret key can be set via the environment.
- Experiment 1's URL name changed to `guessing_survey_verification`, so that both
  apps can be loaded together.
- Comments and variable descriptions fixed. Debug prints removed.
- Bot tests updated. Unused files removed.
