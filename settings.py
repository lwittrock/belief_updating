from os import environ

# ---------------------------------------------------------------------------
# Session configurations
#
# Each entry is one way to run the study. The app_sequence lists the oTree
# apps (folders in this repository) a participant goes through, in order.
# See readme.md for what each experiment is and when it was run.
# ---------------------------------------------------------------------------

SESSION_CONFIGS = [
    # Experiment 2 (Nov 2022 - Jan 2023): ball type shown together with the ball.
    # This is the configuration that was last deployed.
    dict(
        name='belief_survey',
        display_name='Experiment 2: combined signals (belief_survey_aggregate)',
        app_sequence=['Intro', 'belief_survey_aggregate', 'questionnaire'],
        num_demo_participants=5,
    ),
    # Experiment 1 (Dec 2021 - Jan 2022): ball type revealed afterwards ("verification").
    dict(
        name='belief_survey_verification',
        display_name='Experiment 1: ex-post verification (belief_survey)',
        app_sequence=['Intro', 'belief_survey', 'questionnaire'],
        num_demo_participants=5,
    ),
    # The app 'pilot_questions' (feedback form used in the Dec 2021 pilot) is not
    # part of any config; see readme.md for how to add it to a pilot session.
]

# Values set here are inherited by all configs in SESSION_CONFIGS unless they
# override them. Accessible in apps as session.config['participation_fee'] etc.
# Bonus (payoff) is at most 3.00, see scoring_rule_factor in the treatment apps.
SESSION_CONFIG_DEFAULTS = dict(
    real_world_currency_per_point=1.00, participation_fee=2.50, doc=""
)

# Variables stored per participant (participant.<name>) and shared across apps.
# oTree only allows participant variables that are declared here.
PARTICIPANT_FIELDS = [
    'signals',              # both treatment apps: list of [color, type, image] per round
    # belief_survey (Experiment 1) only:
    'ball', 'ball_extra', 'prev_verifications', 'verification_balls', 'verification_rounds', 'belief_q',
    # belief_survey_aggregate (Experiment 2) only:
    'aggregate_balls',
]
SESSION_FIELDS = []

# ISO-639 code
LANGUAGE_CODE = 'en'

REAL_WORLD_CURRENCY_CODE = 'EUR'
USE_POINTS = False

ADMIN_USERNAME = 'admin'
# for security, best to set admin password in an environment variable
ADMIN_PASSWORD = environ.get('OTREE_ADMIN_PASSWORD')

DEMO_PAGE_INTRO_HTML = """ """

# oTree combines SECRET_KEY with ADMIN_PASSWORD to sign links. The fallback
# value below is the one the original studies ran with; it is public, so for a
# new deployment set OTREE_SECRET_KEY to a fresh random string.
SECRET_KEY = environ.get('OTREE_SECRET_KEY', '7277142838663')

# Participants were recruited via Prolific with a session-wide link, so no
# oTree rooms are used.
ROOMS = []
