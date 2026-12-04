from dataclasses import dataclass
from Options import Choice, PerGameCommonOptions, Range, Toggle, DefaultOnToggle, OptionDict

class Goal(Choice):
    """
    Whether the final area will be The Boardroom or the Alf's Escape DLC.
    """

    display_name = "Goal"

    option_the_boardroom = 0
    option_alfs_escape = 1

    default = option_the_boardroom

class MudokonRequirement(Range):
    """
    The percentage of the Mudokons in the multiworld that need to be rescued before access is granted to The Boardroom or Alf's Escape.
    """
    display_name = "Mudokons Required"
    range_start = 25
    range_end = 100
    default = 50
    
class GenocideRun(Toggle):
    """
    Whether Mudokon checks should be awarded for killing them instead of saving them. This will remove certain Mudokons from the location pool that have no way to be killed.
    """
    display_name = "Genocide Run"
    
class AreaClears(DefaultOnToggle):
    """
    Whether completing an area should send a check.
    """
    display_name = "Area Clear Checks"
    
class ExtraAreaClears(Toggle):
    """
    Adds extra area clear checks for the Monsaic Lines, Paramonia, Scrabania and Stockyard Return, which are otherwise completely excluded due to having no Mudokons to rescue.
    """
    display_name = "Extra Area Clear Checks"
    
class BellSongs(Toggle):
    """
    Adds extra locations for the Bell Song stones in Monsaic Lines, Paramonia Trials and Scrabania Trials. This also makes the actual bell song an item in the multiworld.
    """
    display_name = "Bell Song Items and Locations"
    
class OriginalMudsOnly(Toggle):
    """
    Removes the locations for the extra Mudokons that New 'n' Tasty added to bring the original 99 up to 299.
    This drops the Mudokon count from 294 to 97, as two are in the Boardroom unlike in the original game.
    """
    display_name = "Exclude New 'n' Tasty's New Mudokons"

class JokeFiller(Toggle):
    """
    Whether or not some filler Mudokons can be replaced by useless joke items.
    """
    display_name = "Joke Filler Items"

class TrapChance(Range):
    """
    How many filler items will be replaced with traps. 0 means no additional traps, 100 means all filler items are traps.
    """
    display_name = "Trap Chance"
    range_start = 0
    range_end = 100
    default = 0
    
class TrapWeights(OptionDict):
    """How likely it is to receive each type of trap. Valid options are:
    none
    low
    medium
    high
    """
    display_name = "Trap Weights"
    default = {
        "Shock Trap": "low",
        "Trip Trap": "low",
        "QuikSave Trap": "none", # Potentially REALLY annoying if it triggers at a bad time, so make it an opt in.
        "Drop Trap": "low",
        "DVD Screensaver Trap": "low",
        "Scott The Woz Trap": "low",
        "Orthographic Trap": "none", # Potentially a little more nausating than some people might be comfortable with, so make it an opt in.
    }
    valid_values = ["none", "low", "medium", "high"]
    
class DeathLink(Toggle):
    """When you die, everyone who enabled DeathLink dies. Of course, the reverse is true too."""
    display_name = "DeathLink"
    
class DeathLinkAmnesty(Range):
    """Amount of forgiven deaths before sending a DeathLink.
    0 means that every death will send a DeathLink."""
    display_name = "DeathLink Amnesty"
    range_start = 0
    range_end = 20
    default = 10

class JokeRingLink(Toggle):
    """Makes saving a Mudokon also send out a single Ring to other RingLink games, while a Mudokon dying will take a Ring from other RingLink games.
    This option is purely for the sake of a joke."""
    display_name = "Joke RingLink"
    
@dataclass
class NNTOptions(PerGameCommonOptions):
    goal: Goal
    muds_required: MudokonRequirement
    genocide: GenocideRun
    area_clears: AreaClears
    extra_area_clears: ExtraAreaClears
    bell_song_items: BellSongs
    no_nnt_muds: OriginalMudsOnly
    joke_filler: JokeFiller
    filler_traps: TrapChance
    trap_weights: TrapWeights
    death_link: DeathLink
    death_link_amnesty: DeathLinkAmnesty
    ring_link: JokeRingLink
