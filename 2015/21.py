from dataclasses import dataclass
from itertools import product, combinations
from math import ceil
from typing import Self

from framework.aoc import *


@dataclass
class Item:
    cost: int
    damage: int
    armor: int

    @classmethod
    @cache
    def zero(cls) -> Item:
        return Item(0, 0, 0)


WEAPONS = [
    Item(8, 4, 0),  # Dagger
    Item(10, 5, 0),  # Shortsword
    Item(25, 6, 0),  # Warhammer
    Item(40, 7, 0),  # Longsword
    Item(74, 8, 0),  # Greataxe
]

ARMOR = [
    Item(13, 0, 1),  # Leather
    Item(31, 0, 2),  # Chainmail
    Item(53, 0, 3),  # Splintmail
    Item(75, 0, 4),  # Bandedmail
    Item(102, 0, 5),  # Platemail
    Item.zero(),
]

RINGS = [
    Item(25, 1, 0),  # Damage +1
    Item(50, 2, 0),  # Damage +2
    Item(100, 3, 0),  # Damage +3
    Item(20, 0, 1),  # Defense +1
    Item(40, 0, 2),  # Defense +2
    Item(80, 0, 3),  # Defense +3
    Item.zero(),
]


@dataclass
class Warrior:
    hp: int
    damage: int
    armor: int


boss = Warrior(*[int(line.split(": ")[1]) for line in INPUT.lines])
player = Warrior(100, 0, 0)


ring_sets = list(combinations(RINGS, 2)) + [(
    Item.zero(),
    Item.zero(),
)]
weapon_sets = list(product(WEAPONS, ARMOR, ring_sets))
weapon_sets = [(e[0], e[1], e[2][0], e[2][1]) for e in weapon_sets]


def star1() -> Output:
    min_cost = 1000000000

    for weapon_set in weapon_sets:
        player.armor = sum(e.armor for e in weapon_set)
        player.damage = sum(e.damage for e in weapon_set)
        total_cost = sum(e.cost for e in weapon_set)

        boss_damage = max(player.damage - boss.armor, 1)
        player_damage = max(boss.damage - player.armor, 1)

        boss_lifespan = ceil(boss.hp / boss_damage)
        player_lifespan = ceil(player.hp / player_damage)

        if player_lifespan >= boss_lifespan:
            min_cost = min(min_cost, total_cost)

    return min_cost


def star2() -> Output:
    max_cost = -1

    for weapon_set in weapon_sets:
        player.armor = sum(e.armor for e in weapon_set)
        player.damage = sum(e.damage for e in weapon_set)
        total_cost = sum(e.cost for e in weapon_set)

        boss_damage = max(player.damage - boss.armor, 1)
        player_damage = max(boss.damage - player.armor, 1)

        boss_lifespan = ceil(boss.hp / boss_damage)
        player_lifespan = ceil(player.hp / player_damage)

        if player_lifespan < boss_lifespan:
            max_cost = max(max_cost, total_cost)

    return max_cost


if __name__ == '__main__':
    run(star1, star2)
