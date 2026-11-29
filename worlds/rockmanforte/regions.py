from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Entrance, Region

if TYPE_CHECKING:
    from .world import RockmanForteWorld

def create_and_connect_regions(world: RockmanForteWorld) -> None:
    create_all_regions(world)
    connect_regions(world)

def create_all_regions(world: RockmanForteWorld) -> None:
    StageSelect = Region("Stage Select", world.player, world.multiworld)
    RobotMuseum = Region("Robot Museum", world.player, world.multiworld)
    ColdMan = Region("Cold Man", world.player, world.multiworld)
    AstroMan = Region("Astro Man", world.player, world.multiworld)
    GroundMan = Region("Ground Man", world.player, world.multiworld)
    BurnerMan = Region("Burner Man", world.player, world.multiworld)
    PirateMan = Region("Pirate Man", world.player, world.multiworld)
    DynamoMan = Region("Dynamo Man", world.player, world.multiworld)
    TenguMan = Region("Tengu Man", world.player, world.multiworld)
    MagicMan = Region("Magic Man", world.player, world.multiworld)
    CrystalGate = Region("Crystal Gate", world.player, world.multiworld)
    AutoShopW1 = Region("Auto's Shop Wave 1", world.player, world.multiworld)
    AutoShopW2 = Region("Auto's Shop Wave 2", world.player, world.multiworld)
    AutoShopW3 = Region("Auto's Shop Wave 3", world.player, world.multiworld)
    King1 = Region("King 1", world.player, world.multiworld)
    King2 = Region("King 2", world.player, world.multiworld)
    Wily = Region("Wily", world.player, world.multiworld)

    regions = [StageSelect,
               RobotMuseum,
               ColdMan, AstroMan, GroundMan, 
               BurnerMan, PirateMan, DynamoMan, TenguMan, MagicMan, 
               CrystalGate, AutoShopW1, AutoShopW2, AutoShopW3,
               King1, King2, Wily]
    world.multiworld.regions += regions



def connect_regions(world: RockmanForteWorld) -> None:
    StageSelect = world.get_region("Stage Select")
    RobotMuseum = world.get_region("Robot Museum")
    ColdMan = world.get_region("Cold Man")
    AstroMan = world.get_region("Astro Man")
    GroundMan = world.get_region("Ground Man")
    BurnerMan = world.get_region("Burner Man")
    PirateMan = world.get_region("Pirate Man")
    DynamoMan = world.get_region("Dynamo Man")
    TenguMan = world.get_region("Tengu Man")
    MagicMan = world.get_region("Magic Man")
    CrystalGate = world.get_region("Crystal Gate")
    AutoShopW1 = world.get_region("Auto's Shop Wave 1")
    AutoShopW2 = world.get_region("Auto's Shop Wave 2")
    AutoShopW3 = world.get_region("Auto's Shop Wave 3")
    King1 = world.get_region("King 1")
    King2 = world.get_region("King 2")
    Wily = world.get_region("Wily")

    StageSelect.connect(RobotMuseum)
    StageSelect.connect(ColdMan)
    StageSelect.connect(AstroMan)
    StageSelect.connect(GroundMan)
    StageSelect.connect(BurnerMan)
    StageSelect.connect(PirateMan)
    StageSelect.connect(DynamoMan)
    StageSelect.connect(TenguMan)
    StageSelect.connect(MagicMan)
    StageSelect.connect(CrystalGate)
    StageSelect.connect(AutoShopW1)
    StageSelect.connect(AutoShopW2)
    StageSelect.connect(AutoShopW3)
    StageSelect.connect(King1)
    King1.connect(King2)
    King2.connect(Wily)

'''
    # Okay, now we can get connecting. For this, we need to create Entrances.
    # Entrances are inherently one-way, but crucially, AP assumes you can always return to the origin region.
    # One way to create an Entrance is by calling the Entrance constructor.
    overworld_to_bottom_right_room = Entrance(world.player, "Overworld to Bottom Right Room", parent=overworld)
    overworld.exits.append(overworld_to_bottom_right_room)

    # You can then connect the Entrance to the target region.
    overworld_to_bottom_right_room.connect(bottom_right_room)

    # An even easier way is to use the region.connect helper.
    world.connect(right_room, "Overworld to Right Room")
    right_room.connect(final_boss_room, "Right Room to Final Boss Room")

    # The region.connect helper even allows adding a rule immediately.
    # We'll talk more about rule creation in the set_all_rules() function in rules.py.
    overworld.connect(top_left_room, "Overworld to Top Left Room", lambda state: state.has("Key", world.player))

    # Some Entrances may only exist if the player enables certain options.
    # In our case, the Hammer locks the top middle chest in its own room if the hammer option is enabled.
    # In this case, we previously created an extra "Top Middle Room" region that we now need to connect to Overworld.
    if world.options.hammer:
        top_middle_room = world.get_region("Top Middle Room")
        overworld.connect(top_middle_room, "Overworld to Top Middle Room")
 '''