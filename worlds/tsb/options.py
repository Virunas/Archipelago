from dataclasses import dataclass

from Options import Choice, OptionGroup, PerGameCommonOptions, Range, Toggle

# In this file, we define the options the player can pick.
# The most common types of options are Toggle, Range and Choice.

# Options will be in the game's template yaml.
# They will be represented by checkboxes, sliders etc. on the game's options page on the website.
# (Note: Options can also be made invisible from either of these places by overriding Option.visibility.
#  APQuest doesn't have an example of this, but this can be used for secret / hidden / advanced options.)

# For further reading on options, you can also read the Options API Document:
# https://github.com/ArchipelagoMW/Archipelago/blob/main/docs/options%20api.md


# The first type of Option we'll discuss is the Toggle.
# A toggle is an option that can either be on or off. This will be represented by a checkbox on the website.
# The default for a toggle is "off".
# If you want a toggle to be on by default, you can use the "DefaultOnToggle" class instead of the "Toggle" class.

# class BonusEnding(Toggle):
#     """
#     Changes your goal from "save Lucas" to "collect x number of cards and talk to the demon in the Room of Old Habits."
#     The playing cards become progression, as they are now required to goal.
#     """

# #     # The docstring of an option is used as the description on the website and in the template yaml.

# #     # You'll also want to set a display name, which will determine what the option is called on the website.
#     display_name = "Bonus Ending"


# class HardMode(Toggle):
#     """
#     Makes the game harder by killing you on immediate contact with an enemy, instead of draining health over time.
#     """
#     display_name = "Hard Mode"


# class ShuffleMovement(Toggle):
#     """
#     Shuffles the ability to peer through doors and hide in closets.
#     """

#     display_name = "Shuffle Movement"


# class ShuffleKnowledge(Toggle):
#     """
#     Shuffles the things you permanently learn like secret passages and codes.
#     """

#     display_name = "Shuffle Knowledge"


# class ShuffleMirrors(Toggle):
#     """
#     Randomize which mirrors are connected to each other.
#     Warp connections are still 'coupled', i.e. if mirror A warps to mirror B, then B will take you back to A.
#     """
#     display_name = "Shuffle Mirrors"


# class CardsRequired(Range):
#     """
#     The number of cards required to complete the bonus ending.
#     """

#     display_name = "Cards Required"

#     range_start = 1
#     range_end = 52
#     default = 52


class TrapChance(Range):
    """
    Percentage chance of a filler item being replaced by a trap.
    """

    display_name = "Trap Chance"

    range_start = 0
    range_end = 100
    default = 0


# # A Range is a numeric option with a min and max value. This will be represented by a slider on the website.
# class ConfettiExplosiveness(Range):
#     """
#     How much confetti each use of a confetti cannon will fire.
#     """

#     display_name = "Confetti Explosiveness"

#     range_start = 0
#     range_end = 10

#     # Range options must define an explicit default value.
#     default = 3


# # A Choice is an option with multiple discrete choices. This will be represented by a dropdown on the website.
# class PlayerSprite(Choice):
#     """
#     The sprite that the player will have.
#     """

#     display_name = "Player Sprite"

#     option_human = 0
#     option_duck = 1
#     option_horse = 2
#     option_cat = 3

#     # Choice options must define an explicit default value.
#     default = option_human

#     # For choices, you can also define aliases.
#     # For example, we could make it so "player_sprite: kitty" resolves to "player_sprite: cat" like this:
#     alias_kitty = option_cat


# We must now define a dataclass inheriting from PerGameCommonOptions that we put all our options in.
# This is in the format "option_name_in_snake_case: OptionClassName".
@dataclass
class TSBOptions(PerGameCommonOptions):
    # bonus_ending: BonusEnding
    # hard_mode: HardMode
    # shuffle_movement: ShuffleMovement
    # shuffle_knowledge: ShuffleKnowledge
    # shuffle_mirrors: ShuffleMirrors
    # cards_required: CardsRequired
    trap_chance: TrapChance

    # If we want to group our options by similar type, we can do so as well. This looks nice on the website.
    # option_groups = [
    #     # OptionGroup(
    #     #     "Gameplay Options",
    #     #     [BonusEnding, HardMode, CardsRequired,
    #     #         ShuffleMovement, ShuffleKnowledge, ShuffleMirrors, TrapChance],
    #     # ),
    # ]

    # Finally, we can define some option presets if we want the player to be able to quickly choose a specific "mode".
    # option_presets = {
    #     "standard": {
    #         # "hard_mode": False,
    #         # "bonus_ending": False,
    #         # "cards_required": 52,
    #         # "shuffle_movement": False,
    #         # "shuffle_knowledge": True,
    #         # "shuffle_mirrors": False,
    #         # "trap_chance": 0,
    #     },
    # "advanced": {
    #     "hard_mode": True,
    #     "bonus_ending": True,
    #     "cards_required": 52,
    #     "shuffle_movement": True,
    #     "shuffle_knowledge": True,
    #     "shuffle_mirrors": True,
    #     "trap_chance": 5,
    # },
}
