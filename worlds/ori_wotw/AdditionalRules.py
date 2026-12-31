"""Additional location rules that are not extracted from `areas.wotw`."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from . import WotWWorld

from worlds.generic.Rules import set_rule

from .Options import LogicDifficulty


def combat_rules(world: WotWWorld):
    """Defines rules for combat and light."""
    player = world.player
    options = world.options
    diff = options.difficulty

    if diff == LogicDifficulty.option_moki:
        world.connect_to_menu("BreakCrystal",
                              rule=lambda s: s.has_any(("Sword", "Hammer", "Bow"), player))
        world.connect_to_menu("Combat.Ranged",
                              rule=lambda s: s.has_any(("Bow", "Spear"), player))
        world.connect_to_menu("Combat.Aerial",
                              rule=lambda s: s.has_any(("Double Jump", "Launch"), player))
        world.connect_to_menu("Combat.Dangerous",
                              rule=lambda s: s.has_any(("Double Jump", "Dash", "Bash", "Launch"), player))
        world.connect_to_menu("Combat.Shielded",
                              rule=lambda s: s.has_any(("Hammer", "Launch", "Grenade", "Spear"), player))
        world.connect_to_menu("Combat.Bat", rule=lambda s: s.has("Bash", player))
        world.connect_to_menu("Combat.Sand", rule=lambda s: s.has("Burrow", player))
    elif diff == LogicDifficulty.option_gorlek:  # Gorlek
        world.connect_to_menu("BreakCrystal",
                              rule=lambda s: s.has_any(("Sword", "Hammer", "Bow", "Shuriken", "Grenade"), player))
        world.connect_to_menu("Combat.Ranged",
                              rule=lambda s: s.has_any(("Grenade", "Bow", "Shuriken", "Sentry", "Spear"), player))
        world.connect_to_menu("Combat.Aerial",
                              rule=lambda s: s.has_any(("Double Jump", "Launch", "Bash"), player))
        world.connect_to_menu("Combat.Dangerous",
                              rule=lambda s: s.has_any(("Double Jump", "Dash", "Bash", "Launch"), player))
        world.connect_to_menu("Combat.Shielded",
                              rule=lambda s: s.has_any(("Hammer", "Launch", "Grenade", "Spear"), player))
        world.connect_to_menu("Combat.Bat", rule=lambda s: s.has("Bash", player))
        world.connect_to_menu("Combat.Sand", rule=lambda s: s.has("Burrow", player))

    elif diff == LogicDifficulty.option_kii:  # Kii
        world.connect_to_menu("BreakCrystal",
                              rule=lambda s: s.has_any(("Sword", "Hammer", "Bow", "Shuriken", "Grenade"), player))
        world.connect_to_menu("Combat.Ranged",
                              rule=lambda s: s.has_any(("Grenade", "Bow", "Shuriken", "Sentry", "Spear"), player))
        world.connect_to_menu("Combat.Aerial", rule=lambda s: True)
        world.connect_to_menu("Combat.Dangerous",
                              rule=lambda s: s.has_any(("Double Jump", "Dash", "Bash", "Launch"), player))
        world.connect_to_menu("Combat.Shielded",
                              rule=lambda s: s.has_any(("Hammer", "Launch", "Grenade", "Spear"), player))
        world.connect_to_menu("Combat.Bat", rule=lambda s: True)
        world.connect_to_menu("Combat.Sand", rule=lambda s: s.has("Burrow", player))

    else:  # diff == LogicDifficulty.option_unsafe
        world.connect_to_menu("BreakCrystal",
                              rule=lambda s: s.has_any(("Sword", "Hammer", "Bow", "Shuriken", "Grenade", "Spear"),
                                                       player))
        world.connect_to_menu("Combat.Ranged",
                              rule=lambda s:
                              s.has_any(("Grenade", "Bow", "Shuriken", "Sentry", "Spear", "Blaze", "Flash"), player))
        world.connect_to_menu("Combat.Aerial", rule=lambda s: True)
        world.connect_to_menu("Combat.Dangerous",
                              rule=lambda s: s.has_any(("Double Jump", "Dash", "Bash", "Launch"), player))
        world.connect_to_menu("Combat.Shielded",
                              rule=lambda s: s.has_any(("Hammer", "Launch", "Grenade", "Spear"), player))
        world.connect_to_menu("Combat.Bat", rule=lambda s: True)
        world.connect_to_menu("Combat.Sand", rule=lambda s: s.has("Burrow", player))


def unreachable_rules(world: WotWWorld):
    """Rules to handle unreachable events."""
    player = world.player
    options = world.options
    diff = options.difficulty
    unreach: list[str]
    if diff == LogicDifficulty.option_moki:
        unreach = [
            "UpperWastes.OutsideRuins -> UpperWastes.WormEscapeEnd",
            "OuterWellspring.EntranceDoor -> Wellspring.OutsideLeft.FallingWheel",
            "WestHollow.AboveJumppad -> WestHollow.LowerTongueRetracted",
            "UpperDepths.FirstKSRoom -> C.UpperDepths.FirstKSRoom",
            "UpperDepths.FirstKSRoom -> E.UpperDepths.FirstKSRoom",
            "UpperReach.TreeRoom -> C.UpperReach.TreeRoom",
            "UpperWastes.MissilePuzzleMiddle -> C.UpperWastes.MissilePuzzleMiddle",
            "UpperWastes.MissilePuzzleMiddle -> E.UpperWastes.MissilePuzzleMiddle",
            "WoodsMain.TrialStart -> C.WoodsMain.TrialStart",
            "LowerDepths.West -> E.LowerDepths.West",
            "LowerDepths.West -> L.LowerDepths.West",
            "OuterWellspring.EntranceDoor -> E.OuterWellspring.EntranceDoor",
            "OuterWellspring.EntranceDoor -> L.OuterWellspring.EntranceDoor",
            "UpperDepths.Central -> E.UpperDepths.Central",
            "WillowsEnd.Upper -> E.WillowsEnd.Upper",
            "WoodsMain.AbovePit -> E.WoodsMain.AbovePit",
        ]
    elif diff in (LogicDifficulty.option_gorlek, LogicDifficulty.option_kii):
        unreach = [
            "UpperWastes.OutsideRuins -> UpperWastes.WormEscapeEnd",
            "OuterWellspring.EntranceDoor -> Wellspring.OutsideLeft.FallingWheel",
            "UpperDepths.FirstKSRoom -> C.UpperDepths.FirstKSRoom",
            "UpperDepths.FirstKSRoom -> E.UpperDepths.FirstKSRoom",
            "UpperReach.TreeRoom -> C.UpperReach.TreeRoom",
            "UpperWastes.MissilePuzzleMiddle -> E.UpperWastes.MissilePuzzleMiddle",
            "WoodsMain.TrialStart -> C.WoodsMain.TrialStart",
            "OuterWellspring.EntranceDoor -> E.OuterWellspring.EntranceDoor",
            "UpperDepths.Central -> E.UpperDepths.Central",
            "WoodsMain.AbovePit -> E.WoodsMain.AbovePit",
        ]
    else:  # diff == LogicDifficulty.option_unsafe
        unreach = []

    for entr in unreach:  # Connect these events when the seed is completed, to make them reachable.
        set_rule(world.get_entrance(entr), lambda s: s.has("Victory", player))


def ut_combat_rules(world: WotWWorld, one_level: bool, max_logic: bool):
    """Defines rules for combat and light, used by UT for glitched logic."""
    player = world.player
    options = world.options
    diff = options.difficulty

    # Gorlek
    if diff == LogicDifficulty.option_moki and one_level and not max_logic:
        world.connect_to_menu("BreakCrystal",
                              rule=lambda s: s.has("UTGlitch", player) and s.has_any(
                                  ("Sword", "Hammer", "Bow", "Shuriken", "Grenade"), player))
        world.connect_to_menu("Combat.Ranged",
                              rule=lambda s: s.has("UTGlitch", player) and s.has_any(
                                  ("Grenade", "Bow", "Shuriken", "Sentry", "Spear"), player))
        world.connect_to_menu("Combat.Aerial",
                              rule=lambda s: s.has("UTGlitch", player) and s.has_any(("Double Jump", "Launch", "Bash"),
                                                                                     player))
        world.connect_to_menu("Combat.Dangerous",
                              rule=lambda s: s.has("UTGlitch", player) and s.has_any(
                                  ("Double Jump", "Dash", "Bash", "Launch"), player))
        world.connect_to_menu("Combat.Shielded",
                              rule=lambda s: s.has("UTGlitch", player) and s.has_any(
                                  ("Hammer", "Launch", "Grenade", "Spear"), player))
        world.connect_to_menu("Combat.Bat", rule=lambda s: s.has("UTGlitch", player) and s.has("Bash", player))
        world.connect_to_menu("Combat.Sand", rule=lambda s: s.has("UTGlitch", player) and s.has("Burrow", player))

    # Kii
    if diff == LogicDifficulty.option_gorlek and one_level and not max_logic:
        world.connect_to_menu("BreakCrystal",
                              rule=lambda s: s.has("UTGlitch", player) and s.has_any(
                                  ("Sword", "Hammer", "Bow", "Shuriken", "Grenade"), player))
        world.connect_to_menu("Combat.Ranged",
                              rule=lambda s: s.has("UTGlitch", player) and s.has_any(
                                  ("Grenade", "Bow", "Shuriken", "Sentry", "Spear"), player))
        world.connect_to_menu("Combat.Aerial", rule=lambda s: s.has("UTGlitch", player))
        world.connect_to_menu("Combat.Dangerous",
                              rule=lambda s: s.has("UTGlitch", player) and s.has_any(
                                  ("Double Jump", "Dash", "Bash", "Launch"), player))
        world.connect_to_menu("Combat.Shielded",
                              rule=lambda s: s.has("UTGlitch", player) and s.has_any(
                                  ("Hammer", "Launch", "Grenade", "Spear"), player))
        world.connect_to_menu("Combat.Bat", rule=lambda s: s.has("UTGlitch", player))
        world.connect_to_menu("Combat.Sand", rule=lambda s: s.has("UTGlitch", player) and s.has("Burrow", player))

    # Unsafe
    if diff == LogicDifficulty.option_kii and one_level or diff != LogicDifficulty.option_unsafe and max_logic:
        world.connect_to_menu("BreakCrystal",
                              rule=lambda s: s.has("UTGlitch", player) and s.has_any(
                                  ("Sword", "Hammer", "Bow", "Shuriken", "Grenade", "Spear"), player))
        world.connect_to_menu("Combat.Ranged",
                              rule=lambda s:
                              s.has_any(("Grenade", "Bow", "Shuriken", "Sentry", "Spear", "Blaze", "Flash"), player))
        world.connect_to_menu("Combat.Aerial", rule=lambda s: s.has("UTGlitch", player))
        world.connect_to_menu("Combat.Dangerous",
                              rule=lambda s: s.has("UTGlitch", player) and s.has_any(
                                  ("Double Jump", "Dash", "Bash", "Launch"), player))
        world.connect_to_menu("Combat.Shielded",
                              rule=lambda s: s.has("UTGlitch", player) and s.has_any(
                                  ("Hammer", "Launch", "Grenade", "Spear"), player))
        world.connect_to_menu("Combat.Bat", rule=lambda s: s.has("UTGlitch", player))
        world.connect_to_menu("Combat.Sand", rule=lambda s: s.has("UTGlitch", player) and s.has("Burrow", player))
