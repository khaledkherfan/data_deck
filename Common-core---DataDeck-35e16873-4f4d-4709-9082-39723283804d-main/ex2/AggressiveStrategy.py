from ex2.BattleStrategy import BattleStrategy
from ex0.creatures import Creature
from ex1.capabilities import TransformCapability
from ex2.MyError import InvalidStrategyError


class AggressiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        if isinstance(creature, TransformCapability):
            return True
        return False

    def act(self, creature: Creature) -> None:
        if isinstance(creature, TransformCapability):
            creature.transform()
            creature.attack()
            print(creature.revert())
        else:
            raise InvalidStrategyError(
                f"Invalid Creature '{creature.name}'"
                f" for this aggressive strategy"
            )
