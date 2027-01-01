from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import CollectionState
from rule_builder.rules import Has, HasAll, CanReachRegion, HasAny
from worlds.generic.Rules import add_rule, set_rule

if TYPE_CHECKING:
    from .world import TSBWorld


def set_all_rules(world: TSBWorld) -> None:
    # In order for AP to generate an item layout that is actually possible for the player to complete,
    # we need to define rules for our Entrances and Locations.
    # Note: Regions do not have rules, the Entrances connecting them do!
    # We'll do entrances first, then locations, and then finally we set our victory condition.

    set_all_entrance_rules(world)
    set_all_location_rules(world)
    set_completion_condition(world)


def set_all_entrance_rules(world: TSBWorld) -> None:
    world.set_rule(world.get_entrance("Entrance to Garden"),
                   Has("Power: Shattering Voice"))
    world.set_rule(world.get_entrance("Entrance to Guest Room"),
                   Has("Power: Improved Hearing"))
    world.set_rule(world.get_entrance("Entrance to Theatre"),
                   Has("Theatre Clock Activation"))
    world.set_rule(world.get_entrance("Entrance to Basement Main"),
                   Has("Basement Clock Activation"))
    world.set_rule(world.get_entrance("Entrance to Bar Cellar"),
                   Has("Knowledge: Bar Shortcut"))
    world.set_rule(world.get_entrance("Entrance to Library Front"),
                   Has("Power: Lockpick"))
    world.set_rule(world.get_entrance("Entrance to Bar VIP"),
                   Has("Knowledge: Bar Secret Password"))
    world.set_rule(world.get_entrance("Entrance to Casino Staff Area"),
                   Has("Knowledge: Casino Security Code"))
    world.set_rule(world.get_entrance("Casino Staff Area to Basement Mirror Hub"),
                   Has("Power: Mirror Walk"))
    world.set_rule(world.get_entrance("Guest Room to Guest Secret Room"),
                   HasAll("Knowledge: Willow's Lair Secret Door", "Knowledge: Hungry Charm Feeding", "Hungry Charm"))
    world.set_rule(world.get_entrance("Guest Room to Music Room"),
                   Has("Power: Ghost Vision"))
    world.set_rule(world.get_entrance("Guest Room to Theatre"),
                   Has("Empowered Ring Removed Fire"))
    world.set_rule(world.get_entrance("Theatre to Guest Room"),
                   Has("Empowered Ring Removed Fire"))
    world.set_rule(world.get_entrance("Heaven & Hell to Guest Room"),
                   Has("Empowered Ring Removed Fire"))
    world.set_rule(world.get_entrance("Guest Room to Library Front"),
                   Has("Empowered Ring Removed Fire"))
    world.set_rule(world.get_entrance("Library Front to Guest Room"),
                   Has("Empowered Ring Removed Fire"))
    world.set_rule(world.get_entrance("Basement Mirror Hub to Casino Staff Area"),
                   Has("Power: Mirror Walk"))
    world.set_rule(world.get_entrance("Theatre to Basement Mirror Hub"),
                   Has("Power: Mirror Walk"))
    world.set_rule(world.get_entrance("Basement Mirror Hub to Theatre"),
                   Has("Power: Mirror Walk"))
    world.set_rule(world.get_entrance("Basement Mirror Hub to Basement Main"),
                   Has("Power: Mirror Walk"))
    world.set_rule(world.get_entrance("Basement Main to Basement Mirror Hub"),
                   Has("Power: Mirror Walk"))
    world.set_rule(world.get_entrance("Basement Mirror Hub to Guest Room"),
                   HasAll("Power: Mirror Walk", "Empowered Ring Removed Fire"))
    world.set_rule(world.get_entrance("Basement Mirror Hub to Heaven & Hell"),
                   Has("Power: Mirror Walk"))
    world.set_rule(world.get_entrance("Heaven & Hell to Basement Mirror Hub"),
                   Has("Power: Mirror Walk"))
    world.set_rule(world.get_entrance("Heaven & Hell to Chapel"),
                   Has("Empowered Ring Removed Fire"))
    world.set_rule(world.get_entrance("Library Front to Library Back"),
                   HasAny("Knowledge: Library Atrium Secret Door", "Knowledge: Library Shortcut"))
    world.set_rule(world.get_entrance("Bar Cellar to Basement Main"),
                   Has("Knowledge: Basement Shortcut"))
    world.set_rule(world.get_entrance("Basement Main to Bar Cellar"),
                   Has("Knowledge: Basement Shortcut"))
    world.set_rule(world.get_entrance(
        "Basement Main to Basement Secret Room"),
        HasAll(
            "Statue Arm",
            "Empty Goblet",
            "Flowers"
    ),
    )
    world.set_rule(world.get_entrance("Garden to Garden Shack"),
                   HasAll("Casino Key", "Signet Ring"))
    world.set_rule(world.get_entrance("Theatre to Bar Cellar"),
                   Has("Power: Lockpick"))
    world.set_rule(world.get_entrance("Basement Mirror Hub to Library Front"),
                   Has("Power: Mirror Walk"))
    world.set_rule(world.get_entrance("Chapel to Clock Tower"),
                   Has("Power: Shattering Voice"))


def set_all_location_rules(world: TSBWorld) -> None:
    # Location rules work no differently from Entrance rules.
    # Most of our locations are chests that can simply be opened by walking up to them.
    # Thus, their logical requirements are covered by the Entrance rules of the Entrances that were required to
    # reach the region that the chest sits in.
    # However, our two enemies work differently.
    # Entering the room with the enemy is not enough, you also need to have enough combat items to be able to defeat it.
    # So, we need to set requirements on the Locations themselves.
    # Since combat is a bit more complicated, we'll use this chance to cover some advanced access rule concepts.

    # Sometimes, you may want to have different rules depending on the player's chosen options.
    # There is a wrong way to do this, and a right way to do this. Let's do the wrong way first.
    world.set_rule(world.get_location(
        "Saved Reginald Sixpence"), Has("Blank Cartridge"))
    world.set_rule(world.get_location(
        "Learned Bar Secret Password"), HasAll("Power: Ghost Vision", "Lighter", "Vinyl Interaction"))
    world.set_rule(world.get_location("Saved Clay & Trinity"),
                   Has("Knowledge: CCTV Code"))
    world.set_rule(world.get_location("Saved Tequila Belle"),
                   HasAll("Vinyl Interaction", "Storage Closet Key"))
    world.set_rule(world.get_location("Saved Redd & Greyson"),
                   Has("Knowledge: Theatre Circuit Breaker"))
    world.set_rule(world.get_location("Saved Aurum & Thanos"),
                   Has("Statue Arm") & CanReachRegion("Bar VIP"))
    world.set_rule(world.get_location("Found Empowered Signet Ring"),
                   Has("Signet Ring"))
    world.set_rule(world.get_location("Found Statue Arm"),
                   (Has("Statue Arm Location") & CanReachRegion("Heaven & Hell")) | CanReachRegion("Basement Main"))
    world.set_rule(world.get_location("Learned Hungry Charm Feeding"),
                   Has("Bone Key"))
    world.set_rule(world.get_location("Found Bone Key"),
                   Has("Pocket Watch Repair"))
    world.set_rule(world.get_location("Learned Theatre Circuit Breaker"),
                   HasAll("Power: Ghost Vision", "Lighter"))
    # Events
    world.set_rule(world.get_location(
        "Empowered Signet Ring Used in Heaven & Hell"), Has(
        "Empowered Signet Ring") & CanReachRegion("Heaven & Hell"))
    world.set_rule(world.get_location("Saved Lucas"), Has(
        "Wire Cutters") & CanReachRegion("Clock Tower"))

    # right_room_enemy = world.get_location("Right Room Enemy Drop")

    # DON'T DO THIS!!!!
    # set_rule(
    #     right_room_enemy,
    #     lambda state: (
    #         state.has("Sword", world.player)
    #         and (not world.options.hard_mode or state.has_any(("Shield", "Health Upgrade"), world.player))
    #     ),
    # )
    # DON'T DO THIS!!!!

    # Now, what's actually wrong with this? It works perfectly fine, right?
    # If hard mode disabled, Sword is enough. If hard mode is enabled, we also need a Shield or a Health Upgrade.
    # The access rule we just wrote does this correctly, so what's the problem?
    # The problem is performance.
    # Most of your world code doesn't need to be perfectly performant, since it just runs once per slot.
    # However, access rules in particular are by far the hottest code path in Archipelago.
    # An access rule will potentially be called thousands or even millions of times over the course of one generation.
    # As a result, access rules are the one place where it's really worth putting in some effort to optimize.
    # What's the performance problem here?
    # Every time our access rule is called, it has to evaluate whether world.options.hard_mode is True or False.
    # Wouldn't it be better if in easy mode, the access rule only checked for Sword to begin with?
    # Wouldn't it also be better if in hard mode, it already knew it had to check Shield and Health Upgrade as well?
    # Well, we can achieve this by doing the "if world.options.hard_mode" check outside the set_rule call,
    # and instead having two *different* set_rule calls depending on which case we're in.

    # if world.options.hard_mode:
    #     # If you have multiple conditions, you can obviously chain them via "or" or "and".
    #     # However, there are also the nice helper functions "state.has_any" and "state.has_all".
    #     set_rule(
    #         right_room_enemy,
    #         lambda state: (
    #             state.has("Sword", world.player) and state.has_any(
    #                 ("Shield", "Health Upgrade"), world.player)
    #         ),
    #     )
    # else:
    #     set_rule(right_room_enemy, lambda state: state.has(
    #         "Sword", world.player))

    # # Another way to chain multiple conditions is via the add_rule function.
    # # This makes the access rules a bit slower though, so it should only be used if your structure justifies it.
    # # In our case, it's pretty useful because hard mode and easy mode have different requirements.
    # final_boss = world.get_location("Final Boss Defeated")

    # # For the "known" requirements, it's still better to chain them using a normal "and" condition.
    # add_rule(final_boss, lambda state: state.has_all(
    #     ("Sword", "Shield"), world.player))

    # if world.options.hard_mode:
    #     # You can check for multiple copies of an item by using the optional count parameter of state.has().
    #     add_rule(final_boss, lambda state: state.has(
    #         "Health Upgrade", world.player, 2))


def set_completion_condition(world: TSBWorld) -> None:
    world.multiworld.completion_condition[world.player] = lambda state: state.has(
        "Victory", world.player)
