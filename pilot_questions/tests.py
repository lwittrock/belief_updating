from . import *


class PlayerBot(Bot):
    def play_round(self):
        yield Feedback, dict(instructions_clear=4,
                             instructions_improve='-',
                             task_clear=4,
                             task_interesting=4,
                             task_difficult=2,
                             task_improve='-',
                             feedback_other='-',
                             feedback_exp_demand='-')
        yield End
