import re

"""The idea:
each line should probably return a dictionary with one entry, where the key refers to a column of the data-frame in which the
battle log is to be translated.
"""
def set_player_names(battle_started_line:str):
    """Assume the line is given as argument, which includes a battle started statement."""
    re_and = re.search('.* and .*', battle_started_line)
    re_battle_start = re.search('^battle started between .*', battle_started_line.lower())
    position_and = re_and.regs[0]
    position_start_first_name = re_battle_start.regs[0][1]
    first = (battle_started_line[position_start_first_name:position_and[0]])
    then = (battle_started_line[position_and[1]:len(battle_started_line)])
    #return first, then, position_start_first_name, position_and, battle_started_line,re.search('^battle started between .*', battle_started_line.lower())
    return re_and, re_battle_start

def eval_one_line(line:str):
    rules = [
        (lambda l: re.search('^battle started between.*', line) is not None, set_player_names),
        (lambda l: re.search('^battle started between.*', line) is not None, set_player_names)
    ]

if __name__=='__main__':
    lstr = 'Battle started between arx_md and Schorero!'
    for l in set_player_names(lstr):
        print(l)
        print(l.__class__)
    l