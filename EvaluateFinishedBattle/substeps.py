from pathlib import Path
import re

from bs4 import BeautifulSoup

from EvaluateFinishedBattle.tools_exception_classes import BattleLogNotFoundError
from global_config import technical_test_data


def get_battle_log(file_path: Path):
    """
    Reads an HTML file and returns a list, where each element contains a row of the message-log.

    The text in the message-log tag basically is the battle log, though there can be issues with
    line prhasing.
    """
    with open(file_path, "r", encoding="utf-8") as f:
        html = BeautifulSoup(f, "html.parser")

    # Find the first div with both classes: inner and message-log
    div_tag_containing_log = html.find("div", class_="inner message-log")

    if div_tag_containing_log is None:
        raise BattleLogNotFoundError()

    return [subtag.text for subtag in div_tag_containing_log]

def split_log_by_turn(battle_log: list[str]):
    turn_counter = 0
    turns = dict()
    this_turn_rows = []
    for row in battle_log:
        ending_condition = re.search('.*won the battle', row) is not None
        new_turn_condition = re.search('turn.*', row.lower()) is not None
        if new_turn_condition or ending_condition:
            turns[turn_counter] = this_turn_rows
            this_turn_rows = [] if not ending_condition else [row]
            turn_counter = turn_counter + 1
        else:
            this_turn_rows.append(row)
    turns['GameOver'] = this_turn_rows
    return turns, turn_counter - 1

if __name__ == '__main__':
    result = (get_battle_log(Path(f'C:\\Users\\Nutzer\\PycharmProjects\\pokemon-gen1-ai\\sample_html\\arx_md vs. Schorero - Showdown!.htm')))
    print (result)
    print()
    turn_logs, n_turns = split_log_by_turn(result)
    print(n_turns)
    for n_turn in turn_logs.keys():
        print('Turn: ' + str(n_turn))
        print(turn_logs[n_turn])