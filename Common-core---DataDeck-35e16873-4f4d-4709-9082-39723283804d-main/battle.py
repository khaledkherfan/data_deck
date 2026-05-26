from ex0.factories import CreatureFactory
from ex0.AquaFactory import AquaFactory
from ex0.FlameFactory import FlameFactory


def test_factory(factory: CreatureFactory) -> None:
    print("Testing factory")
    base = factory.create_base()
    print(f"{base.describe()}")
    print(f"{base.attack()}")
    evolv = factory.create_evolved()
    print(f"{evolv.describe()}")
    print(f"{evolv.attack()}")


if __name__ == "__main__":
    flame_factory = FlameFactory()
    aqua_factory = AquaFactory()
    test_factory(flame_factory)
    print()
    test_factory(aqua_factory)
    print()

    base1 = flame_factory.create_base()
    base2 = aqua_factory.create_base()
    print("Testing battle")
    print(f"{base1.describe()}")
    print("vs.")
    print(f"{base2.describe()}")
    print("fight!")
    print(f"{base1.attack()}")
    print(f"{base2.attack()}")
