import sqlite3, os
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

app = FastAPI()

# /tmp is writable on Vercel; use LOCALAPPDATA locally
if os.environ.get("VERCEL"):
    DB_PATH = "/tmp/world.db"
else:
    DB_PATH = os.path.join(os.environ.get("LOCALAPPDATA", os.path.expanduser("~")), "sql_quest", "world.db")
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("DROP TABLE IF EXISTS items")
    c.execute("""CREATE TABLE items(
        id INTEGER PRIMARY KEY, name TEXT, type TEXT, power_level INTEGER, rarity TEXT)""")
    c.executemany("INSERT INTO items VALUES(?,?,?,?,?)", [
        (1,'Iron Sword','Weapon',10,'Common'),
        (2,'Health Potion','Consumable',0,'Common'),
        (3,'Dragon Shield','Armor',50,'Rare'),
        (4,'Staff of Fire','Weapon',45,'Rare'),
        (5,'Cloak of Invisibility','Armor',5,'Legendary'),
        (6,'Rusty Dagger','Weapon',3,'Common'),
        (7,'Elixir of Giants','Consumable',0,'Rare'),
        (8,'Plate of the Gods','Armor',90,'Legendary'),
        (9,'Shadow Bow','Weapon',35,'Rare'),
        (10,'Poison Vial','Consumable',0,'Common'),
        (11,'Thunder Hammer','Weapon',70,'Legendary'),
        (12,'Ring of Warding','Armor',15,'Common'),
    ])
    conn.commit(); conn.close()

init_db()

CHAPTERS = {1:"The Awakening", 2:"The Hunt", 3:"The Order", 4:"The Count"}

MISSIONS = [
  # ── Ch1 ──────────────────────────────────────────────────────────────────
  {"id":0,"ch":1,"boss":False,"title":"Waking the Armory",
   "icon":"visored-helm","color":"#7c2d12","glow":"#f97316",
   "story":"You find the terminal hidden in the ruins of the Grand Library. Cobwebs hang from the shelves. A cursor blinks. The crumbling manual at your feet opens to page one: SELECT.",
   "task":"SELECT all columns from the 'items' table.",
   "lesson":"""<p>Every SQL query needs two things:</p>
<pre class="lc">SELECT &lt;columns&gt;\nFROM &lt;table&gt;</pre>
<ul><li><b>SELECT</b> — which columns to return.</li><li><b>FROM</b> — which table to read.</li></ul>
<p>Use <code>*</code> as shorthand for <b>every column</b>.</p>
<p class="tip">SQL keywords aren't case-sensitive, but CAPS is convention.</p>""",
   "hints":["The symbol for 'all columns' is <code>*</code>.","The table is called <code>items</code>.","Answer: <code>SELECT * FROM items</code>"],
   "start":"SELECT  FROM items","sol":"SELECT * FROM items","xp":50},

  {"id":1,"ch":1,"boss":False,"title":"The Naming Ritual",
   "icon":"scroll-quill","color":"#713f12","glow":"#f59e0b",
   "story":"The full inventory floods the screen — overwhelming. Your mentor's voice echoes: 'A true wizard asks only for what they need. Name your columns.'",
   "task":"SELECT only the 'name' and 'type' columns from items.",
   "lesson":"""<p>Instead of <code>*</code>, list specific columns separated by commas:</p>
<pre class="lc">SELECT name, type FROM items</pre>
<p>Only those columns appear — nothing extra.</p>
<p class="tip">Column order in your SELECT controls the order in the output.</p>""",
   "hints":["List column names after SELECT, separated by commas.","You need <code>name</code> and <code>type</code>.","Answer: <code>SELECT name, type FROM items</code>"],
   "start":"SELECT  FROM items","sol":"SELECT name, type FROM items","xp":75},

  {"id":2,"ch":1,"boss":False,"title":"Weapon Seekers",
   "icon":"broadsword","color":"#7f1d1d","glow":"#ef4444",
   "story":"Word arrives from the northern scouts: the Shadow Gatekeeper has sealed the pass. The war council needs only weapons — not potions, not armor. Only weapons.",
   "task":"SELECT all columns for items where type = 'Weapon'.",
   "lesson":"""<p>Add <code>WHERE</code> to filter which rows come back:</p>
<pre class="lc">SELECT * FROM items WHERE type = 'Weapon'</pre>
<p>Only rows where the condition is true are returned.</p>
<p class="tip">Text values need single quotes: <code>'Weapon'</code>. Numbers don't.</p>""",
   "hints":["Add <code>WHERE</code> after the table name.","Text needs single quotes: <code>type = 'Weapon'</code>.","Answer: <code>SELECT * FROM items WHERE type = 'Weapon'</code>"],
   "start":"SELECT * FROM items WHERE ","sol":"SELECT * FROM items WHERE type = 'Weapon'","xp":100},

  {"id":3,"ch":1,"boss":True,"title":"The Blind Archivist",
   "boss_sub":"Guardian of the First Gate",
   "icon":"crowned-skull","color":"#2e1065","glow":"#a855f7",
   "story":"The corridor ends at a vault door. Beside it stands the Blind Archivist — a towering figure, eye sockets filled with swirling data. 'To pass,' it whispers, 'show me the name and power level of every weapon. Nothing more. Nothing less.'",
   "task":"SELECT the 'name' and 'power_level' of all items where type is 'Weapon'.",
   "hints":["Name two specific columns — not <code>*</code>.","Filter with <code>WHERE type = 'Weapon'</code>.","Answer: <code>SELECT name, power_level FROM items WHERE type = 'Weapon'</code>"],
   "start":"SELECT  FROM items WHERE ","sol":"SELECT name, power_level FROM items WHERE type = 'Weapon'","xp":200,"hp":3},

  # ── Ch2 ──────────────────────────────────────────────────────────────────
  {"id":4,"ch":2,"boss":False,"title":"The Power Threshold",
   "icon":"thunder-skull","color":"#1e3a8a","glow":"#60a5fa",
   "story":"Beyond the gate the terrain turns dark. The Gatekeeper feeds on weakness — only items with power above 20 are worth bringing.",
   "task":"SELECT all columns for items where power_level is greater than 20.",
   "lesson":"""<p>WHERE works with numbers using comparison operators:</p>
<pre class="lc">SELECT * FROM items WHERE power_level &gt; 20</pre>
<ul><li><code>&gt;</code> greater than / <code>&lt;</code> less than</li>
<li><code>&gt;=</code> at least / <code>&lt;=</code> at most</li>
<li><code>!=</code> not equal to</li></ul>
<p class="tip">No quotes around numbers: <code>power_level &gt; 20</code>, not <code>'20'</code>.</p>""",
   "hints":["Use <code>power_level &gt; 20</code> in WHERE.","No quotes around numbers.","Answer: <code>SELECT * FROM items WHERE power_level &gt; 20</code>"],
   "start":"SELECT * FROM items WHERE ","sol":"SELECT * FROM items WHERE power_level > 20","xp":100},

  {"id":5,"ch":2,"boss":False,"title":"Legends Among Us",
   "icon":"sparkles","color":"#78350f","glow":"#fbbf24",
   "story":"The elder scout grabs your arm: 'Only the legendary items can survive the northern pass. Find them — fast.'",
   "task":"SELECT all columns for items where rarity = 'Legendary'.",
   "lesson":"""<p>WHERE can filter on any column, not just type:</p>
<pre class="lc">SELECT * FROM items WHERE rarity = 'Legendary'</pre>
<p class="tip">Case-sensitive: <code>'Legendary'</code> works. <code>'legendary'</code> won't match.</p>""",
   "hints":["Filter on the <code>rarity</code> column.","Value is <code>'Legendary'</code> — capital L, single quotes.","Answer: <code>SELECT * FROM items WHERE rarity = 'Legendary'</code>"],
   "start":"SELECT * FROM items WHERE ","sol":"SELECT * FROM items WHERE rarity = 'Legendary'","xp":100},

  {"id":6,"ch":2,"boss":False,"title":"The Twin Seals",
   "icon":"checked-shield","color":"#134e4a","glow":"#2dd4bf",
   "story":"The ancient forge will only retemper an item if it meets TWO conditions simultaneously — weapon, and rare. Both. This is the power of AND.",
   "task":"SELECT all columns for items where type is 'Weapon' AND rarity is 'Rare'.",
   "lesson":"""<p>Combine conditions with <code>AND</code> — both must be true:</p>
<pre class="lc">SELECT * FROM items\nWHERE type = 'Weapon' AND rarity = 'Rare'</pre>
<p>Only rows satisfying <em>both</em> are returned.</p>""",
   "hints":["Two conditions joined by <code>AND</code>.","Condition 1: <code>type = 'Weapon'</code> — Condition 2: <code>rarity = 'Rare'</code>.","Answer: <code>SELECT * FROM items WHERE type = 'Weapon' AND rarity = 'Rare'</code>"],
   "start":"SELECT * FROM items WHERE  AND ","sol":"SELECT * FROM items WHERE type = 'Weapon' AND rarity = 'Rare'","xp":125},

  {"id":7,"ch":2,"boss":False,"title":"Either Blade Shall Do",
   "icon":"crossed-swords","color":"#4c0519","glow":"#f43f5e",
   "story":"The gate has two locks — either key opens it. The scout says: 'Rare or Legendary — I'll take either.' In SQL this is OR.",
   "task":"SELECT all columns for items where rarity is 'Rare' OR rarity is 'Legendary'.",
   "lesson":"""<p><code>OR</code> returns rows where <em>at least one</em> condition is true:</p>
<pre class="lc">SELECT * FROM items\nWHERE rarity = 'Rare' OR rarity = 'Legendary'</pre>
<p class="tip">AND = stricter (both). OR = looser (either).</p>""",
   "hints":["Use <code>OR</code> between two conditions.","Both check <code>rarity</code> with different values.","Answer: <code>SELECT * FROM items WHERE rarity = 'Rare' OR rarity = 'Legendary'</code>"],
   "start":"SELECT * FROM items WHERE  OR ","sol":"SELECT * FROM items WHERE rarity = 'Rare' OR rarity = 'Legendary'","xp":125},

  {"id":8,"ch":2,"boss":True,"title":"The Shadow Gatekeeper",
   "boss_sub":"Warden of the Second Seal",
   "icon":"evil-eye","color":"#1c1917","glow":"#dc2626",
   "story":"The Shadow Gatekeeper materialises — a silhouette of living darkness, twin red eyes blazing. 'You want to pass? Show me the name and rarity of every item that is Rare or Legendary. That is the price.'",
   "task":"SELECT 'name' and 'rarity' for items where rarity is 'Rare' OR 'Legendary'.",
   "hints":["Select only <code>name</code> and <code>rarity</code>.","Use OR between the two rarity conditions.","Answer: <code>SELECT name, rarity FROM items WHERE rarity = 'Rare' OR rarity = 'Legendary'</code>"],
   "start":"SELECT  FROM items WHERE  OR ","sol":"SELECT name, rarity FROM items WHERE rarity = 'Rare' OR rarity = 'Legendary'","xp":300,"hp":3},

  # ── Ch3 ──────────────────────────────────────────────────────────────────
  {"id":9,"ch":3,"boss":False,"title":"Rank the Mighty",
   "icon":"broadsword","color":"#1e1b4b","glow":"#818cf8",
   "story":"The war council demands a ranked list — strongest first. Chaos cannot be allowed to rule the armory. You must learn ORDER BY.",
   "task":"SELECT all columns from items, ordered by power_level highest to lowest.",
   "lesson":"""<p><code>ORDER BY</code> sorts results. Place it after WHERE (or after FROM if no WHERE):</p>
<pre class="lc">SELECT * FROM items ORDER BY power_level DESC</pre>
<ul><li><code>DESC</code> — high to low</li><li><code>ASC</code> — low to high (default)</li></ul>""",
   "hints":["Add <code>ORDER BY power_level</code> at the end.","For highest first, add <code>DESC</code>.","Answer: <code>SELECT * FROM items ORDER BY power_level DESC</code>"],
   "start":"SELECT * FROM items ORDER BY ","sol":"SELECT * FROM items ORDER BY power_level DESC","xp":150},

  {"id":10,"ch":3,"boss":False,"title":"The Sacred Three",
   "icon":"open-treasure-chest","color":"#78350f","glow":"#fbbf24",
   "story":"The forge can retemper only three items before dawn. The steward shouts: 'Give me the top three by power — nothing more!'",
   "task":"SELECT all columns from items, ordered by power_level DESC, return only 3 rows.",
   "lesson":"""<p><code>LIMIT</code> caps the number of rows returned. It goes at the very end:</p>
<pre class="lc">SELECT * FROM items ORDER BY power_level DESC LIMIT 3</pre>
<p class="tip">Always pair LIMIT with ORDER BY, otherwise 'top N' is undefined.</p>""",
   "hints":["Sort by <code>power_level DESC</code> first.","Add <code>LIMIT 3</code> at the very end.","Answer: <code>SELECT * FROM items ORDER BY power_level DESC LIMIT 3</code>"],
   "start":"SELECT * FROM items ORDER BY power_level DESC LIMIT ","sol":"SELECT * FROM items ORDER BY power_level DESC LIMIT 3","xp":150},

  {"id":11,"ch":3,"boss":True,"title":"The Chaos Titan",
   "boss_sub":"Lord of Disorder",
   "icon":"death-skull","color":"#0c0a09","glow":"#6366f1",
   "story":"The Chaos Titan erupts from the earth — twenty feet of living stone and rage. Legend says it will stand down for only one thing: show it the five most powerful items, by name and power, ranked. A creature of secret order hiding inside chaos.",
   "task":"SELECT name and power_level from items, ordered by power_level DESC, LIMIT 5.",
   "hints":["Select <code>name</code> and <code>power_level</code> only.","Order <code>power_level DESC</code>, then LIMIT 5.","Answer: <code>SELECT name, power_level FROM items ORDER BY power_level DESC LIMIT 5</code>"],
   "start":"SELECT  FROM items ORDER BY  LIMIT ","sol":"SELECT name, power_level FROM items ORDER BY power_level DESC LIMIT 5","xp":300,"hp":3},

  # ── Ch4 ──────────────────────────────────────────────────────────────────
  {"id":12,"ch":4,"boss":False,"title":"Census of Power",
   "icon":"quill-ink","color":"#14532d","glow":"#4ade80",
   "story":"The steward needs a census: how many items does the armory hold? Numbers hold power. COUNT is the answer.",
   "task":"SELECT the total count of all rows in items using COUNT(*).",
   "lesson":"""<p><b>Aggregate functions</b> compute one value from many rows.</p>
<p><code>COUNT(*)</code> counts all rows:</p>
<pre class="lc">SELECT COUNT(*) FROM items</pre>
<p>Alias the result to name it:</p>
<pre class="lc">SELECT COUNT(*) AS total FROM items</pre>""",
   "hints":["Use <code>COUNT(*)</code> inside SELECT.","No WHERE needed — count everything.","Answer: <code>SELECT COUNT(*) FROM items</code>"],
   "start":"SELECT  FROM items","sol":"SELECT COUNT(*) FROM items","xp":125},

  {"id":13,"ch":4,"boss":False,"title":"Peak and Valley",
   "icon":"thunder-skull","color":"#1c1917","glow":"#f59e0b",
   "story":"The forge master grabs your sleeve: 'What is the highest power in the armory? And the lowest?' Two aggregate functions — one query.",
   "task":"SELECT the MAX and MIN of power_level from items.",
   "lesson":"""<p>More aggregate functions:</p>
<ul><li><code>MAX(col)</code> — largest value</li><li><code>MIN(col)</code> — smallest value</li>
<li><code>AVG(col)</code> — average</li><li><code>SUM(col)</code> — total</li></ul>
<pre class="lc">SELECT MAX(power_level), MIN(power_level) FROM items</pre>""",
   "hints":["Use <code>MAX(power_level)</code> and <code>MIN(power_level)</code>.","Separate them with a comma in SELECT.","Answer: <code>SELECT MAX(power_level), MIN(power_level) FROM items</code>"],
   "start":"SELECT MAX(), MIN() FROM items","sol":"SELECT MAX(power_level), MIN(power_level) FROM items","xp":150},

  {"id":14,"ch":4,"boss":False,"title":"By Their Kind",
   "icon":"spell-book","color":"#1e3a8a","glow":"#60a5fa",
   "story":"The council demands a report: how many items of each type exist? Weapons, Armor, Consumables — each counted separately. GROUP BY is the spell that gathers them.",
   "task":"SELECT type and COUNT(*) from items, grouped by type.",
   "lesson":"""<p><code>GROUP BY</code> groups rows sharing the same value, then applies aggregates per group:</p>
<pre class="lc">SELECT type, COUNT(*) FROM items GROUP BY type</pre>
<p>One row per unique <code>type</code> — with the count for each.</p>
<p class="tip">Every non-aggregate column in SELECT must appear in GROUP BY.</p>""",
   "hints":["Select <code>type</code> and <code>COUNT(*)</code>.","Add <code>GROUP BY type</code> at the end.","Answer: <code>SELECT type, COUNT(*) FROM items GROUP BY type</code>"],
   "start":"SELECT type, COUNT(*) FROM items GROUP BY ","sol":"SELECT type, COUNT(*) FROM items GROUP BY type","xp":175},

  {"id":15,"ch":4,"boss":True,"title":"The Grand Archmage",
   "boss_sub":"Shadow of Dataheim — Final Trial",
   "icon":"dragon-head","color":"#0f0000","glow":"#ef4444",
   "story":"The Shadow Archmage himself tears open reality at the heart of the library. Tendrils of corrupted data spiral around his form. 'You have come far, apprentice. Now PROVE it. Give me a count of items and max power, grouped by type, ordered by max power descending. Succeed — and the library is restored. Fail — and darkness wins forever.'",
   "task":"SELECT type, COUNT(*), MAX(power_level) grouped by type, ordered by MAX(power_level) DESC.",
   "hints":["SELECT three things: <code>type</code>, <code>COUNT(*)</code>, <code>MAX(power_level)</code>.","Group by <code>type</code>, order by <code>MAX(power_level) DESC</code>.","Answer: <code>SELECT type, COUNT(*), MAX(power_level) FROM items GROUP BY type ORDER BY MAX(power_level) DESC</code>"],
   "start":"SELECT type, COUNT(*), MAX(power_level) FROM items GROUP BY type ORDER BY ","sol":"SELECT type, COUNT(*), MAX(power_level) FROM items GROUP BY type ORDER BY MAX(power_level) DESC","xp":500,"hp":5},
]

SCHEMA = [
    {"name":"id","type":"INTEGER","desc":"unique row id"},
    {"name":"name","type":"TEXT","desc":"item name"},
    {"name":"type","type":"TEXT","desc":"Weapon / Armor / Consumable"},
    {"name":"power_level","type":"INTEGER","desc":"strength 0–100"},
    {"name":"rarity","type":"TEXT","desc":"Common / Rare / Legendary"},
]

class QueryReq(BaseModel):
    query: str
    mission_id: int

@app.get("/missions")
def get_missions():
    return [{k:v for k,v in m.items() if k not in ("sol","hp")} for m in MISSIONS]

@app.get("/schema")
def get_schema():
    return SCHEMA

def _exec(conn, sql):
    cur = conn.cursor()
    cur.execute(sql)
    cols = [d[0] for d in cur.description]
    rows = [dict(zip(cols, r)) for r in cur.fetchall()]
    return cols, rows

def _equal(c1, d1, c2, d2):
    if c1 != c2: return False
    key = lambda r: tuple(str(r.get(k, "")) for k in c1)
    return sorted(d1, key=key) == sorted(d2, key=key)

@app.post("/run")
def run_query(req: QueryReq):
    conn = sqlite3.connect(DB_PATH)
    try:
        ucols, urows = _exec(conn, req.query)
        scols, srows = _exec(conn, MISSIONS[req.mission_id]["sol"])
        ok = _equal(ucols, urows, scols, srows)
        return {"columns": ucols, "data": urows,
                "exp_columns": scols, "exp_data": srows, "ok": ok,
                "msg": "The library stirs — query accepted!" if ok else "The darkness holds. Not quite right."}
    except Exception as e:
        return {"error": str(e)}
    finally:
        conn.close()

@app.get("/", response_class=HTMLResponse)
def ui():
    return r"""<!DOCTYPE html><!-- v5 -->
<html lang="en">
<head>
<meta charset="UTF-8"><title>SQL Quest — The SQL Chronicles</title>
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;700&display=swap" rel="stylesheet">
<script src="https://code.iconify.design/iconify-icon/1.0.7/iconify-icon.min.js"></script>
<script src="https://cdn.tailwindcss.com"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/monaco-editor/0.36.1/min/vs/loader.min.js"></script>
<!-- RIGHT PANEL STYLES -->
<style id="rp-styles">
.rpanel{width:260px;min-width:260px;background:#070504;border-left:1px solid #1e1208;display:flex;flex-direction:column;overflow:hidden;position:relative}
.scene{flex:1;position:relative;overflow:hidden;min-height:0}
.scene-bg{position:absolute;inset:0;transition:background 1.8s ease}
.scene-canvas{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
.scene-stars{position:absolute;inset:0;pointer-events:none;overflow:hidden}
.scene-star{position:absolute;border-radius:50%;background:#fff;animation:twinkle var(--d,3s) var(--delay,0s) infinite alternate}
@keyframes twinkle{0%{opacity:.1;transform:scale(1)}100%{opacity:.8;transform:scale(1.4)}}
.scene-embers{position:absolute;inset:0;pointer-events:none}
.scene-subject{position:absolute;left:50%;top:42%;transform:translate(-50%,-50%);display:flex;flex-direction:column;align-items:center;z-index:3;gap:0}
.scene-ring{width:88px;height:88px;border-radius:50%;border:2px solid #3a2010;
  background:radial-gradient(circle at 40% 35%,#1e1008,#06040200);
  display:flex;align-items:center;justify-content:center;
  transition:all .5s ease;box-shadow:0 0 24px #00000099;position:relative}
.scene-ring::after{content:'';position:absolute;inset:-6px;border-radius:50%;border:1px solid transparent;transition:all .5s ease}
.scene-ring.idle{border-color:#2a1a0a}
.scene-ring.active{border-color:#b45309;box-shadow:0 0 20px #f59e0b30,0 0 40px #f59e0b15}
.scene-ring.active::after{border-color:#f59e0b20}
.scene-ring.boss{border-color:#991b1b;box-shadow:0 0 20px #ef444440,0 0 40px #ef444420;animation:bpulse 2s infinite}
.scene-ring.boss::after{border-color:#ef444420;animation:bpulse 2.3s infinite}
@keyframes bpulse{0%,100%{box-shadow:0 0 20px #ef444440}50%{box-shadow:0 0 35px #ef444470,0 0 60px #ef444425}}
.scene-ring.victory{border-color:#fbbf24;animation:vpulse .6s ease forwards}
@keyframes vpulse{0%{box-shadow:0 0 20px #f59e0b30;transform:scale(1)}40%{box-shadow:0 0 70px #fbbf2490,0 0 120px #f59e0b40;transform:scale(1.12)}100%{box-shadow:0 0 30px #f59e0b60;transform:scale(1.05)}}
.scene-ring.boss-dead{border-color:#ef4444;animation:bkill .8s ease forwards}
@keyframes bkill{0%{box-shadow:0 0 20px #ef444440;transform:scale(1)}20%{transform:scale(1.15)}50%{box-shadow:0 0 80px #ef4444aa;transform:scale(.95)}100%{box-shadow:0 0 40px #fbbf2460;transform:scale(1.08);border-color:#fbbf24}}
.scene-label{font-family:'Cinzel',serif;font-size:10px;color:#6b5a4a;margin-top:9px;text-align:center;max-width:150px;line-height:1.3}
.scene-status{font-size:10px;color:#57534e;margin-top:3px;transition:color .3s}
.scene-ch-badge{position:absolute;top:10px;left:10px;font-family:'Cinzel',serif;font-size:9px;
  text-transform:uppercase;letter-spacing:.1em;color:#6b5a4a;
  background:rgba(0,0,0,.6);padding:3px 7px;border-radius:3px;border:1px solid #1e1208;z-index:4}
.scene-overlay{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;
  flex-direction:column;gap:6px;opacity:0;pointer-events:none;z-index:10;
  transition:opacity .4s ease;background:radial-gradient(ellipse at center,rgba(0,0,0,.7) 0%,transparent 100%)}
.scene-overlay.show{opacity:1}
.scene-boss-hp{position:absolute;bottom:12px;left:50%;transform:translateX(-50%);width:120px;z-index:4}
.sbhp-label{font-family:'Cinzel',serif;font-size:9px;color:#ef4444;text-align:center;margin-bottom:3px;letter-spacing:.1em}
.sbhp-bg{background:#1a0000;height:5px;border-radius:3px;overflow:hidden}
.sbhp-fg{height:100%;background:linear-gradient(90deg,#7f1d1d,#ef4444);border-radius:3px;transition:width .4s ease}
.sbhp-pips{display:flex;justify-content:center;gap:4px;margin-top:4px}
.pip{width:8px;height:8px;border-radius:50%;border:1px solid #7f1d1d;background:#1a0000;transition:background .3s}
.pip.on{background:#ef4444;box-shadow:0 0 5px #ef4444}
/* Story feed */
.sf{height:195px;border-top:1px solid #1e1208;display:flex;flex-direction:column;flex-shrink:0}
.sf-head{padding:5px 10px;font-family:'Cinzel',serif;font-size:9px;text-transform:uppercase;
  letter-spacing:.12em;color:#6b5a4a;border-bottom:1px solid #1e1208;display:flex;align-items:center;gap:5px;flex-shrink:0}
.sf-log{flex:1;overflow-y:auto;padding:6px 8px;scrollbar-width:thin;scrollbar-color:#1e1208 transparent}
.sf-entry{display:flex;gap:7px;margin-bottom:9px;opacity:0;transform:translateY(-8px);transition:opacity .35s ease,transform .35s ease}
.sf-entry.in{opacity:1;transform:translateY(0)}
.sf-icon{flex-shrink:0;padding-top:1px}
.sf-title{font-family:'Cinzel',serif;font-size:10px;color:#fbbf24;font-weight:700;line-height:1.2}
.sf-title.boss-t{color:#f87171}
.sf-out{font-size:11px;color:#57534e;margin-top:2px;line-height:1.4;font-style:italic}
</style>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{background:#0d0a08;color:#e7e5e4;font-family:system-ui,sans-serif;font-size:13px;height:100vh;overflow:hidden}
.cf{font-family:'Cinzel',serif}
iconify-icon{display:inline-block;vertical-align:-0.12em}

/* Layout */
.shell{display:flex;height:100vh}
.sb{width:232px;min-width:232px;background:#0f0b08;border-right:1px solid #2a1a0a;display:flex;flex-direction:column;overflow:hidden}
.sb-inner{flex:1;overflow-y:auto;padding:10px 8px 16px;scrollbar-width:thin;scrollbar-color:#3a2010 transparent}
.main{flex:1;display:flex;flex-direction:column;overflow:hidden}
.content{flex:1;overflow-y:auto;padding:10px 18px 18px;scrollbar-width:thin;scrollbar-color:#3a2010 transparent}

/* Sidebar pieces */
.logo{display:flex;align-items:center;gap:7px;padding:10px 4px 12px;border-bottom:1px solid #2a1a0a;margin-bottom:10px}
.logo-text{font-family:'Cinzel',serif;font-size:15px;color:#fbbf24;font-weight:700;letter-spacing:.06em}

.ch-label{font-size:10px;text-transform:uppercase;letter-spacing:.12em;color:#6b5a4a;font-family:'Cinzel',serif;
  padding:8px 4px 4px;display:flex;align-items:center;gap:5px}
.ch-name{font-size:10px;color:#78716c;font-family:'Cinzel',serif;flex:1;text-align:right}

.mrow{display:flex;align-items:center;gap:7px;padding:6px 7px;border-radius:5px;cursor:pointer;
  border:1px solid transparent;transition:all .1s;margin-bottom:2px}
.mrow:hover{background:#1e1208;border-color:#2a1a0a}
.mrow.active{background:#2a1400;border-color:#b45309;box-shadow:inset 3px 0 0 #f59e0b}
.mrow.boss-row{border-color:#3b0d0d}
.mrow.boss-row.active{background:#2d0000;border-color:#991b1b;box-shadow:inset 3px 0 0 #ef4444}
.mrow-info{flex:1;min-width:0}
.mrow-sub{font-size:9px;color:#6b5a4a;font-family:'Cinzel',serif;text-transform:uppercase;letter-spacing:.08em}
.mrow-title{font-size:12px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.mrow.done .mrow-title{color:#6b7280}

/* Hero panel */
.hero{background:linear-gradient(180deg,#1a0e05,#0f0b08);border:1px solid #2a1a0a;border-radius:7px;padding:10px;margin-top:4px}
.avatar{width:48px;height:48px;border-radius:50%;border:2px solid #b45309;
  background:radial-gradient(circle at 40% 35%,#3a1e08,#0d0805);
  display:flex;align-items:center;justify-content:center;margin:0 auto 6px;
  box-shadow:0 0 14px #f59e0b25}
.rank{font-family:'Cinzel',serif;font-size:10px;color:#fbbf24;text-align:center;font-weight:700;letter-spacing:.08em;text-transform:uppercase}
.xp-info{font-size:10px;color:#78716c;text-align:center;margin:2px 0 5px}
.xpbg{background:#1a1008;height:4px;border-radius:2px;overflow:hidden}
.xpfg{height:100%;background:linear-gradient(90deg,#b45309,#fbbf24);border-radius:2px;transition:width .5s ease}

/* Badges */
.bdg-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:4px;margin-top:8px}
.bdg{aspect-ratio:1;border-radius:7px;display:flex;align-items:center;justify-content:center;
  border:1px solid #2a1a0a;background:#0f0b08;position:relative;cursor:default;transition:.12s}
.bdg.on{border-color:#b45309;background:#1e0f00;box-shadow:0 0 8px #f59e0b20}
.bdg.off{opacity:.3;filter:grayscale(1)}
.bdg-tip{display:none;position:absolute;bottom:calc(100% + 5px);left:50%;transform:translateX(-50%);
  background:#1e0e05;border:1px solid #b45309;border-radius:5px;padding:5px 8px;
  font-size:11px;white-space:nowrap;z-index:99;color:#fde68a;box-shadow:0 4px 12px #00000090;pointer-events:none}
.bdg:hover .bdg-tip{display:block}

/* Schema */
.schema-panel{background:#0a0705;border:1px solid #2a1a0a;border-radius:6px;padding:8px 10px}
.schema-row{display:flex;align-items:baseline;gap:4px;margin-bottom:5px}
.s-name{color:#93c5fd;font-size:12px}
.s-type{color:#3a2010;font-size:10px}
.s-desc{color:#57534e;font-size:11px;margin-left:3px}

/* Banner */
.banner{position:relative;height:100px;flex-shrink:0;overflow:hidden;display:flex;align-items:flex-end;padding:10px 18px}
.banner-bg{position:absolute;inset:0}
.banner-deco{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;gap:24px;opacity:.08;pointer-events:none}
.banner-glow{position:absolute;width:240px;height:240px;border-radius:50%;filter:blur(60px);opacity:.25;
  top:-60%;left:50%;transform:translateX(-50%);pointer-events:none}
.banner-content{position:relative;z-index:1}
.banner-pills{display:flex;gap:5px;margin-bottom:4px}
.pill{display:inline-flex;align-items:center;gap:3px;padding:2px 7px;border-radius:20px;
  font-size:9px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;border:1px solid}
.pill-m{background:rgba(30,58,138,.5);color:#93c5fd;border-color:#1e40af}
.pill-xp{background:rgba(120,53,15,.5);color:#fbbf24;border-color:#b45309}
.pill-boss{background:rgba(153,27,27,.5);color:#fca5a5;border-color:#991b1b;animation:pulse-red 2s infinite}
@keyframes pulse-red{0%,100%{box-shadow:0 0 0 0 #ef444440}50%{box-shadow:0 0 0 4px transparent}}
.banner h2{font-family:'Cinzel',serif;font-size:20px;font-weight:700;line-height:1;
  background:linear-gradient(180deg,#fff 0%,#fde68a 60%,#b45309 100%);
  -webkit-background-clip:text;background-clip:text;color:transparent}
.banner h2.boss-title{background:linear-gradient(180deg,#fff 0%,#fca5a5 50%,#991b1b 100%);
  -webkit-background-clip:text;background-clip:text;color:transparent}

/* Boss portrait (centered in banner) */
.boss-portrait{position:absolute;right:24px;top:50%;transform:translateY(-50%);
  width:72px;height:72px;border-radius:50%;border:2px solid #991b1b;
  display:flex;align-items:center;justify-content:center;
  background:radial-gradient(circle,#3b0000,#0f0000);box-shadow:0 0 20px #ef444440}
.boss-hp-bar{position:absolute;bottom:8px;right:24px;width:72px}
.boss-hp-label{font-size:9px;color:#ef4444;font-family:'Cinzel',serif;text-align:center;margin-bottom:3px}
.boss-hp-bg{background:#1a0000;height:4px;border-radius:2px;overflow:hidden}
.boss-hp-fg{height:100%;background:linear-gradient(90deg,#dc2626,#ef4444);border-radius:2px;transition:width .4s ease}

/* Panels */
.panel{background:#0f0b08;border:1px solid #2a1a0a;border-radius:6px}
details>summary{list-style:none}
details>summary::-webkit-details-marker{display:none}
.summ{display:flex;align-items:center;gap:6px;padding:7px 10px;cursor:pointer;
  font-family:'Cinzel',serif;font-size:11px;font-weight:700;color:#fbbf24;
  user-select:none;border-radius:6px;transition:background .1s}
.summ:hover{background:#1e1208}
.summ-arrow{margin-left:auto;font-size:9px;color:#6b5a4a}
.lbody{padding:0 12px 10px;color:#d6d3d1;line-height:1.6;font-size:13px}
.lbody p{margin-bottom:7px}
.lbody ul{margin:0 0 7px 16px}
.lbody li{margin-bottom:2px}
.lbody code{background:#1a1008;color:#fbbf24;padding:1px 5px;border-radius:3px;
  font-family:Consolas,monospace;font-size:12px;border:1px solid #3a2010}
pre.lc{background:#060402;color:#93c5fd;padding:8px 10px;border-radius:5px;
  border-left:3px solid #b45309;font-family:Consolas,monospace;font-size:12px;
  margin:3px 0 7px;white-space:pre-wrap;display:block}
.tip{background:#1a1200;border-left:3px solid #eab308;padding:5px 9px;border-radius:3px;color:#fde68a;font-size:12px}

/* Story scroll */
.story-box{background:linear-gradient(180deg,#1e1000,#150c00);border:1px solid #5a3a0a;
  border-radius:6px;padding:8px 12px;color:#c4a95a;font-style:italic;font-size:13px;
  line-height:1.55;position:relative}
.story-box::before{content:'\201C';font-size:48px;color:#5a3a0a;position:absolute;
  top:-4px;left:6px;font-family:serif;line-height:1;pointer-events:none}
.story-text{padding-left:22px}

/* Task */
.task{background:#0d1020;border:1px solid #1e3a8a;border-left:3px solid #3b82f6;border-radius:6px;padding:7px 10px}
.task-lbl{font-size:9px;text-transform:uppercase;letter-spacing:.1em;color:#60a5fa;font-family:'Cinzel',serif;display:flex;align-items:center;gap:4px;margin-bottom:3px}
.task-text{font-size:14px;color:#e7e5e4}

/* Editor */
#editor{height:150px;border:1px solid #3a2010;border-radius:5px;overflow:hidden}
.ed-lbl{font-size:9px;text-transform:uppercase;letter-spacing:.1em;color:#6b5a4a;font-family:'Cinzel',serif;display:flex;align-items:center;gap:4px;margin-bottom:4px}

/* Buttons */
.btn{display:inline-flex;align-items:center;gap:5px;padding:5px 11px;border-radius:5px;
  font-weight:700;font-size:12px;cursor:pointer;border:1px solid;transition:.1s;font-family:'Cinzel',serif;letter-spacing:.04em}
.btn-run{background:linear-gradient(180deg,#1d4ed8,#1e3a8a);color:#fff;border-color:#2563eb}
.btn-run:hover{box-shadow:0 0 10px #3b82f660}
.btn-hint{background:linear-gradient(180deg,#a16207,#713f12);color:#fef3c7;border-color:#ca8a04}
.btn-hint:hover{box-shadow:0 0 10px #eab30860}
.btn-ghost{background:#1a1008;color:#a8a29e;border-color:#2a1a0a}
.btn-ghost:hover{border-color:#b45309;color:#e7e5e4}
.btn-ok{background:linear-gradient(180deg,#15803d,#14532d);color:#fff;border-color:#16a34a}
.btn-ok:disabled,.btn-ghost:disabled{opacity:.35;cursor:not-allowed}
.btn-bar{display:flex;gap:5px;flex-wrap:wrap;align-items:center}

/* Hints */
.hint-box{background:#1a1200;border-left:3px solid #eab308;padding:5px 9px;border-radius:4px;color:#fde68a;display:flex;gap:6px;font-size:12px}
.hint-box code{background:#100c00;color:#fbbf24;padding:1px 4px;border-radius:3px;border:1px solid #2a1a0a}

/* Feedback */
.fb{border-radius:5px;padding:6px 10px;font-weight:700;display:flex;align-items:flex-start;gap:7px;font-size:13px}
.fb-ok{background:#042512;border:1px solid #16a34a;color:#86efac}
.fb-err{background:#2d0000;border:1px solid #b91c1c;color:#fca5a5}
.fb-try{background:#1c1600;border:1px solid #ca8a04;color:#fde68a}

/* Tables */
.t-wrap{background:#080604;border:1px solid #2a1a0a;border-radius:5px;overflow:auto;max-height:160px;scrollbar-width:thin;scrollbar-color:#3a2010 transparent}
table{width:100%;border-collapse:collapse;font-size:12px}
thead th{background:#0f0b08;padding:5px 8px;font-family:'Cinzel',serif;font-size:9px;
  text-transform:uppercase;letter-spacing:.08em;color:#fbbf24;border-bottom:1px solid #2a1a0a;position:sticky;top:0}
tbody td{padding:4px 8px;border-bottom:1px solid #140e08}
tbody tr:hover td{background:#140e08}
.t-lbl{font-size:9px;text-transform:uppercase;letter-spacing:.1em;color:#6b5a4a;font-family:'Cinzel',serif;display:flex;align-items:center;gap:4px;margin-bottom:3px}
.r-C{color:#9ca3af}.r-R{color:#60a5fa;filter:drop-shadow(0 0 3px #3b82f660)}
.r-L{color:#fbbf24;filter:drop-shadow(0 0 4px #f59e0b70);font-weight:700}

/* Gap helpers */
.mt1{margin-top:6px}.mt2{margin-top:10px}.mt3{margin-top:14px}
.g2{display:flex;gap:8px}

/* Toast */
#toast{position:fixed;bottom:16px;right:16px;z-index:999;
  background:linear-gradient(135deg,#1e0e05,#2a1500);border:1px solid #b45309;
  border-radius:9px;padding:10px 14px;display:flex;align-items:center;gap:10px;
  box-shadow:0 8px 24px #00000090,0 0 20px #f59e0b25;max-width:240px;
  transform:translateX(110%);transition:transform .3s ease}
#toast.show{transform:translateX(0)}
#toast-title{font-family:'Cinzel',serif;font-size:10px;color:#fbbf24;font-weight:700;text-transform:uppercase;letter-spacing:.08em}
#toast-desc{font-size:11px;color:#d6d3d1}

/* Victory flash */
@keyframes vflash{0%{box-shadow:inset 0 0 0 0 #16a34a20}50%{box-shadow:inset 0 0 40px 10px #16a34a30}100%{box-shadow:inset 0 0 0 0 #16a34a20}}
.v-flash{animation:vflash .8s ease}
@keyframes b-shake{0%,100%{transform:translateX(0)}25%{transform:translateX(-6px)}75%{transform:translateX(6px)}}
.b-shake{animation:b-shake .4s ease}
</style>
</head>
<body>

<div id="toast"><div id="ti"></div><div><div id="toast-title">Achievement!</div><div id="toast-desc"></div></div></div>

<div class="shell">
<!-- ════ SIDEBAR ════ -->
<aside class="sb">
<div class="sb-inner">
  <div class="logo">
    <iconify-icon icon="game-icons:crossed-swords" style="font-size:22px;color:#fbbf24"></iconify-icon>
    <span class="logo-text">SQL QUEST</span>
  </div>

  <div id="ch-list"></div>

  <!-- Hero -->
  <div class="hero mt2">
    <div class="avatar"><iconify-icon icon="game-icons:quill-ink" id="h-icon" style="font-size:26px;color:#fbbf24"></iconify-icon></div>
    <div class="rank" id="h-rank">Novice Scribe</div>
    <div class="xp-info" id="h-xp">0 XP</div>
    <div class="xpbg"><div class="xpfg" id="xp-fg" style="width:0%"></div></div>
    <div style="display:flex;justify-content:space-between;font-size:10px;color:#6b5a4a;margin-top:3px">
      <span id="xp-cur">0</span><span id="xp-nxt"></span>
    </div>
    <div class="ch-label" style="padding:8px 0 4px"><iconify-icon icon="game-icons:trophy" style="font-size:12px"></iconify-icon>Achievements</div>
    <div class="bdg-grid" id="bdg-grid"></div>
  </div>

  <!-- Schema -->
  <div class="ch-label mt2"><iconify-icon icon="game-icons:scroll-quill" style="font-size:12px"></iconify-icon>Table: items</div>
  <div class="schema-panel" id="schema"></div>
</div>
</aside>

<!-- ════ MAIN ════ -->
<main class="main">
  <div class="banner" id="banner">
    <div class="banner-bg" id="b-bg"></div>
    <div class="banner-glow" id="b-glow"></div>
    <div class="banner-deco" id="b-deco"></div>
    <div class="boss-portrait" id="b-portrait" style="display:none">
      <iconify-icon id="b-boss-icon" icon="game-icons:dragon-head" style="font-size:38px;color:#ef4444"></iconify-icon>
    </div>
    <div class="banner-content">
      <div class="banner-pills" id="b-pills"></div>
      <h2 id="b-title">Loading…</h2>
    </div>
    <div id="b-hp" style="display:none">
      <div class="boss-hp-label">BOSS HP</div>
      <div class="boss-hp-bg"><div class="boss-hp-fg" id="hp-fg" style="width:100%"></div></div>
    </div>
  </div>

  <div class="content" id="content-area">
    <!-- Story -->
    <div class="story-box"><div class="story-text" id="story-text"></div></div>

    <!-- Lesson (hidden for bosses) -->
    <details class="panel mt1" id="lesson-wrap" open>
      <summary class="summ">
        <iconify-icon icon="game-icons:spell-book" style="font-size:14px;color:#fbbf24"></iconify-icon>
        <span>Lesson — The Sage's Wisdom</span>
        <span class="summ-arrow">▾</span>
      </summary>
      <div class="lbody" id="lesson-body"></div>
    </details>

    <!-- Task -->
    <div class="task mt1">
      <div class="task-lbl"><iconify-icon icon="game-icons:target-arrows" style="font-size:12px;color:#60a5fa"></iconify-icon>Your Quest</div>
      <div class="task-text" id="task-text"></div>
    </div>

    <!-- Editor -->
    <div class="mt1">
      <div class="ed-lbl"><iconify-icon icon="game-icons:quill-ink" style="font-size:12px;color:#b45309"></iconify-icon>Inscribe your SQL spell</div>
      <div id="editor"></div>
    </div>

    <!-- Buttons -->
    <div class="btn-bar mt1">
      <button class="btn btn-run" onclick="run()">
        <iconify-icon icon="game-icons:magick-trick" style="font-size:15px"></iconify-icon>Cast Spell
        <span style="opacity:.5;font-size:10px">Ctrl+↵</span>
      </button>
      <button class="btn btn-hint" onclick="hint()">
        <iconify-icon icon="game-icons:lantern-flame" style="font-size:14px"></iconify-icon>Hint
      </button>
      <button class="btn btn-ghost" onclick="reveal()">
        <iconify-icon icon="game-icons:sight-disabled" style="font-size:14px"></iconify-icon>Reveal
      </button>
      <button class="btn btn-ghost" onclick="reset()">
        <iconify-icon icon="game-icons:return-arrow" style="font-size:14px"></iconify-icon>Reset
      </button>
      <div style="margin-left:auto;display:flex;gap:4px">
        <button class="btn btn-ghost" id="prev-btn" onclick="go(-1)">◀</button>
        <button class="btn btn-ok"    id="next-btn" onclick="go(1)">▶</button>
      </div>
    </div>

    <div id="hints" class="mt1" style="display:flex;flex-direction:column;gap:4px"></div>
    <div id="fb"    class="mt1" style="display:none"></div>

    <!-- Output -->
    <div class="g2 mt2" style="gap:10px">
      <div style="flex:1">
        <div class="t-lbl"><iconify-icon icon="game-icons:scroll-quill" style="font-size:11px;color:#60a5fa"></iconify-icon>Your Result</div>
        <div class="t-wrap"><table id="t-u"></table></div>
      </div>
      <div style="flex:1">
        <div class="t-lbl"><iconify-icon icon="game-icons:scroll-quill" style="font-size:11px;color:#4ade80"></iconify-icon>Expected</div>
        <div class="t-wrap"><table id="t-e"></table></div>
      </div>
    </div>
  </div>
</main>

<!-- ════ RIGHT PANEL ════ -->
<div class="rpanel">
  <div class="scene" id="scene">
    <div class="scene-bg" id="sc-bg"></div>
    <div class="scene-stars" id="sc-stars"></div>
    <canvas class="scene-canvas" id="sc-canvas"></canvas>
    <div class="scene-ch-badge" id="sc-ch">Chapter 1</div>
    <!-- central portrait -->
    <div class="scene-subject">
      <div class="scene-ring idle" id="sc-ring">
        <iconify-icon id="sc-icon" icon="game-icons:visored-helm" style="font-size:48px;color:#6b5a4a"></iconify-icon>
      </div>
      <div class="scene-label" id="sc-label">Waking the Armory</div>
      <div class="scene-status" id="sc-status">Quest Active</div>
    </div>
    <!-- boss HP pips -->
    <div class="scene-boss-hp" id="sc-hp" style="display:none">
      <div class="sbhp-label">BOSS HP</div>
      <div class="sbhp-bg"><div class="sbhp-fg" id="sc-hp-fg" style="width:100%"></div></div>
      <div class="sbhp-pips" id="sc-hp-pips"></div>
    </div>
    <!-- completion overlay -->
    <div class="scene-overlay" id="sc-overlay"></div>
  </div>
  <!-- story chronicle -->
  <div class="sf">
    <div class="sf-head">
      <iconify-icon icon="game-icons:scroll-quill" style="font-size:11px"></iconify-icon>
      Story Chronicle
    </div>
    <div class="sf-log" id="sf-log">
      <div style="color:#3a2a1a;font-style:italic;font-size:11px;padding:4px 2px">Complete quests to fill the chronicle…</div>
    </div>
  </div>
</div>

</div>

<script>
const LEVELS=[
  {min:0,   max:299,  rank:'Novice Scribe',   icon:'game-icons:quill-ink',    col:'#9ca3af'},
  {min:300, max:699,  rank:'Apprentice Mage',  icon:'game-icons:spell-book',   col:'#60a5fa'},
  {min:700, max:1499, rank:'SQL Wizard',        icon:'game-icons:orb-wand',     col:'#a78bfa'},
  {min:1500,max:2449, rank:'Grand Archmage',    icon:'game-icons:dragon-head',  col:'#fbbf24'},
  {min:2450,max:9999, rank:'Legend of Dataheim',icon:'game-icons:crossed-swords',col:'#f87171'},
];
const CH_NAMES={1:'The Awakening',2:'The Hunt',3:'The Order',4:'The Count'};
const ACH=[
  {id:'a0',icon:'game-icons:visored-helm',    col:'#f97316',t:'First Steps',       d:'Complete your first quest'},
  {id:'a1',icon:'game-icons:crowned-skull',   col:'#a855f7',t:'Archivist Slain',   d:'Defeat The Blind Archivist'},
  {id:'a2',icon:'game-icons:evil-eye',        col:'#ef4444',t:'Shadow Banished',   d:'Defeat the Shadow Gatekeeper'},
  {id:'a3',icon:'game-icons:death-skull',     col:'#6366f1',t:'Titan Toppled',     d:'Defeat the Chaos Titan'},
  {id:'a4',icon:'game-icons:dragon-head',     col:'#ef4444',t:'Archmage Defeated', d:'Survive the Final Trial'},
  {id:'a5',icon:'game-icons:sight-disabled',  col:'#4ade80',t:'Unaided',           d:'Complete any quest with no hints'},
  {id:'a6',icon:'game-icons:sparkles',        col:'#f472b6',t:'Perfect Mage',      d:'All quests, zero hints'},
  {id:'a7',icon:'game-icons:crown',           col:'#fde68a',t:'Completionist',     d:'Earn every other achievement'},
];
const TYPE_IC={Weapon:'game-icons:broadsword',Armor:'game-icons:checked-shield',Consumable:'game-icons:health-potion'};

let missions=[],cur=0,xp=0,hintIdx=0,done=new Set(),hintUsed=new Set(),ach=new Set(),ed,bossHp={},bossMax={};

// ── icon helper ──
function ic(name,px=16,col='currentColor'){
  return `<iconify-icon icon="${name}" style="font-size:${px}px;color:${col};vertical-align:-0.1em"></iconify-icon>`;
}

// ── boot ──
require.config({paths:{vs:'https://cdnjs.cloudflare.com/ajax/libs/monaco-editor/0.36.1/min/vs'}});
require(['vs/editor/editor.main'],function(){
  ed=monaco.editor.create(document.getElementById('editor'),{
    value:'',language:'sql',theme:'vs-dark',fontSize:14,
    minimap:{enabled:false},scrollBeyondLastLine:false,lineNumbers:'off'
  });
  ed.addCommand(monaco.KeyMod.CtrlCmd|monaco.KeyCode.Enter,run);
});

async function init(){
  const [sc,ms]=await Promise.all([fetch('/schema').then(r=>r.json()),fetch('/missions').then(r=>r.json())]);
  missions=ms;
  document.getElementById('schema').innerHTML=sc.map(c=>`
    <div class="schema-row">
      <span class="s-name">${c.name}</span><span class="s-type">${c.type}</span><span class="s-desc">${c.desc}</span>
    </div>`).join('');
  renderBadges();
  renderSidebar();
  sceneInit();
  setM(0);
}

// ── sidebar ──
function renderSidebar(){
  const byC={};
  missions.forEach(m=>{byC[m.ch]=byC[m.ch]||[];byC[m.ch].push(m);});
  let html='';
  Object.entries(byC).forEach(([ch,ms])=>{
    const allDone=ms.every(m=>done.has(m.id));
    html+=`<div class="ch-label"><span>${allDone?ic('game-icons:check-mark',11,'#4ade80'):ic('game-icons:scroll-quill',11,'')}</span>
      <span>Ch.${ch}</span><span class="ch-name">${CH_NAMES[ch]||''}</span></div>`;
    ms.forEach(m=>{
      const isDone=done.has(m.id), isAct=m.id===cur;
      html+=`<div class="mrow${isAct?' active':''}${isDone?' done':''}${m.boss?' boss-row':''}" onclick="setM(${m.id})">
        ${ic(m.boss?'game-icons:death-skull':'game-icons:'+m.icon, 18, m.boss?'#ef4444':(isDone?'#6b7280':isAct?'#fbbf24':'#6b5a4a'))}
        <div class="mrow-info">
          <div class="mrow-sub">${m.boss?'⚔ World Boss':'Quest '+(m.id+1)}</div>
          <div class="mrow-title">${m.title}</div>
        </div>
        ${isDone?ic('game-icons:check-mark',12,'#4ade80'):''}
      </div>`;
    });
  });
  document.getElementById('ch-list').innerHTML=html;
}

// ── mission switch ──
function setM(id){
  cur=id; hintIdx=0;
  const m=missions[id];
  const isBoss=!!m.boss;

  // banner
  const bg=document.getElementById('b-bg');
  const glow=document.getElementById('b-glow');
  const deco=document.getElementById('b-deco');
  const portrait=document.getElementById('b-portrait');
  const bHp=document.getElementById('b-hp');

  if(isBoss){
    bg.style.background=`radial-gradient(ellipse at 30% 50%, ${m.color} 0%, #000 80%)`;
    glow.style.background=m.glow;
    deco.innerHTML='';
    portrait.style.display='flex';
    document.getElementById('b-boss-icon').setAttribute('icon','game-icons:'+m.icon);
    document.getElementById('b-boss-icon').style.color=m.glow;
    // HP bar
    if(bossHp[id]===undefined){bossHp[id]=m.hp;bossMax[id]=m.hp;}
    bHp.style.display='block';
    bHp.style.cssText='position:absolute;bottom:8px;right:100px;width:80px';
    updateBossHp(id);
  } else {
    bg.style.background=`linear-gradient(135deg, ${m.color}99 0%, #0d0a0800 70%), #0d0a08`;
    glow.style.background=m.glow;
    deco.innerHTML=[m.icon,'crossed-swords','sparkles'].map(ic=>
      `<iconify-icon icon="game-icons:${ic}" style="font-size:64px;color:#fff"></iconify-icon>`).join('');
    portrait.style.display='none';
    bHp.style.display='none';
  }

  // pills + title
  document.getElementById('b-pills').innerHTML=`
    <span class="pill pill-m">${ic('game-icons:scroll-quill',9)} Quest ${id+1}</span>
    <span class="pill pill-xp">${ic('game-icons:sparkles',9)} ${m.xp} XP</span>
    ${isBoss?'<span class="pill pill-boss">⚔ WORLD BOSS</span>':''}`;
  const tEl=document.getElementById('b-title');
  tEl.innerText=m.title;
  tEl.className=isBoss?'boss-title':'';

  document.getElementById('story-text').innerText=m.story;
  document.getElementById('task-text').innerText=m.task;

  const lw=document.getElementById('lesson-wrap');
  if(isBoss){lw.style.display='none';}
  else{lw.style.display='';document.getElementById('lesson-body').innerHTML=m.lesson||'';}

  document.getElementById('hints').innerHTML='';
  const fbEl=document.getElementById('fb'); fbEl.style.display='none'; fbEl.innerHTML='';
  document.getElementById('t-u').innerHTML='';
  document.getElementById('t-e').innerHTML='';
  if(ed) ed.setValue(m.start||'');
  document.getElementById('prev-btn').disabled=id===0;
  document.getElementById('next-btn').disabled=id===missions.length-1;
  renderSidebar();
  if(PS) sceneSet(m);
}

function updateBossHp(id){
  const pct=Math.max(0,(bossHp[id]/bossMax[id])*100);
  document.getElementById('hp-fg').style.width=pct+'%';
}

function hint(){
  const m=missions[cur];
  if(hintIdx>=m.hints.length)return;
  hintUsed.add(cur);
  const p=document.getElementById('hints');
  const d=document.createElement('div');
  d.className='hint-box';
  d.innerHTML=`${ic('game-icons:lantern-flame',13,'#fbbf24')}<div><b>Hint ${hintIdx+1}/${m.hints.length}:</b> ${m.hints[hintIdx]}</div>`;
  p.appendChild(d);hintIdx++;
}

function reveal(){
  if(!confirm('Reveal the solution? No XP for this quest.'))return;
  hintUsed.add(cur);
  const m=missions[cur];
  const last=m.hints[m.hints.length-1];
  const tmp=document.createElement('div');
  tmp.innerHTML=last.replace(/.*<code>/,'').replace(/<\/code>.*/,'');
  ed.setValue(tmp.textContent||tmp.innerText||'');
  const p=document.getElementById('hints');
  const d=document.createElement('div');
  d.className='hint-box';
  d.innerHTML=`${ic('game-icons:death-skull',13,'#6b7280')}<div>Solution loaded. Run it — then try to explain each keyword aloud.</div>`;
  p.appendChild(d);
}

function reset(){ed.setValue(missions[cur].start||'');}
function go(dir){const n=cur+dir;if(n>=0&&n<missions.length)setM(n);}

async function run(){
  const q=ed.getValue();
  if(PS) sceneCasting();
  const res=await fetch('/run',{method:'POST',headers:{'Content-Type':'application/json'},
    body:JSON.stringify({query:q,mission_id:cur})});
  const r=await res.json();
  const fb=document.getElementById('fb');
  fb.style.display='flex';
  const m=missions[cur];

  if(r.error){
    fb.className='fb fb-err';
    fb.innerHTML=`${ic('game-icons:death-skull',16,'#f87171')}<div><b>The spell fizzles!</b><br><code style="font-size:11px">${r.error}</code></div>`;
    if(m.boss){
      bossHp[cur]=Math.max(1,bossHp[cur]-1);
      updateBossHp(cur);
      document.getElementById('banner').classList.add('b-shake');
      setTimeout(()=>document.getElementById('banner').classList.remove('b-shake'),400);
    }
    if(PS) sceneSet(m);
    return;
  }

  renderT('t-u',r.columns,r.data);
  renderT('t-e',r.exp_columns,r.exp_data);

  if(r.ok){
    fb.className='fb fb-ok';
    fb.innerHTML=`${ic('game-icons:sparkles',16,'#4ade80')}<div><b>Victory!</b> ${r.msg} <span style="color:#fbbf24">+${m.xp} XP</span></div>`;
    document.getElementById('content-area').classList.add('v-flash');
    setTimeout(()=>document.getElementById('content-area').classList.remove('v-flash'),800);
    if(PS) sceneVictory(m);
    if(!done.has(cur)){
      done.add(cur);
      xp+=m.xp;
      sfAdd(m);
      checkAch();
      updateHero();
      renderSidebar();
    }
  } else {
    fb.className='fb fb-try';
    fb.innerHTML=`${ic('game-icons:checked-shield',16,'#fbbf24')}<div>${r.msg} Compare tables below.</div>`;
    if(m.boss){
      bossHp[cur]=Math.max(1,(bossHp[cur]||1)-1);
      updateBossHp(cur);
      document.getElementById('banner').classList.add('b-shake');
      setTimeout(()=>document.getElementById('banner').classList.remove('b-shake'),400);
      if(PS) sceneWrong(m);
      sceneHpRefresh(m);
    } else {
      if(PS) sceneSet(m);
    }
  }
}

function renderT(id,cols,data){
  const t=document.getElementById(id);
  if(!data?.length){t.innerHTML='<tbody><tr><td style="padding:8px;color:#57534e;font-style:italic">no rows</td></tr></tbody>';return;}
  t.innerHTML=`<thead><tr>${cols.map(c=>`<th>${c}</th>`).join('')}</tr></thead>`
    +`<tbody>${data.map(row=>`<tr>${cols.map(c=>`<td>${cellFmt(c,row[c])}</td>`).join('')}</tr>`).join('')}</tbody>`;
}

function cellFmt(col,val){
  if(col==='rarity'&&val){
    const cls={Common:'r-C',Rare:'r-R',Legendary:'r-L'}[val]||'';
    return `<span class="${cls}">${val}</span>`;
  }
  if(col==='type'&&TYPE_IC[val]){
    return `<span style="display:inline-flex;align-items:center;gap:5px">${ic(TYPE_IC[val],13,'#fbbf24')}${val}</span>`;
  }
  return val??'';
}

function checkAch(){
  const ids=Array.from(done);
  if(ids.length>=1) unlockAch('a0');
  if(done.has(3))   unlockAch('a1');
  if(done.has(8))   unlockAch('a2');
  if(done.has(11))  unlockAch('a3');
  if(done.has(15))  unlockAch('a4');
  if(!hintUsed.has(cur)) unlockAch('a5');
  if(hintUsed.size===0&&done.size===missions.length) unlockAch('a6');
  if(ACH.slice(0,-1).every(a=>ach.has(a.id))) unlockAch('a7');
}

function unlockAch(id){
  if(ach.has(id))return;
  ach.add(id);
  const a=ACH.find(x=>x.id===id);
  if(!a)return;
  renderBadges();
  showToast(a);
}

function showToast(a){
  document.getElementById('ti').innerHTML=ic(a.icon,28,a.col);
  document.getElementById('toast-title').innerText='Achievement Unlocked!';
  document.getElementById('toast-desc').innerText=a.t+' — '+a.d;
  const t=document.getElementById('toast');
  t.classList.add('show');
  setTimeout(()=>t.classList.remove('show'),3500);
}

function renderBadges(){
  document.getElementById('bdg-grid').innerHTML=ACH.map(a=>{
    const on=ach.has(a.id);
    return `<div class="bdg ${on?'on':'off'}">
      ${ic(a.icon,16,on?a.col:'#6b5a4a')}
      <div class="bdg-tip"><b>${a.t}</b><br>${a.d}</div>
    </div>`;
  }).join('');
}

function updateHero(){
  const lv=LEVELS.slice().reverse().find(l=>xp>=l.min)||LEVELS[0];
  const nx=LEVELS.find(l=>l.min>xp);
  const pct=nx?Math.round(((xp-lv.min)/(lv.max-lv.min+1))*100):100;
  document.getElementById('h-icon').setAttribute('icon',lv.icon);
  document.getElementById('h-icon').style.color=lv.col;
  document.getElementById('h-rank').innerText=lv.rank;
  document.getElementById('h-xp').innerText=xp+' XP';
  document.getElementById('xp-fg').style.width=pct+'%';
  document.getElementById('xp-cur').innerText=xp;
  document.getElementById('xp-nxt').innerText=nx?'/ '+nx.min:'MAX';
}

// ══════════════════════════════════════════════
// PARTICLE ENGINE
// ══════════════════════════════════════════════
class Particles {
  constructor(canvas){
    this.c=canvas; this.ctx=canvas.getContext('2d');
    this.ps=[]; this.ambCol='#f97316'; this.w=0; this.h=0;
    const ro=new ResizeObserver(()=>this.resize());
    ro.observe(canvas.parentElement);
    this.resize(); this.loop();
  }
  resize(){
    const dpr=window.devicePixelRatio||1;
    this.w=this.c.offsetWidth; this.h=this.c.offsetHeight;
    this.c.width=this.w*dpr; this.c.height=this.h*dpr;
    this.ctx.scale(dpr,dpr);
  }
  burst(x,y,col,n=55,spd=9){
    for(let i=0;i<n;i++){
      const a=(Math.PI*2/n)*i+Math.random()*.6;
      const s=spd*(.4+Math.random());
      this.ps.push({x,y,vx:Math.cos(a)*s,vy:Math.sin(a)*s-3,
        life:1,decay:.016+Math.random()*.018,r:1.5+Math.random()*3,col,burst:true});
    }
  }
  ring(x,y,col,n=30){
    for(let i=0;i<n;i++){
      const a=(Math.PI*2/n)*i;
      this.ps.push({x:x+Math.cos(a)*50,y:y+Math.sin(a)*50,
        vx:Math.cos(a)*2,vy:Math.sin(a)*2,
        life:1,decay:.03,r:1.5,col,burst:true});
    }
  }
  loop(){
    requestAnimationFrame(()=>this.loop());
    const ctx=this.ctx; ctx.clearRect(0,0,this.w,this.h);
    // ambient ember drift upward
    if(this.ps.filter(p=>!p.burst).length<18&&Math.random()<.18){
      this.ps.push({x:Math.random()*this.w,y:this.h+4,
        vx:(Math.random()-.5)*.7,vy:-(0.5+Math.random()*.9),
        life:1,decay:.006,r:.8+Math.random()*1.6,col:this.ambCol,burst:false});
    }
    this.ps=this.ps.filter(p=>p.life>0);
    this.ps.forEach(p=>{
      p.x+=p.vx; p.y+=p.vy;
      if(p.burst){p.vy+=.13;p.vx*=.97;}
      p.life-=p.decay;
      ctx.globalAlpha=Math.max(0,p.life*.85);
      ctx.fillStyle=p.col;
      ctx.beginPath(); ctx.arc(p.x,p.y,p.r,0,Math.PI*2); ctx.fill();
    });
    ctx.globalAlpha=1;
  }
}

let PS=null;

// ══════════════════════════════════════════════
// SCENE DATA
// ══════════════════════════════════════════════
const CH_SCENE={
  1:{bg:'radial-gradient(ellipse at 50% 100%,#2a0e00 0%,#130700 40%,#060300 100%)',
     ambCol:'#f97316',stars:false,name:'Grand Library — Ruins'},
  2:{bg:'radial-gradient(ellipse at 50% 100%,#00050f 0%,#010510 50%,#000408 100%)',
     ambCol:'#3b82f6',stars:true, name:'Shadow Forest'},
  3:{bg:'radial-gradient(ellipse at 50% 0%,#0e0520 0%,#06030e 50%,#030208 100%)',
     ambCol:'#818cf8',stars:true, name:'The Chaos Peaks'},
  4:{bg:'radial-gradient(ellipse at 50% 50%,#001a08 0%,#000f04 50%,#000703 100%)',
     ambCol:'#4ade80',stars:false,name:'The Grand Archive'},
};

const OUTCOMES={
  0:"The armory's full inventory floods the terminal. Every item, every column — visible at last.",
  1:"Names and types only. The data bows. Your mentor nods from the shadows.",
  2:"Six weapons surface. The war council studies them in silence.",
  3:"The Blind Archivist dissolves into swirling data-dust. The vault door swings open.",
  4:"Strong items glow amber. The weak ones dim and fade.",
  5:"The legendary items rise, wrapped in golden light.",
  6:"Two seals flare and lock together. The forge accepts the worthy.",
  7:"The gate clicks open. Either key was enough.",
  8:"The Shadow Gatekeeper shatters into fragments of dark data. Chapter Three begins.",
  9:"The items reorder themselves — strongest first. Chaos surrenders to ORDER.",
  10:"Three items highlighted in white. The forge master grabs them and sprints.",
  11:"The Chaos Titan pauses, studies the ranked list, then slowly sits. Calmed.",
  12:"A number blinks on the terminal: 12. The full census of the armory.",
  13:"90 blazes at the top. 0 sits at the bottom. The extremes revealed.",
  14:"Weapons: 4. Armor: 4. Consumables: 4. The council has its report.",
  15:"The Archmage's dark armor cracks. Light pours through every fracture. The library breathes again — restored.",
};

const BOSS_IDS={3:1,8:2,11:3,15:4};

// ══════════════════════════════════════════════
// SCENE MANAGEMENT
// ══════════════════════════════════════════════
function sceneInit(){
  PS=new Particles(document.getElementById('sc-canvas'));
  buildStars();
}

function buildStars(){
  const el=document.getElementById('sc-stars');
  el.innerHTML='';
  for(let i=0;i<60;i++){
    const s=document.createElement('div');
    s.className='scene-star';
    const size=.8+Math.random()*1.8;
    s.style.cssText=`width:${size}px;height:${size}px;left:${Math.random()*100}%;top:${Math.random()*60}%;--d:${2+Math.random()*4}s;--delay:${Math.random()*4}s;opacity:.05`;
    el.appendChild(s);
  }
}

function sceneSet(m){
  const ch=CH_SCENE[m.ch]||CH_SCENE[1];
  const isBoss=!!m.boss;
  // background
  document.getElementById('sc-bg').style.background=isBoss
    ? `radial-gradient(ellipse at 50% 50%,${m.color}99 0%,#000 70%)`
    : ch.bg;
  // stars visible only for relevant chapters
  document.getElementById('sc-stars').style.display=ch.stars?'block':'none';
  // ambient particle colour
  if(PS) PS.ambCol=isBoss?m.glow:ch.ambCol;
  // chapter badge
  document.getElementById('sc-ch').innerText=`Ch.${m.ch}: ${ch.name}`;
  // portrait
  document.getElementById('sc-icon').setAttribute('icon','game-icons:'+m.icon);
  document.getElementById('sc-icon').style.color=isBoss?m.glow:'#6b5a4a';
  document.getElementById('sc-label').innerText=m.title;
  document.getElementById('sc-ring').className='scene-ring '+(isBoss?'boss':'idle');
  document.getElementById('sc-status').innerText=isBoss?'⚔ Boss Awaits…':'Quest Active';
  document.getElementById('sc-status').style.color=isBoss?'#ef4444':'#57534e';
  // boss HP pips
  const hpEl=document.getElementById('sc-hp');
  if(isBoss){
    hpEl.style.display='block';
    sceneHpRefresh(m);
  } else {
    hpEl.style.display='none';
  }
  // clear overlay
  const ov=document.getElementById('sc-overlay');
  ov.classList.remove('show'); ov.innerHTML='';
}

function sceneHpRefresh(m){
  if(!m||!m.boss)return;
  const maxHp=bossMax[m.id]||m.hp||3;
  const curHp=bossHp[m.id]!==undefined?bossHp[m.id]:maxHp;
  document.getElementById('sc-hp-fg').style.width=Math.max(0,(curHp/maxHp)*100)+'%';
  let pips='';
  for(let i=0;i<maxHp;i++) pips+=`<div class="pip ${i<curHp?'on':''}"></div>`;
  document.getElementById('sc-hp-pips').innerHTML=pips;
}

function sceneVictory(m){
  const isBoss=!!m.boss;
  const ring=document.getElementById('sc-ring');
  ring.className='scene-ring '+(isBoss?'boss-dead':'victory');
  document.getElementById('sc-icon').style.color='#fbbf24';
  document.getElementById('sc-status').innerText=isBoss?'💀 Defeated!':'✓ Complete!';
  document.getElementById('sc-status').style.color=isBoss?'#f87171':'#4ade80';
  // particle burst from centre of ring
  const cx=PS.w*.5, cy=PS.h*.42;
  if(isBoss){
    PS.burst(cx,cy,'#ef4444',80,14);
    setTimeout(()=>PS.burst(cx,cy,'#fbbf24',60,11),150);
    setTimeout(()=>PS.burst(cx,cy,'#f97316',40,9),300);
    setTimeout(()=>PS.ring(cx,cy,'#fbbf24',36),450);
    setTimeout(()=>PS.burst(cx,cy,'#ffffff',30,7),550);
  } else {
    PS.burst(cx,cy,'#fbbf24',55,10);
    setTimeout(()=>PS.burst(cx,cy,'#f97316',30,7),200);
    setTimeout(()=>PS.burst(cx,cy,'#ffffff',20,5),380);
  }
  // overlay
  if(isBoss){
    const chNum=m.ch;
    const ov=document.getElementById('sc-overlay');
    ov.innerHTML=`
      <div style="text-align:center;padding:12px">
        <div style="font-family:'Cinzel',serif;font-size:9px;letter-spacing:.15em;color:#ef4444;text-transform:uppercase;margin-bottom:6px">Boss Slain</div>
        <div style="font-family:'Cinzel',serif;font-size:17px;color:#fbbf24;font-weight:700;line-height:1.2">${m.title}</div>
        <div style="font-size:10px;color:#9ca3af;margin-top:8px">Chapter ${chNum} Complete</div>
      </div>`;
    ov.style.background='radial-gradient(ellipse at center,rgba(239,68,68,.18) 0%,rgba(0,0,0,.75) 100%)';
    ov.classList.add('show');
    setTimeout(()=>ov.classList.remove('show'),3800);
  }
}

function sceneWrong(m){
  const ring=document.getElementById('sc-ring');
  ring.style.animation='none';
  setTimeout(()=>{ring.style.animation='';},50);
  // small red burst
  const cx=PS.w*.5, cy=PS.h*.42;
  PS.burst(cx,cy,'#ef4444',18,5);
}

function sceneCasting(){
  document.getElementById('sc-status').innerText='Casting…';
  document.getElementById('sc-status').style.color='#60a5fa';
  document.getElementById('sc-ring').className='scene-ring active';
  document.getElementById('sc-icon').style.color='#60a5fa';
}

// ══════════════════════════════════════════════
// STORY FEED
// ══════════════════════════════════════════════
function sfAdd(m){
  const log=document.getElementById('sf-log');
  const ph=log.querySelector('[data-placeholder]');
  if(ph)ph.remove();
  const isBoss=!!m.boss;
  const el=document.createElement('div');
  el.className='sf-entry';
  el.innerHTML=`<div class="sf-icon">${ic('game-icons:'+m.icon,16,isBoss?'#f87171':'#fbbf24')}</div>
  <div><div class="sf-title${isBoss?' boss-t':''}">${m.title}</div>
  <div class="sf-out">${OUTCOMES[m.id]||m.story||''}</div></div>`;
  log.prepend(el);
  requestAnimationFrame(()=>el.classList.add('in'));
}

init();
</script>
</body></html>"""

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
