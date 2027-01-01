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
    "Eleanor Spoken To": 1,
    "Found Bar Shortcut": 2,
    "Found Basement Shortcut": 3,
    "Found Blank Cartridge": 4,
    "Found Blue Flower": 5,
    "Found Bone Key": 6,
    "Found Bright Green Flower": 7,
    "Found Willow's Lair Secret Door": 8,
    "Found Casino Key": 9,
    "Found Dark Blue Flower": 10,
    "Found Empowered Signet Ring": 11,
    "Found Empty Goblet": 12,
    "Found Gold Flower": 13,
    "Found Green Flower": 14,
    "Found Guest Room Key": 15,
    "Found Heaven and Hell Key": 16,
    "Found Hungry Charm": 17,
    "Found Library Atrium Secret Door": 18,
    "Found Library Key": 19,
    "Found Library Shortcut": 20,
    "Found Light Grey Flower": 21,
    "Found Light Purple Flower": 22,
    "Found Lighter": 23,
    "Found Music Room Key": 24,
    "Found Orange Flower": 25,
    "Found Purple Flower": 26,
    "Found Red Flower": 27,
    "Found Roulette Ball": 28,
    "Found Signet Ring": 29,
    "Found Statue Arm": 30,
    "Found Statue Arm Location": 31,
    "Found Storage Closet Key": 32,
    "Found Theatre Circuit Breaker": 33,
    "Found Wire Cutters": 34,
    "Learned Bar Secret Password": 35,
    "Learned Casino Hallway Code": 36,
    "Learned CCTV Code": 37,
    "Learned Hungry Charm Feeding": 38,
    "Saved Aurum & Thanos": 39,
    "Saved Clay & Trinity": 40,
    "Saved Redd & Greyson": 41,
    "Saved Reginald Sixpence": 42,
    "Saved Tequila Belle": 43,
    "Saved Willow Blue": 44,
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
    garden_shack = world.get_region("Garden Shack")
    casino_staff = world.get_region("Casino Staff Area")
    guest_room = world.get_region("Guest Room")
    guest_secret = world.get_region("Guest Secret Room")
    music_room = world.get_region("Music Room")
    theatre = world.get_region("Theatre")
    bar_cellar = world.get_region("Bar Cellar")
    library_front = world.get_region("Library Front")
    library_back = world.get_region("Library Back")
    heaven_hell = world.get_region("Heaven & Hell")
    basement_main = world.get_region("Basement Main")
    basement_secret_room = world.get_region("Basement Secret Room")
    chapel = world.get_region("Chapel")
    clocktower = world.get_region("Clock Tower")

    # One way to create locations is by just creating them directly via their constructor.
    # casino_key_found = TSBLocation(
    #     world.player, "Found Casino Key", world.location_name_to_id[
    #         "Found Casino Key"], entrance
    # )

    # # # You can then add them to the region.
    # entrance.locations.append(casino_key_found)

    # A simpler way to do this is by using the region.add_locations helper.
    # For this, you need to have a dict of location names to their IDs (i.e. a subset of location_name_to_id)
    # Aha! So that's why we made that "get_location_names_with_ids" helper method earlier.
    # You also need to pass your overridden Location class.
    entrance_locations = get_location_names_with_ids(
        ["Found Casino Key",
         "Learned CCTV Code",
         "Learned Bar Secret Password",
         "Saved Clay & Trinity",
         "Found Statue Arm",  # Add rule to find it in basement main

         ]
    )
    entrance.add_locations(
        entrance_locations, TSBLocation)
    garden_shack_locations = get_location_names_with_ids(
        ["Eleanor Spoken To",
         "Found Empowered Signet Ring",
         ]
    )
    garden_shack.add_locations(
        garden_shack_locations, TSBLocation)

    guest_room.add_locations(
        get_location_names_with_ids([
            "Found Guest Room Key",
            "Found Hungry Charm",
            "Learned Hungry Charm Feeding",
            "Found Bone Key",
            "Found Willow's Lair Secret Door",
        ]),
        TSBLocation,
    )
    guest_secret.add_locations(
        get_location_names_with_ids([
            "Saved Willow Blue",
        ]),
        TSBLocation,
    )
    music_room.add_locations(
        get_location_names_with_ids([
            "Found Storage Closet Key",
            "Found Music Room Key",
            "Saved Tequila Belle",
        ]),
        TSBLocation,
    )

    theatre.add_locations(
        get_location_names_with_ids([
            "Found Lighter",
            "Found Theatre Circuit Breaker",
            "Saved Redd & Greyson",
        ]),
        TSBLocation,
    )

    casino_staff.add_locations(
        get_location_names_with_ids([
            "Learned Casino Hallway Code",
        ]),
        TSBLocation,
    )

    bar_cellar.add_locations(
        get_location_names_with_ids([
            "Found Bar Shortcut",
        ]),
        TSBLocation,
    )

    library_front.add_locations(
        get_location_names_with_ids([
            "Found Library Atrium Secret Door",
        ]),
        TSBLocation,
    )
    library_back.add_locations(
        get_location_names_with_ids([
            "Found Library Key",
            "Found Library Shortcut",

        ]), TSBLocation,)

    heaven_hell.add_locations(
        get_location_names_with_ids([
            "Found Heaven and Hell Key",
            "Found Statue Arm Location",
            "Saved Aurum & Thanos",
        ]),
        TSBLocation,
    )

    basement_main.add_locations(
        get_location_names_with_ids([
            "Found Basement Shortcut",
            "Found Roulette Ball",
            "Found Empty Goblet",
            "Found Red Flower",
            "Found Orange Flower",
            "Found Green Flower",
            "Found Bright Green Flower",
            "Found Dark Blue Flower",
            "Found Blue Flower",
            "Found Purple Flower",
            "Found Light Purple Flower",
            "Found Light Grey Flower",
            "Found Gold Flower",
        ]),
        TSBLocation,
    )

    basement_secret_room.add_locations(
        get_location_names_with_ids([
            "Found Signet Ring",
        ]),
        TSBLocation,
    )

    chapel.add_locations(
        get_location_names_with_ids([
            "Found Blank Cartridge",
            "Saved Reginald Sixpence",
        ]),
        TSBLocation,
    )
    clocktower.add_locations(
        get_location_names_with_ids([
            "Found Wire Cutters",
        ]),
        TSBLocation,
    )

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
        "Saved Lucas", "Victory", location_type=TSBLocation, item_type=items.TSBItem
    )

    # If you create all your regions and locations line-by-line like this,
    # the length of your create_regions might get out of hand.
    # Many worlds use more data-driven approaches using dataclasses or NamedTuples.
    # However, it is worth understanding how the actual creation of regions and locations works,
    # That way, we're not just mindlessly copy-pasting! :)
