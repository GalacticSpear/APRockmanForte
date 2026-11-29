import typing
import names as LocationName

from BaseClasses import ItemClassification, Location
from worlds.AutoWorld import World

class RockmanForteLocation(Location):
    game = "Rockman & Forte"

STARTING_ID = 0X000000

main_stages_table = {
    LocationName.green_devil:               STARTING_ID + 0x0000,
    LocationName.cold_man:                  STARTING_ID + 0x0001,
    LocationName.astro_man:                 STARTING_ID + 0x0002,
    LocationName.ground_man:                STARTING_ID + 0x0003,
    LocationName.burner_man:                STARTING_ID + 0x0004,
    LocationName.pirate_man:                STARTING_ID + 0x0005,
    LocationName.dynamo_man:                STARTING_ID + 0x0006,
    LocationName.tengu_man:                 STARTING_ID + 0x0007,
    LocationName.magic_man:                 STARTING_ID + 0x0008,
    LocationName.wily:                      STARTING_ID + 0x0009
}

mid_bosses_table = {
    LocationName.snoler:                    STARTING_ID + 0x000A,
    LocationName.mother_mukamukade:         STARTING_ID + 0x000B,
    LocationName.move_cannon:               STARTING_ID + 0x000C,
}

king_stages_table = {
    LocationName.king_1:                    STARTING_ID + 0x000D,
    LocationName.king_2:                    STARTING_ID + 0x000E
}

crystal_trial_table = {
    LocationName.crystal_ice_wall_c:        STARTING_ID + 0x0011,
    LocationName.crystal_copy_vision_c:     STARTING_ID + 0x0012,
    LocationName.crystal_spread_drill_c:    STARTING_ID + 0x0013,
    LocationName.crystal_wave_burner_c:     STARTING_ID + 0x0014,
    LocationName.crystal_remote_mine_c:     STARTING_ID + 0x0015,
    LocationName.crystal_lightning_bolt_c:  STARTING_ID + 0x0016,
    LocationName.crystal_tengu_blade_c:     STARTING_ID + 0x0017,
    LocationName.crystal_magic_card_c:      STARTING_ID + 0x0018
}

crystal_bigbolt_table = {
    LocationName.crystal_ice_wall_b:        STARTING_ID + 0x0019,
    LocationName.crystal_copy_vision_b:     STARTING_ID + 0x001A,
    LocationName.crystal_spread_drill_b:    STARTING_ID + 0x001B,
    LocationName.crystal_wave_burner_b:     STARTING_ID + 0x001C,
    LocationName.crystal_remote_mine_b:     STARTING_ID + 0x001D,
    LocationName.crystal_lightning_bolt_b:  STARTING_ID + 0x001E,
    LocationName.crystal_tengu_blade_b:     STARTING_ID + 0x001F,
    LocationName.crystal_magic_card_b:      STARTING_ID + 0x0020    
}

auto_shop_table = {
    LocationName.shop_energy_balancer:      STARTING_ID + 0x0021,
    LocationName.shop_exit_device:          STARTING_ID + 0x0022,
    LocationName.shop_spike_saver:          STARTING_ID + 0x0023,
    LocationName.shop_tv_phone:             STARTING_ID + 0x0024,
    LocationName.shop_surprise_shell:       STARTING_ID + 0x0025,
    LocationName.shop_weakness_detector:    STARTING_ID + 0x0026,
    LocationName.shop_super_recover:        STARTING_ID + 0x0027,
    LocationName.shop_critical_boost:       STARTING_ID + 0x0028,
    LocationName.shop_generator:            STARTING_ID + 0x0029,
    LocationName.shop_energy_transfer:      STARTING_ID + 0x002A,
    LocationName.shop_shield_boost:         STARTING_ID + 0x002B,
    LocationName.shop_auto_recover:         STARTING_ID + 0x002C,
    LocationName.shop_scanner:              STARTING_ID + 0x002D,
    LocationName.shop_auto_charge:          STARTING_ID + 0x002E,
    LocationName.shop_heavy_charge:         STARTING_ID + 0x002F,
    LocationName.shop_cd_finder:            STARTING_ID + 0x0030,
    LocationName.shop_beat_shield:          STARTING_ID + 0x0031,
    LocationName.shop_eddie:                STARTING_ID + 0x0032,
    LocationName.shop_rush_search:          STARTING_ID + 0x0033,
    LocationName.shop_horizontal_slider:    STARTING_ID + 0x0034,
    LocationName.shop_super_booster:        STARTING_ID + 0x0035,
    LocationName.shop_hyper_shot:           STARTING_ID + 0x0036,
    LocationName.shop_treble_boost:         STARTING_ID + 0x0037
}

cd_table = {
    LocationName.robot_museum_cd1:          STARTING_ID + 0x0038,
    LocationName.robot_museum_cd2:          STARTING_ID + 0x0039,
    LocationName.robot_museum_cd3:          STARTING_ID + 0x003A,
    LocationName.cold_man_cd01_roll:        STARTING_ID + 0x003B,
    LocationName.cold_man_cd02_ice:         STARTING_ID + 0x003C,
    LocationName.cold_man_cd03_flash:       STARTING_ID + 0x003D,
    LocationName.cold_man_cd04_crystal:     STARTING_ID + 0x003E,
    LocationName.cold_man_cd05_blizzard:    STARTING_ID + 0x003F,
    LocationName.cold_man_cd06_knight:      STARTING_ID + 0x0040,
    LocationName.cold_man_cd07_freeze:      STARTING_ID + 0x0041,
    LocationName.cold_man_cd08_frost:       STARTING_ID + 0x0042,
    LocationName.cold_man_cd09_punk:        STARTING_ID + 0x0043,
    LocationName.cold_man_cd10_cold:        STARTING_ID + 0x0044,
    LocationName.cold_man_cd11_light:       STARTING_ID + 0x0045,
    LocationName.cold_man_cd12_wily:        STARTING_ID + 0x0046,
    LocationName.astro_man_cd01_fire:       STARTING_ID + 0x0047,
    LocationName.astro_man_cd02_gemini:     STARTING_ID + 0x0048,
    LocationName.astro_man_cd03_shadow:     STARTING_ID + 0x0049,
    LocationName.astro_man_cd04_ring:       STARTING_ID + 0x004A,
    LocationName.astro_man_cd05_star:       STARTING_ID + 0x004B,
    LocationName.astro_man_cd06_yamato:     STARTING_ID + 0x004C,
    LocationName.astro_man_cd07_astro:      STARTING_ID + 0x004D,
    LocationName.astro_man_cd08_enker:      STARTING_ID + 0x004E,
    LocationName.astro_man_cd09_terra:      STARTING_ID + 0x004F,
    LocationName.astro_man_cd10_saturn:     STARTING_ID + 0x0050,
    LocationName.astro_man_cd11_rod:        STARTING_ID + 0x0051,
    LocationName.astro_man_cd12_forte:      STARTING_ID + 0x0052,
    LocationName.ground_man_cd01_crash:     STARTING_ID + 0x0053,
    LocationName.ground_man_cd02_needle:    STARTING_ID + 0x0054,
    LocationName.ground_man_cd03_drill:     STARTING_ID + 0x0055,
    LocationName.ground_man_cd04_pharaoh:   STARTING_ID + 0x0056,
    LocationName.ground_man_cd05_stone:     STARTING_ID + 0x0057,
    LocationName.ground_man_cd06_burst:     STARTING_ID + 0x0058,
    LocationName.ground_man_cd07_shade:     STARTING_ID + 0x0059,
    LocationName.ground_man_cd08_sword:     STARTING_ID + 0x005A,
    LocationName.ground_man_cd09_uranus:    STARTING_ID + 0x005B,
    LocationName.ground_man_cd10_sunstar:   STARTING_ID + 0x005C,
    LocationName.ground_man_cd12_beat:      STARTING_ID + 0x005E,
    LocationName.ground_man_cd13_auto:      STARTING_ID + 0x005F,
    LocationName.burner_man_cd01_guts:      STARTING_ID + 0x0060,
    LocationName.burner_man_cd02_heat:      STARTING_ID + 0x0061,
    LocationName.burner_man_cd03_wood:      STARTING_ID + 0x0062,
    LocationName.burner_man_cd04_hard:      STARTING_ID + 0x0063,
    LocationName.burner_man_cd05_flame:     STARTING_ID + 0x0064,
    LocationName.burner_man_cd06_plant:     STARTING_ID + 0x0065,
    LocationName.burner_man_cd07_slash:     STARTING_ID + 0x0066,
    LocationName.burner_man_cd08_search:    STARTING_ID + 0x0067,
    LocationName.burner_man_cd09_pluto:     STARTING_ID + 0x0068,
    LocationName.burner_man_cd10_storm:     STARTING_ID + 0x0069,
    LocationName.burner_man_cd11_burner:    STARTING_ID + 0x006A,
    LocationName.burner_man_cd12_king:      STARTING_ID + 0x006B,
    LocationName.pirate_man_cd01_bubble:    STARTING_ID + 0x006C,
    LocationName.pirate_man_cd02_dive:      STARTING_ID + 0x006D,
    LocationName.pirate_man_cd03_wave:      STARTING_ID + 0x006E,
    LocationName.pirate_man_cd04_centaur:   STARTING_ID + 0x006F,
    LocationName.pirate_man_cd05_aqua:      STARTING_ID + 0x0070,
    LocationName.pirate_man_cd06_mercury:   STARTING_ID + 0x0071,
    LocationName.pirate_man_cd07_venus:     STARTING_ID + 0x0072,
    LocationName.pirate_man_cd08_neptune:   STARTING_ID + 0x0073,
    LocationName.pirate_man_cd09_water:     STARTING_ID + 0x0074,
    LocationName.pirate_man_cd10_pirate:    STARTING_ID + 0x0075,
    LocationName.dynamo_man_cd01_rockman:   STARTING_ID + 0x0076,
    LocationName.dynamo_man_cd02_elec:      STARTING_ID + 0x0077,
    LocationName.dynamo_man_cd03_quick:     STARTING_ID + 0x0078,
    LocationName.dynamo_man_cd04_magnet:    STARTING_ID + 0x0079,
    LocationName.dynamo_man_cd05_spark:     STARTING_ID + 0x007A,
    LocationName.dynamo_man_cd06_bright:    STARTING_ID + 0x007B,
    LocationName.dynamo_man_cd07_gravity:   STARTING_ID + 0x007C,
    LocationName.dynamo_man_cd08_napalm:    STARTING_ID + 0x007D,
    LocationName.dynamo_man_cd09_spring:    STARTING_ID + 0x007E,
    LocationName.dynamo_man_cd10_grenade:   STARTING_ID + 0x007F,
    LocationName.dynamo_man_cd11_dynamo:    STARTING_ID + 0x0080,
    LocationName.dynamo_man_cd12_rush:      STARTING_ID + 0x0081,
    LocationName.dynamo_man_cd13_duo:       STARTING_ID + 0x0082,
    LocationName.tengu_man_cd01_bomb:       STARTING_ID + 0x0083,
    LocationName.tengu_man_cd02_air:        STARTING_ID + 0x0084,
    LocationName.tengu_man_cd03_snake:      STARTING_ID + 0x0085,
    LocationName.tengu_man_cd04_skull:      STARTING_ID + 0x0086,
    LocationName.tengu_man_cd05_gyro:       STARTING_ID + 0x0087,
    LocationName.tengu_man_cd06_tomahawk:   STARTING_ID + 0x0088,
    LocationName.tengu_man_cd07_wind:       STARTING_ID + 0x0089,
    LocationName.tengu_man_cd08_cloud:      STARTING_ID + 0x008A,
    LocationName.tengu_man_cd09_tengu:      STARTING_ID + 0x008B,
    LocationName.tengu_man_cd10_mars:       STARTING_ID + 0x008C,
    LocationName.tengu_man_cd11_jupiter:    STARTING_ID + 0x008D,
    LocationName.tengu_man_cd12_eddie:      STARTING_ID + 0x008E,
    LocationName.tengu_man_cd13_treble:     STARTING_ID + 0x008F,
    LocationName.magic_man_cd01_cut:        STARTING_ID + 0x0090,
    LocationName.magic_man_cd02_metal:      STARTING_ID + 0x0091,
    LocationName.magic_man_cd03_top:        STARTING_ID + 0x0092,
    LocationName.magic_man_cd04_dust:       STARTING_ID + 0x0093,
    LocationName.magic_man_cd05_charge:     STARTING_ID + 0x0094,
    LocationName.magic_man_cd06_junk:       STARTING_ID + 0x0095,
    LocationName.magic_man_cd07_turbo:      STARTING_ID + 0x0096,
    LocationName.magic_man_cd08_clown:      STARTING_ID + 0x0097,
    LocationName.magic_man_cd09_quint:      STARTING_ID + 0x0098,
    LocationName.magic_man_cd10_ballade:    STARTING_ID + 0x0099,
    LocationName.magic_man_cd11_magic:      STARTING_ID + 0x009A,
    LocationName.magic_man_cd12_blues:      STARTING_ID + 0x009B
}

that_one_cd_that_i_hate = {
    LocationName.ground_man_cd11_ground:    STARTING_ID + 0x005D
}

fortress_midbosses = {
    LocationName.king_2_kt:                 STARTING_ID + 0x009C,
    LocationName.king_2_pt:                 STARTING_ID + 0x009D,
    LocationName.king_2_king:               STARTING_ID + 0x009E,
    LocationName.wily_cold_rematch:         STARTING_ID + 0x009F,
    LocationName.wily_astro_rematch:        STARTING_ID + 0x00A0,
    LocationName.wily_ground_rematch:       STARTING_ID + 0x00A1,
    LocationName.wily_burner_rematch:       STARTING_ID + 0x00A2,
    LocationName.wily_pirate_rematch:       STARTING_ID + 0x00A3,
    LocationName.wily_dynamo_rematch:       STARTING_ID + 0x00A4,
    LocationName.wily_tengu_rematch:        STARTING_ID + 0x00A5,
    LocationName.wily_magic_rematch:        STARTING_ID + 0x00A6
}

all_locations = {
    **main_stages_table,
    **mid_bosses_table,
    **king_stages_table,
    **crystal_trial_table,
    **crystal_bigbolt_table,
    **auto_shop_table,
    **cd_table,
    **that_one_cd_that_i_hate,
    **fortress_midbosses
}

location_table = {}

def setup_locations(world: World):
    location_table = {**all_locations}

    return location_table

lookup_id_to_name: typing.Dict[int, str] = {id: name for name, _ in all_locations.items()}