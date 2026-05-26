from ex2.BattleStrategy import BattleStrategy
from ex0.creatures import Creature
from ex1.capabilities import HealCapability
from ex2.MyError import InvalidStrategyError


class DefensiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        if isinstance(creature, HealCapability):
            return True
        return False

    def act(self, creature: Creature) -> None:
        if isinstance(creature, HealCapability):
            creature.attack()
            creature.heal()
        else:
            raise InvalidStrategyError(
                f"Invalid Creature '{creature.name}'"
                f" for this defensive strategy"
            )
