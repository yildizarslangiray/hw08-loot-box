#ai:no
import json
from datetime import datetime
import loot_box

try:
    with open("save.json", "r") as f:
        save = json.load(f)
except FileNotFoundError:
    save = {"gold": 0, "bag": [], "last_oppened": ""}

gold, item = loot_box.open_box()

save["gold"] += gold
save["bag"].append(item)
save["last_opened"] = datetime.now().strftime("%Y-%m-%d %H:%M")

with open("save.json", "w") as f:
    json.dump(save, f, indent=4)

print(save["gold"])
print(save["bag"])
print(save["last_opened"])