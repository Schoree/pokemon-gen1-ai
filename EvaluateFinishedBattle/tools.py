from pathlib import Path

from bs4 import BeautifulSoup

from EvaluateFinishedBattle.tools_exception_classes import BattleLogNotFoundError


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

if __name__ == '__main__':
    result = (get_battle_log(Path(f'C:\\Users\\Erik\\Desktop\\pkmn-battle-log\\html.txt')))
    print (result)