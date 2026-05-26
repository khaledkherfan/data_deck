from ex2.BattleStrategy import BattleStrategy
from ex0.creatures import Creature


class NormalStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        if not creature == "\0":
            return True
        return False

    def act(self, creature: Creature) -> None:
        creature.attack()
