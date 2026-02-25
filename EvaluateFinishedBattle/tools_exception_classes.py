class BattleLogNotFoundError(Exception):
    def __init__(self, msg:str = 'div-tag indicating battle log not found in html'):
        super(str)