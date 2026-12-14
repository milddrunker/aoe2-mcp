NAME = "aoe2-mcp"
DESCRIPTION = "Age of Empires II: Definitive Edition. DE default bindings. Select a villager before build commands, a town center before queue_villager. Place a building with a separate left click."
EXES = {"AoE2DE_s.exe"}
COMMANDS = {
    "town_center": ("h",),
    "idle_villager": (".",),
    "all_idle_villagers": ("shift+.",),
    "queue_villager": ("q",),
    "town_center_train": ("h", "q"),
    "research_loom": ("a",),
    "advance_age": ("z",),
    "build_house": ("q", "q"),
    "build_mill": ("q", "w"),
    "build_mining_camp": ("q", "e"),
    "build_lumber_camp": ("q", "r"),
    "build_farm": ("q", "a"),
    "build_market": ("q", "d"),
    "build_town_center": ("q", "z"),
    "idle_military": (",",),
    "barracks": ("ctrl+b",),
    "select_all_idle_military": ("shift+,",),
    "tech_tree": ("f5",),
    "toggle_pause": ("f3",),
    "back": ("esc",),
    **{f"select_group_{i}": (str(i),) for i in range(1, 10)},
    **{f"assign_group_{i}": (f"ctrl+{i}",) for i in range(1, 10)},
}


def options(parser):
    parser.add_argument(
        "--solo-ally",
        action="store_true",
        help="Enable fixed EcoPartner taunts in a local solo match with no other humans",
    )


def configure(args):
    commands = COMMANDS.copy()
    if args.solo_ally:
        # Only these numeric signals, never arbitrary chat text.
        for mode, key in {"balanced": "1", "food": "3", "wood": "4", "gold": "5", "stone": "6"}.items():
            commands["ally_" + mode] = ("enter", key, "enter")
    return commands, None, None
