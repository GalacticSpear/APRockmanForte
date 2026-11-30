import typing
import names as ItemName
import random

from BaseClasses import Item, ItemClassification

class ItemData(typing.NamedTuple):
    code: typing.Optional[int]
    classification: ItemClassification
    quantity: int = 1

STARTING_ID = 0X000001

class RockmanForteItem(Item):
    game = "Rockman & Forte"

#Item Tables
character_table = {
    ItemName.rockman:            ItemData(STARTING_ID + 0x0000, ItemClassification.progression),
    ItemName.forte:              ItemData(STARTING_ID + 0x0001, ItemClassification.progression)
}

access_codes_table = {
    ItemName.cold_man_access:    ItemData(STARTING_ID + 0x0002, ItemClassification.progression | ItemClassification.useful),
    ItemName.astro_man_access:   ItemData(STARTING_ID + 0x0003, ItemClassification.progression | ItemClassification.useful),
    ItemName.ground_man_access:  ItemData(STARTING_ID + 0x0004, ItemClassification.progression | ItemClassification.useful),
    ItemName.burner_man_access:  ItemData(STARTING_ID + 0x0005, ItemClassification.progression | ItemClassification.useful),
    ItemName.pirate_man_access:  ItemData(STARTING_ID + 0x0006, ItemClassification.progression | ItemClassification.useful),
    ItemName.dynamo_man_access:  ItemData(STARTING_ID + 0x0007, ItemClassification.progression | ItemClassification.useful),
    ItemName.tengu_man_access:   ItemData(STARTING_ID + 0x0008, ItemClassification.progression | ItemClassification.useful),
    ItemName.magic_man_access:   ItemData(STARTING_ID + 0x0009, ItemClassification.progression | ItemClassification.useful),
}

weapons_table = {
    ItemName.ice_wall:          ItemData(STARTING_ID + 0x000A, ItemClassification.progression | ItemClassification.useful),
    ItemName.copy_vision:       ItemData(STARTING_ID + 0x000B, ItemClassification.progression | ItemClassification.useful),
    ItemName.spread_drill:      ItemData(STARTING_ID + 0x000C, ItemClassification.progression | ItemClassification.useful),
    ItemName.wave_burner:       ItemData(STARTING_ID + 0x000D, ItemClassification.progression | ItemClassification.useful),
    ItemName.remote_mine:       ItemData(STARTING_ID + 0x000E, ItemClassification.progression | ItemClassification.useful),
    ItemName.lightning_bolt:    ItemData(STARTING_ID + 0x000F, ItemClassification.progression | ItemClassification.useful),
    ItemName.tengu_blade:       ItemData(STARTING_ID + 0x0010, ItemClassification.progression | ItemClassification.useful),
    ItemName.magic_card:        ItemData(STARTING_ID + 0x0011, ItemClassification.progression | ItemClassification.useful),
}

abilities_table = {
    ItemName.slide:             ItemData(STARTING_ID + 0x0012, ItemClassification.progression | ItemClassification.useful),
    ItemName.charge:            ItemData(STARTING_ID + 0x0013, ItemClassification.progression | ItemClassification.useful),
    ItemName.directional_shots: ItemData(STARTING_ID + 0x0014, ItemClassification.progression | ItemClassification.useful),
    ItemName.double_jump:       ItemData(STARTING_ID + 0x0015, ItemClassification.progression | ItemClassification.useful),
    ItemName.dash:              ItemData(STARTING_ID + 0x0016, ItemClassification.progression | ItemClassification.useful),
}

special_item_table = {
    ItemName.cd:                ItemData(STARTING_ID + 0x0017, ItemClassification.progression),
    ItemName.big_bolt:          ItemData(STARTING_ID + 0x0018, ItemClassification.filler)
}

common_item_table = {
    ItemName.mini_bolt:         ItemData(STARTING_ID + 0x0019, ItemClassification.filler),
    ItemName.bolt:              ItemData(STARTING_ID + 0x001A, ItemClassification.filler),
    ItemName.one_up:            ItemData(STARTING_ID + 0x001B, ItemClassification.filler),
    ItemName.energy_refill:     ItemData(STARTING_ID + 0x001C, ItemClassification.filler),
    ItemName.weapon_refill:     ItemData(STARTING_ID + 0x001D, ItemClassification.filler)
}

both_upgrades_table = {
    ItemName.spike_saver:       ItemData(STARTING_ID + 0x001E, ItemClassification.progression | ItemClassification.useful),
    ItemName.surprise_shell:    ItemData(STARTING_ID + 0x001F, ItemClassification.useful),
    ItemName.energy_balancer:   ItemData(STARTING_ID + 0x0020, ItemClassification.useful),
    ItemName.check_teleporter:  ItemData(STARTING_ID + 0x0021, ItemClassification.progression | ItemClassification.useful),
    ItemName.tv_phone:          ItemData(STARTING_ID + 0x0022, ItemClassification.useful),
    ItemName.weakness_detector: ItemData(STARTING_ID + 0x0023, ItemClassification.useful),
    ItemName.super_recover:     ItemData(STARTING_ID + 0x0024, ItemClassification.useful),
    ItemName.critical_boost:    ItemData(STARTING_ID + 0x0025, ItemClassification.useful),
    ItemName.generator:         ItemData(STARTING_ID + 0x0026, ItemClassification.useful),
    ItemName.energy_transfer:   ItemData(STARTING_ID + 0x0027, ItemClassification.useful),
    ItemName.shield_boost:      ItemData(STARTING_ID + 0x0028, ItemClassification.useful),
    ItemName.auto_recover:      ItemData(STARTING_ID + 0x0029, ItemClassification.useful),
    ItemName.scanner:           ItemData(STARTING_ID + 0x002A, ItemClassification.useful),
}

rockman_upgrades_table = {
    ItemName.auto_charge:       ItemData(STARTING_ID + 0x002B, ItemClassification.useful),
    ItemName.heavy_charge:      ItemData(STARTING_ID + 0x002C, ItemClassification.useful),
    ItemName.cd_finder:         ItemData(STARTING_ID + 0x002D, ItemClassification.progression | ItemClassification.useful),
    ItemName.beat_shield:       ItemData(STARTING_ID + 0x002E, ItemClassification.useful),
    ItemName.eddie:             ItemData(STARTING_ID + 0x002F, ItemClassification.useful),
    ItemName.rush_search:       ItemData(STARTING_ID + 0x0030, ItemClassification.progression | ItemClassification.useful)
}

forte_upgrades_table = {
    ItemName.horizontal_slider: ItemData(STARTING_ID + 0x0031, ItemClassification.useful),
    ItemName.super_booster:     ItemData(STARTING_ID + 0x0032, ItemClassification.useful),
    ItemName.super_shot:        ItemData(STARTING_ID + 0x0033, ItemClassification.progression | ItemClassification.useful),
    ItemName.hyper_shot:        ItemData(STARTING_ID + 0x0034, ItemClassification.useful),
    ItemName.treble_boost:      ItemData(STARTING_ID + 0x0035, ItemClassification.progression | ItemClassification.useful),
}

events_table = {
    ItemName.stage_clears:      ItemData(STARTING_ID + 0x0037, ItemClassification.progression_skip_balancing),
    ItemName.crystal:           ItemData(STARTING_ID + 0x0038, ItemClassification.progression_skip_balancing),
    ItemName.victory:           ItemData(STARTING_ID + 0x0039, ItemClassification.progression_skip_balancing)
}

item_table = {
    **character_table,
    **access_codes_table,
    **weapons_table,
    **abilities_table,
    **special_item_table,
    **common_item_table,
    **both_upgrades_table,
    **rockman_upgrades_table,
    **forte_upgrades_table,
    **events_table
}

lookup_id_to_name: typing.Dict[int, str] = {data.code: item_name for item_name, data in item_table.items() if data.code}

def create_all_items(self) -> str:
    itempool = []

    # Starting Character(s)
    if self.options.starting_character.value == self.options.StartingCharacter.option_rockman:
        self.multiworld.push_precollected(self.create_item(ItemName.rockman))
        itempool += [self.create_item(ItemName.forte)]
    elif self.options.starting_character.value == self.options.StartingCharacter.option_forte:
        self.multiworld.push_precollected(self.create_item(ItemName.forte))
        itempool += [self.create_item(ItemName.rockman)]
    else:
        self.multiworld.push_precollected(self.create_item(ItemName.rockman))
        self.multiworld.push_precollected(self.create_item(ItemName.forte))

    # Starting Access Codes
    if self.options.starting_access_codes == self.options.StartingAccessCodes.option_vanilla:
        starting_access_codes = random.sample(access_codes_table, k=3)
    else:
        starting_access_codes = random.sample(access_codes_table, k=1)

    for access_code in access_codes_table:
        if access_code not in starting_access_codes:
            itempool.append(self.create_item(access_code))
        else:
            self.multiworld.push_precollected(self.create_item(access_code))