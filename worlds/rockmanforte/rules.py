from __future__ import annotations

from typing import TYPE_CHECKING

from .options import CheckpointTeleporter, FinalStagesCheckpoints, RobotMasterWeakness, CrystalsRequired
from rule_builder.field_resolvers import FromOption
from rule_builder.options import OptionFilter
from rule_builder.rules import Has, HasAll, CanReachLocation, HasAny

import names as ItemName
import names as LocationName
from .options import LogicDifficulty, CDsRequired, RobotMastersRequired

if TYPE_CHECKING:
    from . import RockmanForteWorld

#Character
Rockman = Has(ItemName.rockman)
Forte = Has(ItemName.forte)

#Weapons
IceWall = Has(ItemName.ice_wall)
CopyVision = Has(ItemName.copy_vision)
SpreadDrill = Has(ItemName.spread_drill)
WaveBurner = Has(ItemName.wave_burner)
RemoteMine = Has(ItemName.remote_mine)
LightingBolt = Has(ItemName.lightning_bolt)
TenguBlade = Has(ItemName.tengu_blade)
MagicCard = Has(ItemName.magic_card)
AllWeapons = IceWall & CopyVision & SpreadDrill & WaveBurner & RemoteMine & LightingBolt & TenguBlade & MagicCard

#Access Codes
AccessCode_ColdMan = Has(ItemName.cold_man_access)
AccessCode_AstroMan = Has(ItemName.astro_man_access)
AccessCode_GroundMan = Has(ItemName.ground_man_access)
AccessCode_BurnerMan = Has(ItemName.burner_man_access)
AccessCode_PirateMan = Has(ItemName.pirate_man_access)
AccessCode_DynamoMan = Has(ItemName.dynamo_man_access)
AccessCode_TenguMan = Has(ItemName.tengu_man_access)
AccessCode_MagicMan = Has(ItemName.magic_man_access)

#Abilities
CanSlide = HasAll(ItemName.rockman, ItemName.slide)
CanCharge = HasAll(ItemName.rockman, ItemName.charge)
CanDash = HasAll(ItemName.forte, ItemName.dash)
CanDirectionalShot = HasAll(ItemName.forte, ItemName.directional_shots)
CanDoubleJump = HasAll(ItemName.forte, ItemName.double_jump)

#Utilities
SpikeSaver = Has(ItemName.spike_saver)
RushSearch = HasAll(ItemName.rockman, ItemName.rush_search)
CDFinder = HasAll(ItemName.rockman, ItemName.rush_search, ItemName.cd_finder)
HyperShot = HasAll(ItemName.forte, ItemName.hyper_shot)
SuperShot = HasAll(ItemName.forte, ItemName.super_shot)
TrebleBoost = HasAll(ItemName.forte, ItemName.treble_boost)
CanCheckpointTeleport = Has(ItemName.check_teleporter, options=[OptionFilter(CheckpointTeleporter, True)])

#Misc. Movement
UpgradedBuster = CanCharge | (SuperShot & CanDirectionalShot)
CanShotDown = CanDirectionalShot | TrebleBoost | WaveBurner | LightingBolt | IceWall | RemoteMine | SpreadDrill
MinimumGroundMovement = CanSlide | CanDash
ExtraAerialMovement = CanDoubleJump | IceWall | TrebleBoost

#Final Stages Unlock Requirements
EnoughCDs = Has(ItemName.cd, count=FromOption(CDsRequired))
EnoughStageClears = Has(ItemName.stage_clears, count=FromOption(RobotMastersRequired))
EnoughCrystals = Has(ItemName.crystal, count=FromOption(CrystalsRequired))
AutoShopW2Unlock = Has(ItemName.stage_clears, count=3)
AutoShopW3Unlock = Has(ItemName.stage_clears, count=6)
King1Clear = Has(ItemName.king1_clear)
King2Clear = Has(ItemName.king2_clear)

#Difficulty Setting
NormalDifficulty = [OptionFilter(LogicDifficulty, LogicDifficulty.option_normal)]
HardDifficulty = [OptionFilter(LogicDifficulty, LogicDifficulty.option_hard)]
CheckTeleporterExpected = CanCheckpointTeleport & [OptionFilter(FinalStagesCheckpoints, FinalStagesCheckpoints.option_true)]
CheckpointTeleportless = [OptionFilter(FinalStagesCheckpoints, FinalStagesCheckpoints.option_false)]
WeaknessExpected = [OptionFilter(RobotMasterWeakness, RobotMasterWeakness.option_weakness)]
UpgradedBusterExpected = [OptionFilter(RobotMasterWeakness, RobotMasterWeakness.option_upgraded_buster)]
NoWeakness = [OptionFilter(RobotMasterWeakness, RobotMasterWeakness.option_minimum)]

#Environment Specific
CanBreakIceBlocks = HasAny(ItemName.wave_burner, ItemName.spread_drill, ItemName.lightning_bolt, ItemName.remote_mine)
SlideOrExtraJump = CanSlide | ExtraAerialMovement
CanReachPirateMan = ((CanSlide | (CanDoubleJump & CanDash) | TrebleBoost | CanCheckpointTeleport) & NormalDifficulty) | HardDifficulty
CanReachPirateManTeleportless = CanSlide | (CanDoubleJump & CanDash) | TrebleBoost

#Final Stages Logic
CanReachKing1BossRockN = ((IceWall & CanSlide & CheckpointTeleportless) | (CanCheckpointTeleport | CheckTeleporterExpected)) & (CanCharge | CopyVision)
CanReachKing1BossRockH = (IceWall & CheckpointTeleportless) | (CanCheckpointTeleport | CheckTeleporterExpected)
CanReachKing1BossForteN = (((CanDoubleJump & CanDash & CheckpointTeleportless) | (CanCheckpointTeleport | CheckTeleporterExpected)) & ((CanDirectionalShot & SuperShot) | CopyVision))
CanReachKing1BossForteH = (((CanDoubleJump | IceWall) & CheckpointTeleportless) | (CanCheckpointTeleport | CheckTeleporterExpected))
CanBeatKingTankRock = IceWall & (RemoteMine & MagicCard & LightingBolt)
CanBeatKingTankForte = CanDoubleJump & (RemoteMine & MagicCard & LightingBolt)
CanBeatKingPlane = (CanBeatKingTankRock | CanBeatKingTankForte | CanCheckpointTeleport) & WaveBurner & SpreadDrill & RemoteMine
CanBeatKingN = (CanBeatKingPlane | CanCheckpointTeleport) & SpreadDrill & ((IceWall & CanSlide) | CanDoubleJump) & LightingBolt & NormalDifficulty
CanBeatKingH = (CanBeatKingPlane | CanCheckpointTeleport) & SpreadDrill & ((IceWall & CanSlide) | CanDoubleJump) & HardDifficulty
CanReachWilyN = (((Rockman & CanSlide & CanCharge & IceWall) | (Forte & CanDoubleJump & CanDash & SuperShot & (IceWall | TrebleBoost)))
                 & ((AllWeapons & WeaknessExpected) | NoWeakness | CanCheckpointTeleport) & WaveBurner)
CanReachWilyH = ((Rockman & CanSlide & CanCharge) | (Forte & CanDoubleJump & CanDash & SuperShot)
                 & ((AllWeapons & WeaknessExpected) | NoWeakness | CanCheckpointTeleport))

def set_all_rules(world: RockmanForteWorld) -> None:
    set_all_entrance_rules(world)
    set_all_location_rules(world)


def set_all_entrance_rules(world: RockmanForteWorld) -> None:
    stage_select = world.get_region("Stage Select")
    king_1 = world.get_region("King Stage 1")
    king_2 = world.get_region("King Stage 2")

    world.set_entrance(stage_select, world.get_region("Robot Museum"))
    world.set_entrance(stage_select, world.get_region("Auto Shop Wave 1"))
    world.set_entrance(stage_select, world.get_region("Crystal Gate"))
    world.set_entrance(stage_select, world.get_region("Cold Man"), AccessCode_ColdMan)
    world.set_entrance(stage_select, world.get_region("Astro Man"), AccessCode_AstroMan)
    world.set_entrance(stage_select, world.get_region("Ground Man"), AccessCode_GroundMan)
    world.set_entrance(stage_select, world.get_region("Burner Man"), AccessCode_BurnerMan)
    world.set_entrance(stage_select, world.get_region("Pirate Man"), AccessCode_PirateMan)
    world.set_entrance(stage_select, world.get_region("Dynamo Man"), AccessCode_DynamoMan)
    world.set_entrance(stage_select, world.get_region("Tengu Man"), AccessCode_TenguMan)
    world.set_entrance(stage_select, world.get_region("Magic Man"), AccessCode_MagicMan)
    world.set_entrance(stage_select, world.get_region("Auto Shop Wave 2"), AutoShopW2Unlock)
    world.set_entrance(stage_select, world.get_region("Auto Shop Wave 3"), AutoShopW3Unlock)
    world.set_entrance(stage_select, king_1, EnoughCDs & EnoughCrystals & EnoughStageClears)
    world.set_entrance(king_1, king_2, King1Clear)
    world.set_entrance(king_2, world.get_region("Wily Stage"), King1Clear & King2Clear)


def set_all_region_rules(world: RockmanForteWorld) -> None:
    world.get_regions()

def set_all_location_rules(world: RockmanForteWorld) -> None:

    # Robot Museum Locations
    world.set_rule(world.get_location(LocationName.robot_museum_cd1), RushSearch)
    world.set_rule(world.get_location(LocationName.robot_museum_cd2), RushSearch)
    world.set_rule(world.get_location(LocationName.robot_museum_cd3), RushSearch)

    # Robot Master Weakness Logic
    if world.options.robot_masters_weakness.option_weakness:
        world.set_rule(world.get_location(LocationName.cold_man), LightingBolt)
        world.set_rule(world.get_location(LocationName.astro_man), MagicCard)
        world.set_rule(world.get_location(LocationName.ground_man), RemoteMine & MinimumGroundMovement)
        world.set_rule(world.get_location(LocationName.burner_man), IceWall & MinimumGroundMovement & (SlideOrExtraJump | CanCheckpointTeleport))
        world.set_rule(world.get_location(LocationName.pirate_man), CanReachPirateMan & WaveBurner)
        world.set_rule(world.get_location(LocationName.dynamo_man), CopyVision & MinimumGroundMovement)
        world.set_rule(world.get_location(LocationName.tengu_man), SpreadDrill)
        world.set_rule(world.get_location(LocationName.magic_man), TenguBlade)
    elif world.options.robot_masters_weakness.option_upgraded_buster:
        world.set_rule(world.get_location(LocationName.cold_man), UpgradedBuster)
        world.set_rule(world.get_location(LocationName.astro_man), UpgradedBuster & MinimumGroundMovement)
        world.set_rule(world.get_location(LocationName.ground_man), UpgradedBuster & MinimumGroundMovement)
        world.set_rule(world.get_location(LocationName.burner_man), UpgradedBuster & MinimumGroundMovement & (SlideOrExtraJump | CanCheckpointTeleport))
        world.set_rule(world.get_location(LocationName.pirate_man), CanReachPirateMan & UpgradedBuster)
        world.set_rule(world.get_location(LocationName.dynamo_man), (UpgradedBuster | CopyVision) & MinimumGroundMovement)
        world.set_rule(world.get_location(LocationName.tengu_man), UpgradedBuster)
        world.set_rule(world.get_location(LocationName.magic_man), UpgradedBuster & MinimumGroundMovement)
    else:
        world.set_rule(world.get_location(LocationName.astro_man), MinimumGroundMovement | MagicCard)
        world.set_rule(world.get_location(LocationName.ground_man), MinimumGroundMovement | RemoteMine)
        world.set_rule(world.get_location(LocationName.burner_man), (MinimumGroundMovement | IceWall) & (SlideOrExtraJump | CanCheckpointTeleport))
        world.set_rule(world.get_location(LocationName.pirate_man), CanReachPirateMan)
        world.set_rule(world.get_location(LocationName.dynamo_man), (MinimumGroundMovement | CopyVision) & (SlideOrExtraJump | CanCheckpointTeleport))

    # Difficulty Based Logic
    if world.options.logic_difficulty.option_normal:
        world.set_rule(world.get_location(LocationName.cold_man_cd01_roll), ExtraAerialMovement)
        world.set_rule(world.get_location(LocationName.cold_man_cd12_wily), ExtraAerialMovement)
        world.set_rule(world.get_location(LocationName.astro_man_cd06_yamato), ExtraAerialMovement)
        world.set_rule(world.get_location(LocationName.astro_man_cd09_terra), CanDoubleJump & WaveBurner)
        world.set_rule(world.get_location(LocationName.ground_man_cd05_stone), (CanDoubleJump & IceWall) | TrebleBoost)
        world.set_rule(world.get_location(LocationName.burner_man_cd01_guts), CanDoubleJump | TrebleBoost)
        world.set_rule(world.get_location(LocationName.pirate_man_cd01_bubble), CanReachPirateManTeleportless)
        world.set_rule(world.get_location(LocationName.pirate_man_cd03_wave), CanReachPirateMan)
        world.set_rule(world.get_location(LocationName.pirate_man_cd04_centaur), CanReachPirateMan & RushSearch)
        world.set_rule(world.get_location(LocationName.pirate_man_cd06_mercury), CanReachPirateMan & RushSearch)
        world.set_rule(world.get_location(LocationName.pirate_man_cd07_venus), CanReachPirateMan)
        world.set_rule(world.get_location(LocationName.pirate_man_cd08_neptune), CanReachPirateMan & RushSearch)
        world.set_rule(world.get_location(LocationName.pirate_man_cd09_water), (CanDash & CanDoubleJump) | TrebleBoost | (CanSlide & WaveBurner & IceWall))
        world.set_rule(world.get_location(LocationName.pirate_man_cd10_pirate), CanReachPirateMan)
        world.set_rule(world.get_location(LocationName.dynamo_man_cd03_quick), CanSlide | CanDash)
        world.set_rule(world.get_location(LocationName.dynamo_man_cd06_bright), ((CanDoubleJump & IceWall) | TrebleBoost) & WaveBurner)
        world.set_rule(world.get_location(LocationName.tengu_man_cd05_gyro), ExtraAerialMovement)
        world.set_rule(world.get_location(LocationName.tengu_man_cd07_wind), ExtraAerialMovement | CanDash)
        world.set_rule(world.get_location(LocationName.magic_man_cd02_metal), (CanDash & CanDoubleJump) | IceWall | TrebleBoost)
        world.set_rule(world.get_location(LocationName.magic_man_cd04_dust), CanDoubleJump | TrebleBoost)
        world.set_rule(world.get_location(LocationName.magic_man_cd05_charge), CanDoubleJump | CanDash | TrebleBoost)
        world.set_rule(world.get_location(LocationName.king_1), CanReachKing1BossRockN | CanReachKing1BossForteN)
        world.set_rule(world.get_location(LocationName.king_2), (CanBeatKingN & (CheckTeleporterExpected | CheckpointTeleportless) &
                                                                 ((CanCharge & CanSlide) | (CanDoubleJump & CanDash & (WaveBurner | (CanDirectionalShot & SuperShot))))
                                                                 & RemoteMine))
    else:
        world.set_rule(world.get_location(LocationName.astro_man_cd06_yamato), ExtraAerialMovement | IceWall)
        world.set_rule(world.get_location(LocationName.astro_man_cd09_terra), WaveBurner)
        world.set_rule(world.get_location(LocationName.ground_man_cd05_stone), IceWall | TrebleBoost)
        world.set_rule(world.get_location(LocationName.burner_man_cd01_guts), CanDoubleJump | TrebleBoost | LightingBolt)
        world.set_rule(world.get_location(LocationName.pirate_man_cd04_centaur), RushSearch)
        world.set_rule(world.get_location(LocationName.pirate_man_cd06_mercury), RushSearch)
        world.set_rule(world.get_location(LocationName.pirate_man_cd08_neptune), RushSearch)
        world.set_rule(world.get_location(LocationName.dynamo_man_cd03_quick), SlideOrExtraJump | CanDash | CanCheckpointTeleport)
        world.set_rule(world.get_location(LocationName.dynamo_man_cd06_bright), (((CanDoubleJump | CanDash) & IceWall) | TrebleBoost) & WaveBurner) #*************************
        world.set_rule(world.get_location(LocationName.magic_man_cd04_dust), CanDoubleJump | TrebleBoost | LightingBolt)
        world.set_rule(world.get_location(LocationName.magic_man_cd05_charge), CanDoubleJump | CanDash | TrebleBoost | IceWall)
        world.set_rule(world.get_location(LocationName.king_1), CanReachKing1BossRockH | CanReachKing1BossForteH)
        world.set_rule(world.get_location(LocationName.king_2), (CanBeatKingH & (CheckTeleporterExpected | CheckpointTeleportless) &
                                                                ((CanCharge & CanSlide) | (CanDoubleJump & CanDash & (WaveBurner | CanDirectionalShot)))))

    # Cold Man Locations
    world.set_rule(world.get_location(LocationName.cold_man_cd02_ice), RushSearch)
    world.set_rule(world.get_location(LocationName.cold_man_cd03_flash), CanBreakIceBlocks)
    world.set_rule(world.get_location(LocationName.cold_man_cd04_crystal), RushSearch)
    world.set_rule(world.get_location(LocationName.cold_man_cd05_blizzard), CanBreakIceBlocks)
    world.set_rule(world.get_location(LocationName.cold_man_cd06_knight), CanSlide)
    world.set_rule(world.get_location(LocationName.cold_man_cd07_freeze), CanSlide)
    world.set_rule(world.get_location(LocationName.cold_man_cd08_frost), CanSlide)
    world.set_rule(world.get_location(LocationName.cold_man_cd10_cold), CanBreakIceBlocks)
    world.set_rule(world.get_location(LocationName.cold_man_cd11_light), CanBreakIceBlocks)

    # Astro Man Locations
    world.set_rule(world.get_location(LocationName.astro_man_cd01_fire), RushSearch)
    world.set_rule(world.get_location(LocationName.astro_man_cd02_gemini), RushSearch)
    world.set_rule(world.get_location(LocationName.astro_man_cd04_ring), RushSearch)
    world.set_rule(world.get_location(LocationName.astro_man_cd05_star), CanSlide)
    world.set_rule(world.get_location(LocationName.astro_man_cd07_astro), CanBreakIceBlocks)
    world.set_rule(world.get_location(LocationName.astro_man_cd08_enker), RushSearch)
    world.set_rule(world.get_location(LocationName.astro_man_cd12_forte), TrebleBoost)

    # Ground Man Locations
    world.set_rule(world.get_location(LocationName.ground_man_cd01_crash), SpikeSaver | LightingBolt)
    world.set_rule(world.get_location(LocationName.ground_man_cd02_needle), ExtraAerialMovement)
    world.set_rule(world.get_location(LocationName.ground_man_cd03_drill), SpikeSaver)
    world.set_rule(world.get_location(LocationName.ground_man_cd04_pharaoh), ExtraAerialMovement & CanShotDown)
    world.set_rule(world.get_location(LocationName.ground_man_cd08_sword), CanShotDown)
    world.set_rule(world.get_location(LocationName.ground_man_cd09_uranus), CanSlide)
    world.set_rule(world.get_location(LocationName.ground_man_cd10_sunstar), WaveBurner)
    world.set_rule(world.get_location(LocationName.ground_man_cd11_ground), RushSearch)
    world.set_rule(world.get_location(LocationName.ground_man_cd12_beat), RushSearch)
    world.set_rule(world.get_location(LocationName.ground_man_cd13_auto), CanSlide & RushSearch)

    # Burner Man Locations
    world.set_rule(world.get_location(LocationName.burner_man_cd02_heat), CanSlide & RushSearch)
    world.set_rule(world.get_location(LocationName.burner_man_cd03_wood), IceWall & RushSearch)
    world.set_rule(world.get_location(LocationName.burner_man_cd04_hard), ExtraAerialMovement)
    world.set_rule(world.get_location(LocationName.burner_man_cd05_flame), RushSearch)
    world.set_rule(world.get_location(LocationName.burner_man_cd07_slash), ExtraAerialMovement)
    world.set_rule(world.get_location(LocationName.burner_man_cd08_search), SpikeSaver | TrebleBoost)
    world.set_rule(world.get_location(LocationName.burner_man_cd09_pluto), RushSearch)
    world.set_rule(world.get_location(LocationName.burner_man_cd10_storm), CanSlide & SpreadDrill)
    world.set_rule(world.get_location(LocationName.burner_man_cd11_burner), (SpikeSaver & IceWall) | TrebleBoost)
    world.set_rule(world.get_location(LocationName.burner_man_cd12_king), CanSlide & SpreadDrill & WaveBurner)

    # Pirate Man Locations
    world.set_rule(world.get_location(LocationName.pirate_man_cd02_dive), CanSlide & RushSearch) # Only not difficulty related check
    world.set_rule(world.get_location(LocationName.pirate_man_cd05_aqua), RushSearch) # Only not difficulty related check 2

    # Dynamo Man Locations
    world.set_rule(world.get_location(LocationName.dynamo_man_cd01_rockman), SlideOrExtraJump & RushSearch)
    world.set_rule(world.get_location(LocationName.dynamo_man_cd02_elec), SlideOrExtraJump & RushSearch)
    world.set_rule(world.get_location(LocationName.dynamo_man_cd04_magnet), (SlideOrExtraJump | CanCheckpointTeleport) & RushSearch)
    world.set_rule(world.get_location(LocationName.dynamo_man_cd05_spark), CanSlide & IceWall)
    world.set_rule(world.get_location(LocationName.dynamo_man_cd07_gravity), CanSlide)
    world.set_rule(world.get_location(LocationName.dynamo_man_cd08_napalm), SlideOrExtraJump & RushSearch)
    world.set_rule(world.get_location(LocationName.dynamo_man_cd09_spring), ExtraAerialMovement | CanDash)
    world.set_rule(world.get_location(LocationName.dynamo_man_cd10_grenade), SlideOrExtraJump | CanDash | CanCheckpointTeleport)
    world.set_rule(world.get_location(LocationName.dynamo_man_cd11_dynamo), (SlideOrExtraJump | CanDash) & WaveBurner)
    world.set_rule(world.get_location(LocationName.dynamo_man_cd12_rush), SlideOrExtraJump & RushSearch)
    world.set_rule(world.get_location(LocationName.dynamo_man_cd13_duo), SlideOrExtraJump & RushSearch)
    world.set_rule(world.get_location(LocationName.move_cannon), SlideOrExtraJump | CanDash | CanCheckpointTeleport)

    # Tengu Man Locations
    world.set_rule(world.get_location(LocationName.tengu_man_cd01_bomb),RushSearch)
    world.set_rule(world.get_location(LocationName.tengu_man_cd02_air),RushSearch)
    world.set_rule(world.get_location(LocationName.tengu_man_cd04_skull), RushSearch)
    world.set_rule(world.get_location(LocationName.tengu_man_cd06_tomahawk), RushSearch)
    world.set_rule(world.get_location(LocationName.tengu_man_cd09_tengu), ExtraAerialMovement | CanDash)
    world.set_rule(world.get_location(LocationName.tengu_man_cd11_jupiter), TrebleBoost)
    world.set_rule(world.get_location(LocationName.tengu_man_cd12_eddie), RushSearch)
    world.set_rule(world.get_location(LocationName.tengu_man_cd13_treble), ExtraAerialMovement)

    # Magic Man Locations
    world.set_rule(world.get_location(LocationName.magic_man_cd01_cut), RushSearch)
    world.set_rule(world.get_location(LocationName.magic_man_cd03_top), RushSearch)
    world.set_rule(world.get_location(LocationName.magic_man_cd06_junk), RushSearch)
    world.set_rule(world.get_location(LocationName.magic_man_cd08_clown), RushSearch)
    world.set_rule(world.get_location(LocationName.magic_man_cd09_quint), RushSearch)
    world.set_rule(world.get_location(LocationName.magic_man_cd11_magic), RushSearch)
    world.set_rule(world.get_location(LocationName.magic_man_cd12_blues), RushSearch)

    # Crystal Gate Locations
    world.set_rule(world.get_location(LocationName.crystal_ice_wall_b), IceWall)
    world.set_rule(world.get_location(LocationName.crystal_ice_wall_c), IceWall)
    world.set_rule(world.get_location(LocationName.crystal_copy_vision_b), CopyVision)
    world.set_rule(world.get_location(LocationName.crystal_copy_vision_c), CopyVision)
    world.set_rule(world.get_location(LocationName.crystal_spread_drill_b), SpreadDrill)
    world.set_rule(world.get_location(LocationName.crystal_spread_drill_c), SpreadDrill)
    world.set_rule(world.get_location(LocationName.crystal_wave_burner_b), WaveBurner)
    world.set_rule(world.get_location(LocationName.crystal_wave_burner_c), WaveBurner)
    world.set_rule(world.get_location(LocationName.crystal_remote_mine_b), RemoteMine)
    world.set_rule(world.get_location(LocationName.crystal_remote_mine_c), RemoteMine)
    world.set_rule(world.get_location(LocationName.crystal_lightning_bolt_b), LightingBolt)
    world.set_rule(world.get_location(LocationName.crystal_lightning_bolt_c), LightingBolt)
    world.set_rule(world.get_location(LocationName.crystal_tengu_blade_b), TenguBlade)
    world.set_rule(world.get_location(LocationName.crystal_tengu_blade_c), TenguBlade)
    world.set_rule(world.get_location(LocationName.crystal_magic_card_b), MagicCard)
    world.set_rule(world.get_location(LocationName.crystal_magic_card_c), MagicCard)

    # Auto's Shop
    world.set_rule(world.get_location(LocationName.shop_weakness_detector), AutoShopW2Unlock)
    world.set_rule(world.get_location(LocationName.shop_critical_boost), AutoShopW2Unlock)
    world.set_rule(world.get_location(LocationName.shop_super_recover), AutoShopW2Unlock)
    world.set_rule(world.get_location(LocationName.shop_eddie), AutoShopW2Unlock & Rockman)
    world.set_rule(world.get_location(LocationName.shop_rush_search), AutoShopW2Unlock & Rockman)
    world.set_rule(world.get_location(LocationName.shop_horizontal_slider), AutoShopW2Unlock & Forte)
    world.set_rule(world.get_location(LocationName.shop_super_booster), AutoShopW2Unlock & Forte)
    world.set_rule(world.get_location(LocationName.shop_treble_boost), AutoShopW2Unlock & Forte)
    world.set_rule(world.get_location(LocationName.shop_auto_charge), (AutoShopW2Unlock & Rockman) | (AutoShopW3Unlock & Forte))

    world.set_rule(world.get_location(LocationName.shop_generator), AutoShopW3Unlock)
    world.set_rule(world.get_location(LocationName.energy_transfer), AutoShopW3Unlock)
    world.set_rule(world.get_location(LocationName.shield_boost), AutoShopW3Unlock)
    world.set_rule(world.get_location(LocationName.shop_scanner), AutoShopW3Unlock)
    world.set_rule(world.get_location(LocationName.shop_heavy_charge), AutoShopW3Unlock & Rockman)
    world.set_rule(world.get_location(LocationName.shop_cd_finder), AutoShopW3Unlock & Rockman)
    world.set_rule(world.get_location(LocationName.shop_beat_shield), AutoShopW3Unlock & Rockman)
    world.set_rule(world.get_location(LocationName.shop_auto_recover), AutoShopW3Unlock & Rockman)
    world.set_rule(world.get_location(LocationName.shop_hyper_shot), AutoShopW3Unlock & Forte)

    # Final Stages Sub-Bosses
    if world.options.final_stages_checks.option_true:
        world.set_rule(world.get_location(LocationName.king_2_kt), CanBeatKingTankRock | CanBeatKingTankForte)
        world.set_rule(world.get_location(LocationName.king_2_pt), CanBeatKingPlane)
        world.set_rule(world.get_location(LocationName.king_2_king), CanBeatKingN | CanBeatKingH)

        world.set_rule(world.get_location(LocationName.wily_cold_rematch), CanReachLocation(LocationName.cold_man))
        world.set_rule(world.get_location(LocationName.wily_astro_rematch), (CanReachLocation(LocationName.wily_cold_rematch) | CanCheckpointTeleport)
                                                                            & CanReachLocation(LocationName.astro_man))
        world.set_rule(world.get_location(LocationName.wily_dynamo_rematch), (CanReachLocation(LocationName.wily_astro_rematch) | CanCheckpointTeleport) & (IceWall | TrebleBoost)
                                                                            & (CanReachLocation(LocationName.dynamo_man)))
        world.set_rule(world.get_location(LocationName.wily_pirate_rematch), (CanReachLocation(LocationName.wily_dynamo_rematch) | CanCheckpointTeleport)
                                                                            & (CanReachLocation(LocationName.pirate_man)))
        world.set_rule(world.get_location(LocationName.wily_burner_rematch), (CanReachLocation(LocationName.wily_pirate_rematch) | CanCheckpointTeleport)
                                                                            & ((CanSlide | WaveBurner) | HardDifficulty) & (CanReachLocation(LocationName.burner_man)))
        world.set_rule(world.get_location(LocationName.wily_magic_rematch), (CanReachLocation(LocationName.wily_burner_rematch) | CanCheckpointTeleport)
                                                                            & (CanReachLocation(LocationName.magic_man)))
        world.set_rule(world.get_location(LocationName.wily_ground_rematch), (CanReachLocation(LocationName.wily_magic_rematch) | CanCheckpointTeleport)
                                                                            & (CanReachLocation(LocationName.ground_man)))
        world.set_rule(world.get_location(LocationName.wily_tengu_rematch), (CanReachLocation(LocationName.wily_ground_rematch) | CanCheckpointTeleport)
                                                                            & (CanReachLocation(LocationName.tengu_man)))

    # Completion Rules
    world.set_rule(world.get_location(LocationName.wily), (CanReachWilyN | CanReachWilyH) & RemoteMine & MagicCard & LightingBolt)
    world.set_completion_rule(CanReachLocation(LocationName.wily))
    world.set_completion_rule(Has("Victory"))