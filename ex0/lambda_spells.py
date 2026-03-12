def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return sorted(artifacts,
                  key=lambda artefact: artefact.get('power'),
                  reverse=True)


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda mage: mage.get('power') >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda spell: '* ' + spell + ' *', spells))


def mage_stats(mages: list[dict]) -> dict:
    max_power = max(mages, key=lambda mage: mage.get('power'))
    min_power = min(mages, key=lambda mage: mage.get('power'))
    avg_power = sum([mage.get('power') for mage in mages]) / len(mages)

    return {'max_power': max_power.get('power'),
            'min_power': min_power.get('power'),
            'avg_power': f'{avg_power:.2f}'}


if __name__ == "__main__":
    artifacts = [{'name': 'Earth Shield', 'power': 88, 'type': 'armor'},
                 {'name': 'Light Prism', 'power': 113, 'type': 'armor'},
                 {'name': 'Fire Staff', 'power': 68, 'type': 'relic'},
                 {'name': 'Ice Wand', 'power': 91, 'type': 'focus'}]

    mages = [{'name': 'Zara', 'power': 50, 'element': 'ice'},
             {'name': 'Ash', 'power': 66, 'element': 'shadow'},
             {'name': 'Riley', 'power': 78, 'element': 'water'},
             {'name': 'Alex', 'power': 76, 'element': 'light'},
             {'name': 'Ember', 'power': 60, 'element': 'water'}]

    spells = ['darkness', 'flash', 'heal', 'tornado']

    print('\nTesting artifact sorter...')
    artifacts = artifact_sorter(artifacts)
    print(f"{artifacts[0].get('name')} ({artifacts[0].get('power')} power)"
          ' comes before '
          f"{artifacts[1].get('name')} ({artifacts[1].get('power')} power)")

    print('\nTesting spell transformer...')
    spells = spell_transformer(spells)
    for spell in spells:
        print(spell, end=' ')
    print()
