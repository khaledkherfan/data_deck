from ex0.factories import CreatureFactory
from ex1.Bloomelle import Bloomelle
from ex1.Sproutling import Sproutling
from ex1.Shiftling import Shiftling
from ex1.Morphagon import Morphagon


class HealingCreatureFactory(CreatureFactory):
    def create_base(self) -> Sproutling:
        return Sproutling()

    def create_evolved(self) -> Bloomelle:
        return Bloomelle()


class TransformCreatureFactory(CreatureFactory):
    def create_base(self) -> Shiftling:
        return Shiftling()

    def create_evolved(self) -> Morphagon:
        return Morphagon()
