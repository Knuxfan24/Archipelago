from __future__ import annotations
from typing import TYPE_CHECKING
from BaseClasses import Item, ItemClassification
if TYPE_CHECKING:
    from .world import NNTWorld
import math

# Create our item table, organised by:
# - Abilities
# - Areas
# - Key Items
ITEM_NAME_TO_ID = {
    "Levers": 1,
    "Possession": 2,
    "Grenades": 3,
    "Rocks": 4,
    "UXB Defusion": 5,
    "Lifts": 6,
    "Spirit Rings": 7,
    "Meat": 8,
    "Shrykull": 9,
    "Paramonian Trial 1 Bell Song": 10,
    "Paramonian Trial 2 Bell Song": 11,
    "Paramonian Trial 3 Bell Song": 12,
    "Paramonian Trial 4 Bell Song": 13,
    "Paramonian Trial 5 Bell Song": 14,
    "Paramonian Trial 6 Bell Song": 15,
    "Scrabanian Trial 1 Bell Song": 16,
    "Scrabanian Trial 2 Bell Song": 17,
    "Scrabanian Trial 3 Bell Song": 18,
    "Scrabanian Trial 4 Bell Song": 19,
    "Scrabanian Trial 5 Bell Song": 20,
    "Scrabanian Trial 6 Bell Song": 21,
    "Scrabanian Trial 7 Bell Song": 22,
    "Scrabanian Trial 8 Bell Song": 23,
    "Monsaic Lines Bell Song": 24,
    "Rupture Farms": 101,
    "Stockyards": 102,
    "Paramonia": 103,
    "Scrabania": 104,
    "Zulag 1": 105,
    "Zulag 2": 106,
    "Zulag 3": 107,
    "Zulag 4": 108,
    "Monsaic Lines": 109, # Only used if Extra Area Clear Checks are on. 
    "Rescued Mudokon": 201, # Progression item for a normal run.
    "Mudokon Pop": 202, # Progression item for a genocide run.
    "Empty Soulstorm Brew Bottle": 203,
    "Expired Meech Munchie": 204,
    "Train Manual": 205,
    "Rotten Gabbit Egg": 206,
    "Can of Aqua Bounce": 207,
    "Half Eaten Scrab Cake": 208,
    "Unbaked Paramite Pie": 209,
    "Shock Trap": 301,
    "Trip Trap": 302,
    "lol brawl reference": 303,
    "QuikSave Trap": 304,
    "Drop Trap": 305,
    "DVD Screensaver Trap": 306,
    "Scott The Woz Trap": 307,
    "Orthographic Trap": 308,
}

# Set the item classifications.
DEFAULT_ITEM_CLASSIFICATIONS = {
    "Levers": ItemClassification.progression,
    "Possession": ItemClassification.progression,
    "Grenades": ItemClassification.progression,
    "Rocks": ItemClassification.progression,
    "UXB Defusion": ItemClassification.progression,
    "Lifts": ItemClassification.progression,
    "Spirit Rings": ItemClassification.progression,
    "Meat": ItemClassification.progression,
    "Shrykull": ItemClassification.progression,
    "Paramonian Trial 1 Bell Song": ItemClassification.progression,
    "Paramonian Trial 2 Bell Song": ItemClassification.progression,
    "Paramonian Trial 3 Bell Song": ItemClassification.progression,
    "Paramonian Trial 4 Bell Song": ItemClassification.progression,
    "Paramonian Trial 5 Bell Song": ItemClassification.progression,
    "Paramonian Trial 6 Bell Song": ItemClassification.progression,
    "Scrabanian Trial 1 Bell Song": ItemClassification.progression,
    "Scrabanian Trial 2 Bell Song": ItemClassification.progression,
    "Scrabanian Trial 3 Bell Song": ItemClassification.progression,
    "Scrabanian Trial 4 Bell Song": ItemClassification.progression,
    "Scrabanian Trial 5 Bell Song": ItemClassification.progression,
    "Scrabanian Trial 6 Bell Song": ItemClassification.progression,
    "Scrabanian Trial 7 Bell Song": ItemClassification.progression,
    "Scrabanian Trial 8 Bell Song": ItemClassification.progression,
    "Monsaic Lines Bell Song": ItemClassification.progression,
    "Rupture Farms": ItemClassification.progression,
    "Stockyards": ItemClassification.progression,
    "Paramonia": ItemClassification.progression,
    "Scrabania": ItemClassification.progression,
    "Zulag 1": ItemClassification.progression,
    "Zulag 2": ItemClassification.progression,
    "Zulag 3": ItemClassification.progression,
    "Zulag 4": ItemClassification.progression,
    "Monsaic Lines": ItemClassification.progression,
    "Rescued Mudokon": ItemClassification.progression_skip_balancing | ItemClassification.filler,
    "Mudokon Pop": ItemClassification.progression_skip_balancing | ItemClassification.filler,
    "Empty Soulstorm Brew Bottle": ItemClassification.filler,
    "Expired Meech Munchie": ItemClassification.filler,
    "Train Manual": ItemClassification.filler,
    "Rotten Gabbit Egg": ItemClassification.filler,
    "Can of Aqua Bounce": ItemClassification.filler,
    "Half Eaten Scrab Cake": ItemClassification.filler,
    "Unbaked Paramite Pie": ItemClassification.filler,
    "Shock Trap": ItemClassification.trap,
    "Trip Trap": ItemClassification.trap,
    "lol brawl reference": ItemClassification.trap,
    "QuikSave Trap": ItemClassification.trap,
    "Drop Trap": ItemClassification.trap,
    "DVD Screensaver Trap": ItemClassification.trap,
    "Scott The Woz Trap": ItemClassification.trap,
    "Orthographic Trap": ItemClassification.trap,
}

filler_items = []
trap_items = []

class NNTItem(Item):
    game = "New 'n' Tasty"

def get_random_filler_item_name(world: NNTWorld) -> str:
    if world.random.randint(0, 99) < 75:
        if (world.options.genocide == 0): return "Rescued Mudokon"
        else: return "Mudokon Pop"
        
    return world.random.choice(filler_items)

def create_item_with_correct_classification(world: NNTWorld, name: str) -> NNTItem:
    classification = DEFAULT_ITEM_CLASSIFICATIONS[name]
    return NNTItem(name, classification, ITEM_NAME_TO_ID[name], world.player)

def get_filler(world: NNTWorld) -> None:
    if (world.options.joke_filler == 1):
        filler_items.append("Empty Soulstorm Brew Bottle")
        filler_items.append("Expired Meech Munchie")
        filler_items.append("Train Manual")
        filler_items.append("Rotten Gabbit Egg")
        filler_items.append("Can of Aqua Bounce")
        filler_items.append("Half Eaten Scrab Cake")
        filler_items.append("Unbaked Paramite Pie")
        print(len(filler_items))

def get_traps(world: NNTWorld) -> None:
    # Loop through each trap and its weight value in the weights dictionary.
    for key, value in world.options.trap_weights.items():
        # Skip this trap entirely if its weight is set to none.
        if (value == "none"): continue
        
        # Check that the weight value is valid and that this trap actually exists.
        if (value not in world.options.trap_weights.valid_values): raise Exception(f"Got invalid weight \"{value}\" for trap \"{key}\"!\nValid options are \"none\", \"low\", \"medium\" or \"high\".")
        if (key not in world.item_names): raise Exception(f"Trap weight called for non-existant trap \"{key}\"!")
        
        # Determine how many copies of this trap need to be added to the pool.
        trap_count = 1
        if (value == "medium"): trap_count = 2
        if (value == "high"): trap_count = 3
        
        # Append the right amount of this trap to the pool.
        for _ in range(trap_count): trap_items.append(key)
    

def create_all_items(world: NNTWorld) -> None:
    # Create the item pool.
    itempool: list[Item] = []
    
    # Set up lists of the abilities and areas.
    abilities = ["Levers", "Possession", "Grenades", "Rocks", "UXB Defusion", "Lifts", "Spirit Rings", "Meat", "Shrykull"]
    area_access = ["Rupture Farms", "Stockyards", "Paramonia", "Scrabania", "Zulag 1", "Zulag 2", "Zulag 3", "Zulag 4"]
        
    # Select a starting area, add it to our precollected and remove it from the list.
    starting_area = world.random.choice(area_access)
    world.push_precollected(world.create_item(starting_area))
    area_access.remove(starting_area)
    
    # Determine and handled abilities that need to be given depending on the starting area.
    match starting_area:
        case "Rupture Farms":
            world.push_precollected(world.create_item("Levers"))
            abilities.remove("Levers")
            choice = world.random.choice(["Possession", "Grenades", "Lifts"])
            world.push_precollected(world.create_item(choice))
            abilities.remove(choice)
            
        case "Paramonia" | "Zulag 3":
            world.push_precollected(world.create_item("Possession"))
            world.push_precollected(world.create_item("Lifts"))
            world.push_precollected(world.create_item("Levers"))
            abilities.remove("Possession")
            abilities.remove("Lifts")
            abilities.remove("Levers")
            
        case "Scrabania":
            world.push_precollected(world.create_item("Possession"))
            world.push_precollected(world.create_item("UXB Defusion"))
            abilities.remove("Possession")
            abilities.remove("UXB Defusion")
            
        case "Zulag 2":
            world.push_precollected(world.create_item("Possession"))
            world.push_precollected(world.create_item("Lifts"))
            abilities.remove("Possession")
            abilities.remove("Lifts")
            
        case "Zulag 4":
            choice = world.random.choice(["Levers", "Possession"])
            world.push_precollected(world.create_item(choice))
            abilities.remove(choice)
            
    # Add the area and ability items to the item pool.
    for area_item in area_access: itempool.append(world.create_item(area_item))
    for ability_item in abilities: itempool.append(world.create_item(ability_item))
            
    # If we're using the Extra Area Clears option, then add the item for the Monsaic Lines too.
    if (world.options.extra_area_clears == 1 and world.options.area_clears == 1): itempool.append(world.create_item("Monsaic Lines"))
            
    # Add the Bell Songs if we're using that option.
    if (world.options.bell_song_items):
        itempool.append(world.create_item("Paramonian Trial 1 Bell Song"))
        itempool.append(world.create_item("Paramonian Trial 2 Bell Song"))
        itempool.append(world.create_item("Paramonian Trial 3 Bell Song"))
        itempool.append(world.create_item("Paramonian Trial 4 Bell Song"))
        itempool.append(world.create_item("Paramonian Trial 5 Bell Song"))
        itempool.append(world.create_item("Paramonian Trial 6 Bell Song"))
        itempool.append(world.create_item("Scrabanian Trial 1 Bell Song"))
        itempool.append(world.create_item("Scrabanian Trial 2 Bell Song"))
        itempool.append(world.create_item("Scrabanian Trial 3 Bell Song"))
        itempool.append(world.create_item("Scrabanian Trial 4 Bell Song"))
        itempool.append(world.create_item("Scrabanian Trial 5 Bell Song"))
        itempool.append(world.create_item("Scrabanian Trial 6 Bell Song"))
        itempool.append(world.create_item("Scrabanian Trial 7 Bell Song"))
        itempool.append(world.create_item("Scrabanian Trial 8 Bell Song"))
        if (world.options.extra_area_clears == 1 and world.options.area_clears == 1): itempool.append(world.create_item("Monsaic Lines Bell Song"))
            
    # Determine how many remaining locations we have.
    needed_number_of_filler_items = len(world.multiworld.get_unfilled_locations(world.player)) - len(itempool)

    # Calculate how many Mudokons are needed based on our YAML and how much filler will be needed to fill the remaining slots.
    world.required_muds = math.ceil((world.options.muds_required * needed_number_of_filler_items) / 100.0)
    actual_filler = needed_number_of_filler_items - world.required_muds

    # Add the required Mudokons to the item pool.
    if (world.options.genocide == 0): itempool += [world.create_item("Rescued Mudokon") for _ in range(world.required_muds)]
    else: itempool += [world.create_item("Mudokon Pop") for _ in range(world.required_muds)]
        
    for _ in range(actual_filler):
        if world.random.randint(0, 99) < world.options.filler_traps and len(trap_items) > 0:
            trapItem = world.random.choice(trap_items)
            
            # Roll a 1 in 10000 chance to swap this trap out for the "lol brawl reference one"
            if (world.random.randint(0, 9999) == 0):
                trapItem = "lol brawl reference"
                input("Hit the chance for the brawl joke.") # thing to tell me that we've hit that chance, remove this when an actual ap build happens.
            
            itempool.append(world.create_item(trapItem))
        else:
            if (world.options.genocide == 0): itempool.append(world.create_item(world.get_filler_item_name()))
            else: itempool.append(world.create_item(world.get_filler_item_name()))

    # Add our pool to the multiworld's.
    world.multiworld.itempool += itempool
