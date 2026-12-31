from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import ItemClassification, Location

from . import items

if TYPE_CHECKING:
    from .world import TSBWorld

# Every location must have a unique integer ID associated with it.
# We will have a lookup from location name to ID here that, in world.py, we will import and bind to the world class.
# Even if a location doesn't exist on specific options, it must be present in this lookup.
LOCATION_NAME_TO_ID = {
    "Pocket Watch Repaired": 1,
    "Blank Cartridge Found": 2,
    "Lighter Found": 3,
    "Vinyl Interaction Completed": 4,
    "Signet Ring Found": 5,
    "Empowered Signet Ring Found": 6,
    "Casino Key Found": 7,
    "Guest Room Key Found": 8,
    "Music Room Key Found": 9,
    "Library Key Found": 11,
    "Heaven and Hell Key Found": 12,
    "Aurum and Thanos Saved": 13,
    "Bone Key Found": 14,
    "Hungry Charm Found": 15,
    "Storage Closet Key Found": 16,
    "Statue Arm Found": 17,
    "Roulette Ball Found": 18,
    "Monster Key Found": 19,
    "Empty Goblet Found": 20,
    "Wire Cutters Found": 21,
    "Red Flower Found": 22,
    "Orange Flower Found": 23,
    "Green Flower Found": 24,
    "Bright Green Flower Found": 25,
    "Dark Blue Flower Found": 26,
    "Blue Flower Found": 27,
    "Purple Flower Found": 28,
    "Light Purple Flower Found": 29,
    "Light Grey Flower Found": 30,
    "Gold Flower Found": 31,
    "Clay and Trinity Saved": 32,
    "Willow Blue Saved": 33,
    "Tequila Belle Saved": 34,
    "Redd and Greyson Saved": 35,
    "Eleanor Spoken To": 36,
    "CCTV Code Learned": 37,
    "Casino Hallway Code Learned": 38,
    "Hungry Charm Feeding Learned": 39,
    "Candle Room Door Clue Found": 40,
    "Theatre Circuit Breaker Clue Found": 41,
    "Library Atrium Secret Door Clue Found": 42,
    "Library Shortcut Clue Found": 43,
    "Bar Shortcut Clue Found": 44,
    "Bar Secret Password Learned": 45,
    "Basement Shortcut Clue Found": 46,
    "Statue Arm Location Clue Found": 47,
}
# Location IDs don't need to be sequential, as long as they're unique and greater than 0.


# Each Location instance must correctly report the "game" it belongs to.
# To make this simple, it is common practice to subclass the basic Location class and override the "game" field.
class TSBLocation(Location):
    game = "The Sexy Brutale"


# Let's make one more helper method before we begin actually creating locations.
# Later on in the code, we'll want specific subsections of LOCATION_NAME_TO_ID.
# To reduce the chance of copy-paste errors writing something like {"Chest": LOCATION_NAME_TO_ID["Chest"]},
# let's make a helper method that takes a list of location names and returns them as a dict with their IDs.
# Note: There is a minor typing quirk here. Some functions want location addresses to be an "int | None",
# so while our function here only ever returns dict[str, int], we annotate it as dict[str, int | None].
def get_location_names_with_ids(location_names: list[str]) -> dict[str, int | None]:
    return {location_name: LOCATION_NAME_TO_ID[location_name] for location_name in location_names}


def create_all_locations(world: TSBWorld) -> None:
    create_regular_locations(world)
    create_events(world)


def create_regular_locations(world: TSBWorld) -> None:
    # Finally, we need to put the Locations ("checks") into their regions.
    # Once again, before we do anything, we can grab our regions we created by using world.get_region()
    entrance = world.get_region("Entrance")
    garden = world.get_region("Garden")
    garden_shack = world.get_region("Garden Shack")
    casino_staff = world.get_region("Casino Staff Area")
    guest_room = world.get_region("Guest Room")
    music_room = world.get_region("Music Room")
    theatre = world.get_region("Theatre")
    bar_cellar = world.get_region("Bar Cellar")
    bar_vip = world.get_region("Bar VIP")
    library_front = world.get_region("Library Front")
    library_back = world.get_region("Library Back")
    heaven_hell = world.get_region("Heaven & Hell")
    basement_main = world.get_region("Basement Main")
    basement_secret_room = world.get_region("Basement Secret Room")
    basement_mirror_hub = world.get_region("Basement Mirror Hub")
    chapel = world.get_region("Chapel")
    clocktower = world.get_region("Clock Tower")

    # One way to create locations is by just creating them directly via their constructor.
    # casino_key_found = TSBLocation(
    #     world.player, "Casino Key Found", world.location_name_to_id[
    #         "Casino Key Found"], entrance
    # )

    # # # You can then add them to the region.
    # entrance.locations.append(casino_key_found)

    # A simpler way to do this is by using the region.add_locations helper.
    # For this, you need to have a dict of location names to their IDs (i.e. a subset of location_name_to_id)
    # Aha! So that's why we made that "get_location_names_with_ids" helper method earlier.
    # You also need to pass your overridden Location class.
    entrance_locations = get_location_names_with_ids(
        ["Casino Key Found", "CCTV Code Learned"]
    )
    entrance.add_locations(
        entrance_locations, TSBLocation)

    # top_left_room_locations = get_location_names_with_ids(
    #     ["Top Left Room Chest"])
    # top_left_room.add_locations(top_left_room_locations, TSBLocation)

    # right_room_locations = get_location_names_with_ids(
    #     ["Right Room Enemy Drop"])
    # right_room.add_locations(right_room_locations, TSBLocation)

    # Locations may be in different regions depending on the player's options.
    # In our case, the hammer option puts the Top Middle Chest into its own room called Top Middle Room.
    # top_middle_room_locations = get_location_names_with_ids(
    #     ["Top Middle Chest"])
    # if world.options.hammer:
    #     top_middle_room = world.get_region("Top Middle Room")
    #     top_middle_room.add_locations(
    #         top_middle_room_locations, TSBLocation)
    # else:
    #     overworld.add_locations(top_middle_room_locations, TSBLocation)

    # # Locations may exist only if the player enables certain options.
    # # In our case, the extra_starting_chest option adds the Bottom Left Extra Chest location.
    # if world.options.extra_starting_chest:
    #     # Once again, it is important to stress that even though the Bottom Left Extra Chest location doesn't always
    #     # exist, it must still always be present in the world's location_name_to_id.
    #     # Whether the location actually exists in the seed is purely determined by whether we create and add it here.
    #     bottom_left_extra_chest = get_location_names_with_ids(
    #         ["Bottom Left Extra Chest"])
    #     overworld.add_locations(bottom_left_extra_chest, TSBLocation)


def create_events(world: TSBWorld) -> None:
    # Sometimes, the player may perform in-game actions that allow them to progress which are not related to Items.
    # In our case, the player must press a button in the top left room to open the final boss door.
    # AP has something for this purpose: "Event locations" and "Event items".
    # An event location is no different than a regular location, except it has the address "None".
    # It is treated during generation like any other location, but then it is discarded.
    # This location cannot be "sent" and its item cannot be "received", but the item can be used in logic rules.
    # Since we are creating more locations and adding them to regions, we need to grab those regions again first.
    clocktower = world.get_region("Clock Tower")
    heaven_hell = world.get_region("Heaven & Hell")

    # One way to create an event is simply to use one of the normal methods of creating a location.
    empowered_ring_used = TSBLocation(
        world.player, "Empowered Signet Ring Used in Heaven & Hell", None, heaven_hell)
    heaven_hell.locations.append(empowered_ring_used)

    # We then need to put an event item onto the location.
    # An event item is an item whose code is "None" (same as the event location's address),
    # and whose classification is "progression". Item creation will be discussed more in items.py.
    # Note: Usually, items are created in world.create_items(), which for us happens in items.py.
    # However, when the location of an item is known ahead of time (as is the case with an event location/item pair),
    # it is common practice to create the item when creating the location.
    # Since locations also have to be finalized after world.create_regions(), which runs before world.create_items(),
    # we'll create both the event location and the event item in our locations.py code.
    fire_removed_item = items.TSBItem(
        "Empowered Ring Removed Fire", ItemClassification.progression, None, world.player)
    empowered_ring_used.place_locked_item(fire_removed_item)

    # A way simpler way to do create an event location/item pair is by using the region.create_event helper.
    # Luckily, we have another event we want to create: The Victory event.
    # We will use this event to track whether the player can win the game.
    # The Victory event is a completely optional abstraction - This will be discussed more in set_rules().
    clocktower.add_event(
        "Lucas Saved", "Victory", location_type=TSBLocation, item_type=items.TSBItem
    )

    # If you create all your regions and locations line-by-line like this,
    # the length of your create_regions might get out of hand.
    # Many worlds use more data-driven approaches using dataclasses or NamedTuples.
    # However, it is worth understanding how the actual creation of regions and locations works,
    # That way, we're not just mindlessly copy-pasting! :)
