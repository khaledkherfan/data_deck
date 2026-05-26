from ex1.factories import HealingCreatureFactory, TransformCreatureFactory


def test_healing(factory: HealingCreatureFactory) -> None:
    print("Testing Creature with healing capability")
    print("base:")
    base = factory.create_base()
    print(f"{base.describe()}")
    print(f"{base.attack()}")
    print(f"{base.heal()}")
    print("evolved:")
    evolv = factory.create_evolved()
    print(f"{evolv.describe()}")
    print(f"{evolv.attack()}")
    print(f"{evolv.heal()}")


def test_transform(factory: TransformCreatureFactory) -> None:
    print("Testing Creature with transform capability")
    print("base:")
    base = factory.create_base()
    print(f"{base.describe()}")
    print(f"{base.attack()}")
    print(f"{base.transform()}")
    print(f"{base.attack()}")
    print(f"{base.revert()}")

    print("evolved:")
    evolv = factory.create_evolved()
    print(f"{evolv.describe()}")
    print(f"{evolv.attack()}")
    print(f"{evolv.transform()}")
    print(f"{evolv.attack()}")
    print(f"{evolv.revert()}")


if __name__ == "__main__":
    healing = HealingCreatureFactory()
    test_healing(healing)
    print()
    trasform = TransformCreatureFactory()
    test_transform(trasform)
