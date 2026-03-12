import time
import functools


def spell_timer(func: callable) -> callable:
    @functools.wraps(func)
    def wrapper(*args, **kwargs) -> str:
        print(f'Casting {func.__name__}')
        start = time.time()
        result = func(*args, **kwargs)
        final = time.time()
        print(f'Spell completed in {final - start:.3f} seconds')
        print('Result:', result)
        return result
    return wrapper


def power_validator(min_power: int) -> callable:
    def decorator(func: callable) -> callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> str:
            if 'power' in kwargs and kwargs.get('power') >= min_power:
                return func(*args, **kwargs)
            elif len(args) >= 3 and args[2] >= min_power:
                return func(*args, **kwargs)
            else:
                return "Insufficient power for this spell"
        return wrapper
    return decorator


def retry_spell(max_attempts: int) -> callable:
    def decorator(func: callable) -> callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> str:
            result = f'Spell casting failed after {max_attempts} attempts'
            for n in range(1, max_attempts + 1):
                try:
                    result = func(*args, **kwargs)
                    break
                except Exception:
                    print(f"Spell failed, retrying... ({n}/{max_attempts})")
            return result
        return wrapper
    return decorator


class MageGuild():
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        valid = True
        if len(name) < 3:
            valid = False
        elif True in [True for c in name if not c.isalpha()
                      and not c.isspace()]:
            valid = False
        return valid

    @power_validator(10)
    @retry_spell(5)
    def cast_spell(self, spell_name: str, power: int) -> str:
        if power == 999:
            raise Exception()
        return f"Successfully cast {spell_name.capitalize()} with {power} \
power"


if __name__ == "__main__":
    test_powers = [22, 10, 12, 27]
    spell_names = ['lightning', 'earthquake', 'meteor', 'freeze']
    mage_names = ['River', 'Phoenix', 'Ember', 'Zara', 'Morgan', 'Casey']
    invalid_names = ['Jo', 'A', 'Alex123', 'Test@Name']

    print('\nTesting spell timer...')
    spell_timer(MageGuild().cast_spell)('Fireball', 10)

    print('\nTesting MageGuild...')
    print(MageGuild().cast_spell('Fireball', 5))
    print(MageGuild.validate_mage_name(mage_names[0]))
    print(MageGuild.validate_mage_name(invalid_names[0]))
    print(MageGuild().cast_spell(spell_names[0], test_powers[0]))
    print(MageGuild().cast_spell(spell_names[0], 0))
