def main():
    with finished_battle_file as fbf:
        current_line = fbf.readline()
        while current_line is not None:
            battle_evaluation_storer = BattleEvaluationStorer()
            battle_evaluation_storer.insert()
            current_line = fbf.readline()