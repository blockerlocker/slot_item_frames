import os, sys, urllib.request, re
from pathlib import Path

os.chdir(Path(__file__).resolve().parent.parent)
sys.path.append(str(Path.cwd()))

if not Path(Path(__file__).resolve().parent).name == "assets":
    print(f"!-This module must be stored within the 'assets' folder of your pack to generate correctly!")
    input("Press Enter to exit program...")
    sys.exit()

if not Path("blpack.py").is_file():
    with open("blpack.py", "w", encoding="utf-8") as blpack_main:
        blpack_main.write(urllib.request.urlopen("https://raw.githubusercontent.com/blockerlocker/blpack/main/blpack.py").read().decode('utf-8'))

import blpack

MCVERSION = blpack.import_config_version()

TEMP_DIR = "blpack_temp"

blpack.remove_paths("assets/minecraft/items")

blpack.unpack_client(MCVERSION,TEMP_DIR,"assets/minecraft/items")

block_transform = {
    "left_rotation": [
        0,
        0,
        0,
        1
    ],
    "right_rotation": [
        -0.23911762,
        0.36964381,
        -0.09904576,
        0.8923991
    ],
    "scale": [
        2.25,
        2.25,
        0.001
    ],
    "translation": [
        -1.0925,
        -0.475,
        0.5
    ]
}

for item_def in Path(f"{TEMP_DIR}/assets/minecraft/items").iterdir():
    item_json = blpack.read_json(item_def)

    if "model" in item_json\
        and "model" in item_json["model"]\
        and isinstance(item_json["model"]["model"],str)\
        and item_json["model"]["model"].startswith("minecraft:block"):

        transformed_model = item_json["model"].copy()
        transformed_model["transformation"] = block_transform
        
        new_item_json = {
            "model": {
                "type": "minecraft:select",
                "property": "minecraft:display_context",
                "cases": [
                    {
                        "when": "fixed",
                        "model": transformed_model
                    }
                ],
                "fallback": item_json["model"]
            }
        }

        blpack.json_to_file(new_item_json,"assets/minecraft/items",item_def.stem)

blpack.remove_paths(TEMP_DIR)