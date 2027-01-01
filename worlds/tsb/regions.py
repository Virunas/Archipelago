from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Entrance, Region

if TYPE_CHECKING:
    from .world import TSBWorld

# A region is a container for locations ("checks"), which connects to other regions via "Entrance" objects.
# Many games will model their Regions after physical in-game places, but you can also have more abstract regions.
# For a location to be in logic, its containing region must be reachable.
# The Entrances connecting regions can have rules - more on that in rules.py.
# This makes regions especially useful for traversal logic ("Can the player reach this part of the map?")

# Every location must be inside a region, and you must have at least one region.
# This is why we create regions first, and then later we create the locations (in locations.py).


def create_and_connect_regions(world: TSBWorld) -> None:
    create_all_regions(world)
    connect_regions(world)


def create_all_regions(world: TSBWorld) -> None:
    # Creating a region is as simple as calling the constructor of the Region class.
    entrance = Region("Entrance", world.player, world.multiworld)
    garden = Region("Garden", world.player, world.multiworld)
    garden_shack = Region("Garden Shack", world.player, world.multiworld)
    casino_staff = Region("Casino Staff Area", world.player, world.multiworld)
    guest_room = Region("Guest Room", world.player, world.multiworld)
    guest_secret = Region("Guest Secret Room", world.player, world.multiworld)
    music_room = Region("Music Room", world.player, world.multiworld)
    theatre = Region("Theatre", world.player, world.multiworld)
    bar_cellar = Region("Bar Cellar", world.player, world.multiworld)
    bar_vip = Region("Bar VIP", world.player, world.multiworld)
    library_front = Region("Library Front", world.player, world.multiworld)
    library_back = Region("Library Back", world.player, world.multiworld)
    heaven_hell = Region("Heaven & Hell", world.player, world.multiworld)
    basement_main = Region("Basement Main", world.player, world.multiworld)
    basement_secret_room = Region(
        "Basement Secret Room", world.player, world.multiworld
    )
    basement_mirror_hub = Region(
        "Basement Mirror Hub", world.player, world.multiworld
    )
    chapel = Region("Chapel", world.player, world.multiworld)
    clocktower = Region("Clock Tower", world.player, world.multiworld)

    # Let's put all these regions in a list.
    regions = [
        entrance,
        garden,
        garden_shack,
        casino_staff,
        guest_room,
        guest_secret,
        music_room,
        theatre,
        bar_cellar,
        bar_vip,
        library_front,
        library_back,
        heaven_hell,
        basement_main,
        basement_secret_room,
        basement_mirror_hub,
        chapel,
        clocktower,
    ]

    # Some regions may only exist if the player enables certain options.
    # In our case, the Hammer locks the top middle chest in its own room if the hammer option is enabled.
    # if world.options.hammer:
    #     top_middle_room = Region("Top Middle Room", world.player, world.multiworld)
    #     regions.append(top_middle_room)

    # We now need to add these regions to multiworld.regions so that AP knows about their existence.
    world.multiworld.regions += regions


def connect_regions(world: TSBWorld) -> None:
    # We have regions now, but still need to connect them to each other.
    # But wait, we no longer have access to the region variables we created in create_all_regions()!
    # Luckily, once you've submitted your regions to multiworld.regions,
    # you can get them at any time using world.get_region(...).
    entrance = world.get_region("Entrance")
    garden = world.get_region("Garden")
    garden_shack = world.get_region("Garden Shack")
    casino_staff = world.get_region("Casino Staff Area")
    guest_room = world.get_region("Guest Room")
    guest_secret = world.get_region("Guest Secret Room")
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

    # Okay, now we can get connecting. For this, we need to create Entrances.
    # Entrances are inherently one-way, but crucially, AP assumes you can always return to the origin region.
    # One way to create an Entrance is by calling the Entrance constructor.
    # entrance_to_garden = Entrance(
    #     world.player, "Entrance to Garden", parent=entrance)
    # entrance.exits.append(entrance_to_garden)

    # # You can then connect the Entrance to the target region.
    # entrance_to_garden.connect(garden)

    # An even easier way is to use the region.connect helper.

    # Access rules for these named connections are set in rules.py via world.get_entrance().
    entrance.connect(garden, "Entrance to Garden")
    entrance.connect(guest_room, "Entrance to Guest Room")
    entrance.connect(theatre, "Entrance to Theatre")
    entrance.connect(basement_main, "Entrance to Basement Main")
    entrance.connect(bar_cellar, "Entrance to Bar Cellar")
    entrance.connect(library_front, "Entrance to Library Front")
    garden.connect(garden_shack, "Garden to Garden Shack")
    entrance.connect(casino_staff, "Entrance to Casino Staff Area")
    entrance.connect(bar_vip, "Entrance to Bar VIP")

    guest_room.connect(guest_secret, "Guest Room to Guest Secret Room")
    guest_room.connect(music_room, "Guest Room to Music Room")
    guest_room.connect(theatre, "Guest Room to Theatre")
    theatre.connect(guest_room, "Theatre to Guest Room")
    casino_staff.connect(
        basement_mirror_hub, "Casino Staff Area to Basement Mirror Hub"
    )

    basement_mirror_hub.connect(
        casino_staff, "Basement Mirror Hub to Casino Staff Area"
    )

    basement_mirror_hub.connect(theatre, "Basement Mirror Hub to Theatre")
    theatre.connect(basement_mirror_hub, "Theatre to Basement Mirror Hub")
    basement_mirror_hub.connect(
        basement_main, "Basement Mirror Hub to Basement Main"
    )
    basement_main.connect(
        basement_mirror_hub, "Basement Main to Basement Mirror Hub"
    )
    basement_mirror_hub.connect(
        library_front, "Basement Mirror Hub to Library Front"
    )
    library_front.connect(
        basement_mirror_hub, "Library Front to Basement Mirror Hub"
    )
    basement_mirror_hub.connect(
        guest_room, "Basement Mirror Hub to Guest Room"
    )
    guest_room.connect(
        basement_mirror_hub, "Guest Room to Basement Mirror Hub"
    )
    basement_mirror_hub.connect(
        heaven_hell, "Basement Mirror Hub to Heaven & Hell")
    heaven_hell.connect(basement_mirror_hub,
                        "Heaven & Hell to Basement Mirror Hub")
    basement_main.connect(
        basement_secret_room, "Basement Main to Basement Secret Room"
    )
    bar_cellar.connect(basement_main, "Bar Cellar to Basement Main")
    basement_main.connect(bar_cellar, "Basement Main to Bar Cellar")
    guest_room.connect(library_front, "Guest Room to Library Front")
    library_front.connect(guest_room, "Library Front to Guest Room")
    chapel.connect(clocktower, "Chapel to Clock Tower")
    library_back.connect(heaven_hell, "Library Back to Heaven & Hell")
    library_front.connect(library_back, "Library Front to Library Back")
    heaven_hell.connect(guest_room, "Heaven & Hell to Guest Room")
    heaven_hell.connect(chapel, "Heaven & Hell to Chapel")
    heaven_hell.connect(library_back, "Heaven & Hell to Library Back")

    theatre.connect(bar_cellar, "Theatre to Bar Cellar")

    # Some Entrances may only exist if the player enables certain options.
    # In our case, the Hammer locks the top middle chest in its own room if the hammer option is enabled.
    # In this case, we previously created an extra "Top Middle Room" region that we now need to connect to Overworld.
    # if world.options.hammer:
    #     top_middle_room = world.get_region("Top Middle Room")
    #     overworld.connect(top_middle_room, "Overworld to Top Middle Room")
