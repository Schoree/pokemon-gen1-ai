import re

def set_player_names(battle_started_line:str):
    """Assume the line is given as argument, which includes a battle started statement."""
    position_and = re.search('.* and .*', battle_started_line).regs[0]

def eval_one_line(line:str):
    rules = (
        (lambda l: re.search('^battle started between.*', line is not None, set_player_names))
    )