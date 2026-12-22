import json, glob, os, datetime

names = {p["uuid"]: p["name"] for p in json.load(open("usercache.json"))}
players = []
for path in glob.glob("stats/*.json"):
    uuid = os.path.basename(path)[:-5]
    stats = json.load(open(path)).get("stats", {})
    custom = stats.get("minecraft:custom", {})
    players.append({
        "name": names.get(uuid, uuid[:8]),
        "playtime": custom.get("minecraft:play_time", 0) / 72000,
        "deaths": custom.get("minecraft:deaths", 0),
        "playerKills": custom.get("minecraft:player_kills", 0),
        "blocksMined": sum(stats.get("minecraft:mined", {}).values()),
    })

now = datetime.datetime.now(datetime.timezone.utc).isoformat()
json.dump({"updated": now, "players": players}, open("stats.json", "w"))
print("Players:", len(players))
