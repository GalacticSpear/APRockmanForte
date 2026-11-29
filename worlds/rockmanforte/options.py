from dataclasses import dataclass

from .items import abilities_table, access_codes_table
from Options import Choice, OptionGroup, PerGameCommonOptions, Range, Toggle, OptionSet

# ------------------------ GENERAL OPTIONS ------------------------

class StartingCharacter(Choice):
    """
    Which character the player should start with, or if both Rockman and Forte should be available from start.
    """

    display_name = "Starting Character(s)"

    option_rockman = 0
    option_forte = 1
    option_rockmanforte = 2

    default = option_rockman

class StartingAccessCodes(Choice):
    """
    How many Robot Master Access Codes you start the game with:
    - Vanilla: Start with 3 Robot Master stages available
    - Classic: Start with only one Robot Master stage available
    """

    display_name = "Starting Amount of Access Codes"

    option_vanilla = 0
    option_classic = 1

    default = option_vanilla

class BlacklistedAccessCodes(OptionSet):
    """
    List of access codes that should not appear at the start of the game, valid options:
    - Cold Man Access Codes
    - Astro Man Access Codes
    - Ground Man Access Codes
    - Burner Man Access Codes
    - Pirate Man Access Codes
    - Dynamo Man Access Codes
    - Tengu Man Access Codes
    - Magic Man Access Codes
    """
    display_name = "Blacklisted Starting Access Codes"
    default = {}
    valid_keys = {access_code for access_code in access_codes_table}

class AbilityShuffle(OptionSet):
    """
    Basic abilities from both Rockman and Forte will be randomized:
    - Slide
    - Charge
    - Directional Shots
    - Double Jump
    - Dash
    """
    display_name = "Ability Shuffle"
    default = {ability for ability in abilities_table}
    valid_keys = {ability for ability in abilities_table}

# ------------------------ GOAL OPTIONS ------------------------

class CDsRequired(Range):
    """
    Percentage of CDs Required to unlock the final stages
    """

    display_name = "CDs Required"

    range_start = 35
    range_end = 100
    default = 75

class RobotMastersRequired(Range):
    """
    How many robot master stages you need to beat to unlock the final stages
    """

    display_name = "Robot Masters Required"

    range_start = 0
    range_end = 8
    default = 6

class CrystalsRequired(Range):
    """
    How many Crystals you need to destroy to unlock the final stages
    """

    display_name = "Crystals Required"

    range_start = 0
    range_end = 8
    default = 6

class FinalStagesChecks(Toggle):
    """
    Add Checks to the mid-bosses and Robot Master rematches in the Fortress Stages
    """
    display_name = "Final Stages Checks"

    option_only_stage_clears = 0
    option_all_bosses = 1

    default = option_only_stage_clears

# ------------------------ DIFFICULTY OPTIONS ------------------------

class RobotMasterWeakness(Choice):
    """
    How the logic will adapt to the way you fight the first 8 robot masters:
    Weakness = Logic always expects the player to have the robot master weakness
    Upgraded Buster = Logic expects the player to at least have either Rockman and his charged buster or Bass and his Super Shot
    Minimum = Only the bare minimum is expected to defeat the robot masters
    """
    display_name = "Robot Master Weakness Logic"

    option_weakness = 0
    option_upgraded_buster = 1
    option_minimum = 2

    default = option_weakness

class LogicDifficulty(Choice):
    """
    Normal: Always expects to get to the locations in the intended way
    Hard: Logic might expect some precise movement, creative weapons usage and midair ice wall jumps
    """

    display_name = "Logic Difficulty"

    option_normal = 0
    option_hard = 1

    default = option_normal

class SkipGroundManCD(Toggle):
    """
    Enable to skip the CD at the end of Ground Man's stage
    """
    display_name = "Skip Final CD in Ground Man's Stage"
    default = False

# ------------------------ QOL OPTIONS ------------------------

class InfiniteLives(Toggle):
    """
    Turn on if you want to have infinite lives
    """
    display_name = "Infinite Lives"
    default = False

class RechargeWeapons(Toggle):
    """
    Recharge all weapons after dying²
    """
    display_name = "Recharge all weapons after dying"
    default = True

class CheckpointTeleporter(Toggle):
    """
    Checkpoint Teleporter is a new item added to the randomizer, which allows the player to choose which checkpoint to start with in the stage select, even if the player didn't reach it normally yet.

    Enable it to add it to the pool.
    """
    display_name = "Add Checkpoint Teleporter to the Pool"
    default = True

class FinalStagesCheckpoints(Toggle):
    """
    Keep enabled for the logic to always expect the player to have Checkpoint Teleporter for Fortress Stages (Ignored if Checkpoint Teleporter is disabled)
    """
    display_name = "Final Stages Checkpoints"
    default = False

# ------------------------------------------------------------------------------------------------

@dataclass
class RockmanForteOptions(PerGameCommonOptions):
    starting_character: StartingCharacter
    starting_access_codes: StartingAccessCodes
    ability_shuffle: AbilityShuffle
    blacklisted_access_codes: BlacklistedAccessCodes

    cds_required: CDsRequired
    robot_masters_required: RobotMastersRequired
    crystals_required: CrystalsRequired
    final_stages_checks: FinalStagesChecks

    logic_difficulty: LogicDifficulty
    robot_masters_weakness: RobotMasterWeakness
    skip_groundman_cd: SkipGroundManCD

    infinite_lives: InfiniteLives
    recharge_weapons: RechargeWeapons
    checkpoint_teleporter: CheckpointTeleporter
    final_stages_checkpoints: FinalStagesCheckpoints

option_groups = [
    OptionGroup(
        "General Options",
        [StartingCharacter, StartingAccessCodes, BlacklistedAccessCodes, AbilityShuffle],
    ),
    OptionGroup(
        "Goals",
        [CDsRequired, RobotMastersRequired, CrystalsRequired, FinalStagesChecks],
    ),
    OptionGroup(
        "Difficulty Options",
        [LogicDifficulty, RobotMasterWeakness, SkipGroundManCD],
    ),
    OptionGroup(
        "Quality of Life Options",
        [InfiniteLives, RechargeWeapons, CheckpointTeleporter, FinalStagesCheckpoints],
    ),
]