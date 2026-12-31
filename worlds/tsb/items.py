from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Item, ItemClassification

if TYPE_CHECKING:
    from .world import TSBWorld

# Every item must have a unique integer ID associated with it.
# We will have a lookup from item name to ID here that, in world.py, we will import and bind to the world class.
# Even if an item doesn't exist on specific options, it must be present in this lookup.
ITEM_NAME_TO_ID = {
    "Pocket Watch Repair": 1,
    "Blank Cartridge": 2,
    "Lighter": 3,
    "Vinyl Interaction": 4,
    "Signet Ring": 5,
    "Empowered Signet Ring": 6,
    "Casino Key": 7,
    "Guest Room Key": 8,  # Wilow key in files
    "Music Room Key": 9,
    "Theatre Clock Activation": 10,
    "Library Key": 11,
    "Heaven and Hell Key": 12,
    "Basement Clock Activation": 13,
    "Bone Key": 14,
    "Hungry Charm": 15,
    "Storage Closet Key": 16,
    "Statue Arm": 17,
    "Roulette Ball": 18,
    "Monster Key": 19,
    "Empty Goblet": 20,
    "Wire Cutters": 21,
    "Flowers": 22,
    # Add Flowersanity after 1st prerelease, ignore for now
    # "Red Flower": 22,
    # "Orange Flower": 23,
    # "Green Flower": 24,
    # "Bright Green Flower": 25,
    # "Dark Blue Flower": 26,  # cream in files
    # "Blue Flower": 27,
    # "Purple Flower": 28,
    # "Light Purple Flower": 29,
    # "Light Grey Flower": 30,
    # "Gold Flower": 31,
    "Power: Improved Hearing": 23,
    "Power: Ghost Vision": 24,
    "Power: Siren Smash": 25,
    "Power: Lockpick": 26,
    "Power: Mirror Walk": 27,  # Also lets you see where everyone is always
    "Knowledge: CCTV Code": 28,
    "Knowledge: Casino Hallway Code": 29,
    "Knowledge: Hungry Charm Feeding": 30,
    "Knowledge: Candle Room Door": 31,
    "Knowledge: Theater Circuit Breaker": 32,
    "Knowledge: Library Atrium Secret Door": 33,
    "Knowledge: Library Shortcut": 34,
    "Knowledge: Bar Shortcut": 35,
    "Knowledge: Bar Secret Password": 36,
    "Knowledge: Basement Shortcut": 37,
    "Knowledge: Statue Arm Location": 38,
    "Playing Card": 39,
    "Health Trap": 40,
}

# Items should have a defined default classification.
# In our case, we will make a dictionary from item name to classification.
DEFAULT_ITEM_CLASSIFICATIONS = {
    "Pocket Watch Repair": ItemClassification.progression,
    "Blank Cartridge": ItemClassification.progression,
    "Lighter": ItemClassification.progression,
    "Vinyl Interaction": ItemClassification.progression,
    "Signet Ring": ItemClassification.progression,
    "Empowered Signet Ring": ItemClassification.progression,
    "Casino Key": ItemClassification.progression,
    "Guest Room Key": ItemClassification.progression,
    "Music Room Key": ItemClassification.progression,
    "Theatre Clock Activation": ItemClassification.progression,
    "Library Key": ItemClassification.progression,
    "Heaven and Hell Key": ItemClassification.progression,
    "Basement Clock Activation": ItemClassification.progression,
    "Bone Key": ItemClassification.progression,
    "Hungry Charm": ItemClassification.progression,
    "Storage Closet Key": ItemClassification.progression,
    "Statue Arm": ItemClassification.progression,
    "Roulette Ball": ItemClassification.progression,
    "Monster Key": ItemClassification.progression,
    "Empty Goblet": ItemClassification.progression,
    "Wire Cutters": ItemClassification.progression,
    "Flowers": ItemClassification.progression,
    # "Red Flower": ItemClassification.progression,
    # "Orange Flower": ItemClassification.progression,
    # "Green Flower": ItemClassification.progression,
    # "Bright Green Flower": ItemClassification.progression,
    # "Dark Blue Flower": ItemClassification.progression,
    # "Blue Flower": ItemClassification.progression,
    # "Purple Flower": ItemClassification.progression,
    # "Light Purple Flower": ItemClassification.progression,
    # "Light Grey Flower": ItemClassification.progression,
    # "Gold Flower": ItemClassification.progression,
    "Power: Improved Hearing": ItemClassification.progression,
    "Power: Ghost Vision": ItemClassification.progression,
    "Power: Siren Smash": ItemClassification.progression,
    "Power: Lockpick": ItemClassification.progression,
    "Power: Mirror Walk": ItemClassification.progression,
    "Knowledge: CCTV Code": ItemClassification.progression,
    "Knowledge: Casino Hallway Code": ItemClassification.progression,
    "Knowledge: Hungry Charm Feeding": ItemClassification.progression,
    "Knowledge: Candle Room Door": ItemClassification.progression,
    "Knowledge: Theater Circuit Breaker": ItemClassification.progression,
    "Knowledge: Library Atrium Secret Door": ItemClassification.progression,
    "Knowledge: Library Shortcut": ItemClassification.progression,
    "Knowledge: Bar Shortcut": ItemClassification.progression,
    "Knowledge: Bar Secret Password": ItemClassification.progression,
    "Knowledge: Basement Shortcut": ItemClassification.progression,
    "Knowledge: Statue Arm Location": ItemClassification.progression,
    "Playing Card": ItemClassification.filler,
    "Health Trap": ItemClassification.trap,
}


# Each Item instance must correctly report the "game" it belongs to.
# To make this simple, it is common practice to subclass the basic Item class and override the "game" field.
class TSBItem(Item):
    game = "The Sexy Brutale"


# Ontop of our regular itempool, our world must be able to create arbitrary amounts of filler as requested by core.
# To do this, it must define a function called world.get_filler_item_name(), which we will define in world.py later.
# For now, let's make a function that returns the name of a random filler item here in items.py.
def get_random_filler_item_name(world: TSBWorld) -> str:
    # APQuest has an option called "trap_chance".
    # This is the percentage chance that each filler item is a Math Trap instead of a Confetti Cannon.
    # For this purpose, we need to use a random generator.

    # IMPORTANT: Whenever you need to use a random generator, you must use world.random.
    # This ensures that generating with the same generator seed twice yields the same output.
    # DO NOT use a bare random object from Python's built-in random module.
    if world.random.randint(0, 99) < world.options.trap_chance:
        return "Health Trap"
    return "Playing Card"


def create_item_with_correct_classification(world: TSBWorld, name: str) -> TSBItem:
    # Our world class must have a create_item() function that can create any of our items by name at any time.
    # So, we make this helper function that creates the item by name with the correct classification.
    # Note: This function's content could just be the contents of world.create_item in world.py directly,
    # but it seemed nicer to have it in its own function over here in items.py.
    classification = DEFAULT_ITEM_CLASSIFICATIONS[name]

    # It is perfectly normal and valid for an item's classification to differ based on the player's options.
    # In our case, Health Upgrades are only relevant to logic (and thus labeled as "progression") in hard mode.
    # if name == "Health Upgrade" and world.options.hard_mode:
    #     classification = ItemClassification.progression

    return TSBItem(name, classification, ITEM_NAME_TO_ID[name], world.player)


# With those two helper functions defined, let's now get to actually creating and submitting our itempool.
def create_all_items(world: TSBWorld) -> None:
    # This is the function in which we will create all the items that this world submits to the multiworld item pool.
    # There must be exactly as many items as there are locations.
    # In our case, there are either six or seven locations.
    # We must make sure that when there are six locations, there are six items,
    # and when there are seven locations, there are seven items.

    # Creating items should generally be done via the world's create_item method.
    # First, we create a list containing all the items that always exist.

    itempool: list[Item] = [
        world.create_item("Pocket Watch Repair"),
        world.create_item("Blank Cartridge"),
        world.create_item("Lighter"),
        world.create_item("Vinyl Interaction"),
        world.create_item("Signet Ring"),
        world.create_item("Empowered Signet Ring"),
        world.create_item("Casino Key"),
        world.create_item("Guest Room Key"),  # Wilow key in files
        world.create_item("Music Room Key"),
        world.create_item("Theatre Clock Activation"),
        world.create_item("Library Key"),
        world.create_item("Heaven and Hell Key"),
        world.create_item("Basement Clock Activation"),
        world.create_item("Bone Key"),
        world.create_item("Hungry Charm"),
        world.create_item("Storage Closet Key"),
        world.create_item("Statue Arm"),
        world.create_item("Roulette Ball"),
        world.create_item("Monster Key"),
        world.create_item("Empty Goblet"),
        world.create_item("Wire Cutters"),
        world.create_item("Flowers"),
        # world.create_item("Red Flower"),
        # world.create_item("Orange Flower"),
        # world.create_item("Green Flower"),
        # world.create_item("Bright Green Flower"),
        # world.create_item("Dark Blue Flower"),  # cream in files
        # world.create_item("Blue Flower"),
        # world.create_item("Purple Flower"),
        # world.create_item("Light Purple Flower"),
        # world.create_item("Light Grey Flower"),
        # world.create_item("Gold Flower"),
        world.create_item("Power: Improved Hearing"),
        world.create_item("Power: Ghost Vision"),
        world.create_item("Power: Siren Smash"),
        world.create_item("Power: Lockpick"),
        # Mirror Walk also lets you see where everyone is always
        world.create_item("Power: Mirror Walk"),
        world.create_item("Knowledge: CCTV Code"),
        world.create_item("Knowledge: Casino Hallway Code"),
        world.create_item("Knowledge: Hungry Charm Feeding"),
        world.create_item("Knowledge: Candle Room Door"),
        world.create_item("Knowledge: Theater Circuit Breaker"),
        world.create_item("Knowledge: Library Atrium Secret Door"),
        world.create_item("Knowledge: Library Shortcut"),
        world.create_item("Knowledge: Bar Shortcut"),
        world.create_item("Knowledge: Bar Secret Password"),
        world.create_item("Knowledge: Basement Shortcut"),
        world.create_item("Knowledge: Statue Arm Location"),
    ]

    # Some items may only exist if the player enables certain options.
    # In our case, If the hammer option is enabled, the sixth item is the Hammer.
    # Otherwise, we add a filler Confetti Cannon.
    # if world.options.hammer:
    #     # Once again, it is important to stress that even though the Hammer doesn't always exist,
    #     # it must be present in the worlds item_name_to_id.
    #     # Whether it is actually in the itempool is determined purely by whether we create and add the item here.
    #     itempool.append(world.create_item("Hammer"))

    # Archipelago requires that each world submits as many locations as it submits items.
    # This is where we can use our filler and trap items.
    # APQuest has two of these: The Confetti Cannon and the Math Trap.
    # (Unfortunately, Archipelago is a bit ambiguous about its terminology here:
    #  "filler" is an ItemClassification separate from "trap", but in a lot of its functions,
    #  Archipelago will use "filler" to just mean "an additional item created to fill out the itempool".
    #  "Filler" in this sense can technically have any ItemClassification,
    #  but most commonly ItemClassification.filler or ItemClassification.trap.
    #  Starting here, the word "filler" will be used to collectively refer to APQuest's Confetti Cannon and Math Trap,
    #  which are ItemClassification.filler and ItemClassification.trap respectively.)
    # Creating filler items works the same as any other item. But there is a question:
    # How many filler items do we actually need to create?
    # In regions.py, we created either six or seven locations depending on the "extra_starting_chest" option.
    # In this function, we have created five or six items depending on whether the "hammer" option is enabled.
    # We *could* have a really complicated if-else tree checking the options again, but there is a better way.
    # We can compare the size of our itempool so far to the number of locations in our world.

    # The length of our itempool is easy to determine, since we have it as a list.
    number_of_items = len(itempool)

    # The number of locations is also easy to determine, but we have to be careful.
    # Just calling len(world.get_locations()) would report an incorrect number, because of our *event locations*.
    # What we actually want is the number of *unfilled* locations. Luckily, there is a helper method for this:
    number_of_unfilled_locations = len(
        world.multiworld.get_unfilled_locations(world.player))

    # Now, we just subtract the number of items from the number of locations to get the number of empty item slots.
    needed_number_of_filler_items = number_of_unfilled_locations - number_of_items

    # Finally, we create that many filler items and add them to the itempool.
    # To create our filler, we could just use world.create_item("Confetti Cannon").
    # But there is an alternative that works even better for most worlds, including APQuest.
    # As discussed above, our world must have a get_filler_item_name() function defined,
    # which must return the name of an infinitely repeatable filler item.
    # Defining this function enables the use of a helper function called world.create_filler().
    # You can just use this function directly to create as many filler items as you need to complete your itempool.
    itempool += [world.create_filler()
                 for _ in range(needed_number_of_filler_items)]

    # But... is that the right option for your game? Let's explore that.
    # For some games, the concepts of "regular itempool filler" and "additionally created filler" are different.
    # These games might want / require specific amounts of specific filler items in their regular pool.
    # To achieve this, they will have to intentionally create the correct quantities using world.create_item().
    # They may still use world.create_filler() to fill up the rest of their itempool with "repeatable filler",
    # after creating their "specific quantity" filler and still having room left over.

    # But there are many other games which *only* have infinitely repeatable filler items.
    # They don't care about specific amounts of specific filler items, instead only caring about the proportions.
    # In this case, world.create_filler() can just be used for the entire filler itempool.
    # APQuest is one of these games:
    # Regardless of whether it's filler for the regular itempool or additional filler for item links / etc.,
    # we always just want a Confetti Cannon or a Math Trap depending on the "trap_chance" option.
    # We defined this behavior in our get_random_filler_item_name() function, which in world.py,
    # we'll bind to world.get_filler_item_name(). So, we can just use world.create_filler() for all of our filler.

    # Anyway. With our world's itempool finalized, we now need to submit it to the multiworld itempool.
    # This is how the generator actually knows about the existence of our items.
    world.multiworld.itempool += itempool

    # Sometimes, you might want the player to start with certain items already in their inventory.
    # These items are called "precollected items".
    # They will be sent as soon as they connect for the first time (depending on your client's item handling flag).
    # Players can add precollected items themselves via the generic "start_inventory" option.
    # If you want to add your own precollected items, you can do so via world.push_precollected().
    # if world.options.start_with_one_confetti_cannon:
    #     # We're adding a filler item, but you can also add progression items to the player's precollected inventory.
    #     starting_confetti_cannon = world.create_item("Confetti Cannon")
    #     world.push_precollected(starting_confetti_cannon)
