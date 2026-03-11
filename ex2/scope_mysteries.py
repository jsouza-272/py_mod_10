def mage_counter() -> callable:
    counter = 0

    def plus_one() -> int:
        nonlocal counter
        counter += 1
        return counter
    return plus_one


def spell_accumulator(initial_power: int) -> callable:
    def accumulate(power: int = 0) -> int:
        nonlocal initial_power
        initial_power += power
        return initial_power
    return accumulate


def enchantment_factory(enchantment_type: str) -> callable:
    def enchantment(item_name: str) -> str:
        enchantment_type
        return f"{enchantment_type} {item_name}"
    return enchantment


def memory_vault() -> dict[str, callable]:
    vault = {}

    def store(key: str, value: str) -> None:
        nonlocal vault
        vault.update({key: value})

    def recall(key: str) -> str:
        stored_value = vault.get(key)
        if stored_value is None:
            stored_value = "Memory not found"
        return stored_value

    return {'store': store,
            'recall': recall}


if __name__ == "__main__":
    cnt = mage_counter()

    print('\nTesting mage counter...')
    for i in range(3):
        print(f"Call {i}:", cnt())

    flaming = enchantment_factory('Flaming')
    frozen = enchantment_factory("Frozen")

    print("\nTesting enchantment factory...")
    print(flaming('Sword'))
    print(frozen("Shield"))
