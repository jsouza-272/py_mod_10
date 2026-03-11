import functools
import operator


def spell_reducer(spells: list[int], operation: str) -> int:
    if operation in ('add', 'multiply', 'max', 'min'):
        if operation == 'add':
            return functools.reduce(operator.add, spells)
        if operation == 'multiply':
            return functools.reduce(operator.mul, spells)
        if operation == 'max':
            return functools.reduce(max, spells)
        if operation == 'min':
            return functools.reduce(min, spells)


def partial_enchanter(base_enchantment: callable) -> dict[str, callable]:
    return {"fire_enchant": functools.partial(base_enchantment, 50, "Fire"),
            "ice_enchant": functools.partial(base_enchantment, 50, "Ice"),
            "lightning_enchant": functools.partial(
                base_enchantment, 50, "Lightning")}


@functools.lru_cache
def memoized_fibonacci(n: int) -> int:
    if n < 2:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> callable:
    @functools.singledispatch
    def dispatch(spell: int) -> str:
        return f'deal {spell}'

    @dispatch.register
    def _(spell: str) -> str:
        return f'spell {spell} cast'

    @dispatch.register
    def _(spell: list) -> list:
        return spell

    return dispatch


if __name__ == "__main__":
    spell_powers = [20, 14, 20, 29, 41, 15]
    operations = ['add', 'multiply', 'max', 'min']
    fibonacci_tests = [19, 13, 10]

    # print(spell_reducer(spell_powers, operations[3]))

    # def base_spell(power: int, element: str, target: str) -> str:
    #     return f"{target} was enchanted with {element} (+{power} power)"

    # enchants = partial_enchanter(base_spell)
    # print(enchants['fire_enchant'](target='Sword'))
    # print(enchants['ice_enchant'](target='Sword'))
    # print(enchants['lightning_enchant'](target='Sword'))

    # print(memoized_fibonacci(10))
    test = spell_dispatcher()
    print(test(['ola', 102, 'akjdh', 'kjashd']))
