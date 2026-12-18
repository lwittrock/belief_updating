from otree.api import *

author = 'Lars Wittrock'

doc = """
Intro for Prolific studies: welcome page (with JavaScript and mobile-device
check), a stop page for phone users, and informed consent.
"""


class Constants(BaseConstants):
    name_in_url = 'Intro'
    players_per_group = None
    num_rounds = 1


class Subsession(BaseSubsession):
    pass


class Group(BaseGroup):
    pass


class Player(BasePlayer):

    consent = models.BooleanField(
        doc="Informed consent given (required to continue)",
        widget=widgets.CheckboxInput(),
        label="I agree.",
    )

    is_mobile = models.BooleanField(doc="Automatic check through JS whether gadget is phone or not")

    # Not used any more: the page asking for the Prolific ID was removed in
    # Dec 2021 ("to be collected automatically" from the Prolific study link).
    prolific_id = models.CharField(
        initial='',
        label="Prolific ID:",
    )

    welcome_button_clicks = models.IntegerField(doc="Number of clicks on button about payment details on welcome page")

    # Error messages
    @staticmethod
    def consent_error_message(value):
        if value != 1:
            return 'Your confirmation is required to proceed.'


# PAGES

class Welcome(Page):
    form_model = 'player'
    form_fields = ['is_mobile', 'welcome_button_clicks']


class SorryNoPhone(Page):
    @staticmethod
    def is_displayed(player):
        return player.is_mobile == 1


class Consent(Page):
    form_model = 'player'
    form_fields = ['consent']


page_sequence = [Welcome, SorryNoPhone, Consent]
