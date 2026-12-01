# from collections.abc import Mapping
# from typing import Any

from worlds.AutoWorld import World

from . import items, locations, regions, rules#, web_world
from . import names as ItemName
from . import names as LocationName
from . import options as rockmanforte_options  # rename due to a name conflict with World.options


class RockmanForteWorld(World):
    """
    Rockman & Forte is peak gaming experience
    """

    # The docstring should contain a description of the game, to be displayed on the WebHost.
    game = "Rockman & Forte"

    # The WebWorld is a definition class that governs how this world will be displayed on the website.
    #web = web_world.RockmanForteWebWorld()

    options_dataclass = rockmanforte_options.RockmanForteOptions
    options: rockmanforte_options.RockmanForteOptions

    location_name_to_id = locations.location_table
    item_name_to_id = items.item_table
    origin_region_name = "Stage Select"

    def create_all_items(self) -> str:
        itempool = []

        # Starting Character(s)
        if self.options.starting_character.value == self.options.starting_character.option_rockman:
            self.multiworld.push_precollected(self.create_item(ItemName.rockman))
            itempool += [self.create_item(ItemName.forte)]
        elif self.options.starting_character.value == self.options.starting_character.option_forte:
            self.multiworld.push_precollected(self.create_item(ItemName.forte))
            itempool += [self.create_item(ItemName.rockman)]
        else:
            self.multiworld.push_precollected(self.create_item(ItemName.rockman))
            self.multiworld.push_precollected(self.create_item(ItemName.forte))

        # Starting Access Codes
        if self.options.starting_access_codes == self.options.starting_access_codes.option_vanilla:
            starting_access_codes = self.random.sample(items.access_codes_table, k=3)
        else:
            starting_access_codes = self.random.sample(items.access_codes_table, k=1)

        for access_code in items.access_codes_table:
            if access_code not in starting_access_codes:
                itempool.append(self.create_item(access_code))
            else:
                self.multiworld.push_precollected(self.create_item(access_code))

        # Ability Shuffle
        for ability in items.abilities_table:
            if ability in self.options.ability_shuffle:
                itempool.append(self.create_item(ability))
            else:
                self.multiworld.push_precollected(self.create_item(ability))

        # Special Items
        itempool += [self.create_item(ItemName.cd) for _ in range(100)]
        itempool += [self.create_item(ItemName.big_bolt) for _ in range(8)]

        # Other Items
        for upgrade in items.both_upgrades_table:
            itempool.append(self.create_item(upgrade))
        for upgrade in items.rockman_upgrades_table:
            itempool.append(self.create_item(upgrade))
        for upgrade in items.forte_upgrades_table:
            itempool.append(self.create_item(upgrade))

        number_of_items = len(itempool)
        number_of_unfilled_locations = len(self.multiworld.get_unfilled_locations(self.player))
        needed_number_of_filler_items = number_of_unfilled_locations - number_of_items

        itempool += [self.create_filler() for _ in range(needed_number_of_filler_items)]
        self.multiworld.itempool += itempool

        # Event Items
        stage_clears = {
            LocationName.cold_man_clear,
            LocationName.astro_man_clear,
            LocationName.ground_man_clear,
            LocationName.burner_man_clear,
            LocationName.pirate_man_clear,
            LocationName.dynamo_man_clear,
            LocationName.tengu_man_clear,
            LocationName.magic_man_clear
        }

        crystals = {
            LocationName.crystal_ice_wall,
            LocationName.crystal_copy_vision,
            LocationName.crystal_spread_drill,
            LocationName.crystal_wave_burner,
            LocationName.crystal_remote_mine,
            LocationName.crystal_lightning_bolt,
            LocationName.crystal_tengu_blade,
            LocationName.crystal_magic_card
        }

        for stage_name in stage_clears:
            self.multiworld.get_location(stage_name, self.player).place_locked_item(self.create_item(ItemName.stage_clear))
        for crystal_location in crystals:
            self.multiworld.get_location(crystal_location, self.player).place_locked_item(self.create_item(ItemName.crystal))

        self.multiworld.get_location(LocationName.king_1, self.player).place_locked_item(self.create_item(ItemName.king1_clear))
        self.multiworld.get_location(LocationName.king_2, self.player).place_locked_item(self.create_item(ItemName.king2_clear))
"""
    # Our world class must have certain functions ("steps") that get called during generation.
    # The main ones are: create_regions, set_rules, create_items.
    # For better structure and readability, we put each of these in their own file.
    def create_regions(self) -> None:
        regions.create_and_connect_regions(self)
        locations.create_all_locations(self)

    def set_rules(self) -> None:
        rules.set_all_rules(self)

    def create_items(self) -> None:
        items.create_all_items(self)

    # Our world class must also have a create_item function that can create any one of our items by name at any time.
    # We also put this in a different file, the same one that create_items is in.
    def create_item(self, name: str) -> items.RockmanForteItem:
        itempool = []

        if self.options.starting_character == rockmanforte_options.StartingCharacter.option_rockman:
            self.multiworld.push_precollected(self.create_item(ItemName.rockman))
            itempool += [self.create_item(ItemName.forte)]
        elif self.options.starting_character == rockmanforte_options.StartingCharacter.option_forte:
            self.multiworld.push_precollected(self.create_item(ItemName.forte))
            itempool += [self.create_item(ItemName.rockman)]
        else:
            self.multiworld.push_precollected(self.create_item(ItemName.rockman))
            self.multiworld.push_precollected(self.create_item(ItemName.forte))

        return items.create_item_with_correct_classification(self, name)

    # For features such as item links and panic-method start inventory, AP may ask your world to create extra filler.
    # The way it does this is by calling get_filler_item_name.
    # For this purpose, your world *must* have at least one infinitely repeatable item (usually filler).
    # You must override this function and return this infinitely repeatable item's name.
    # In our case, we defined a function called get_random_filler_item_name for this purpose in our items.py.
    def get_filler_item_name(self) -> str:
        return items.get_random_filler_item_name(self)

    # There may be data that the game client will need to modify the behavior of the game.
    # This is what slot_data exists for. Upon every client connection, the slot's slot_data is sent to the client.
    # slot_data is just a dictionary using basic types, that will be converted to json when sent to the client.
    def fill_slot_data(self) -> Mapping[str, Any]:
        # If you need access to the player's chosen options on the client side, there is a helper for that.
        return self.options.as_dict(
            "hard_mode", "hammer", "extra_starting_chest", "confetti_explosiveness", "player_sprite"
        )
"""