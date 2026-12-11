import json, random
random.seed(8)
# Jumia-style departments -> (product type, emoji, min KES, max KES, colour1, colour2, description)
C = {
"Phones & Tablets":[("Smartphone","📱",6000,60000,"#0ea5e9","#8b5cf6","Dual SIM, clean screen, charger included."),("Tablet","📲",8000,35000,"#6366f1","#f472b6","Great for notes and reading."),("Phone Case","🛡️",200,900,"#0891b2","#a5b4fc","Strong shock-proof cover."),("Power Bank","🔋",800,3500,"#0369a1","#4ade80","Fast charging, 10000mAh."),("Screen Protector","📱",150,600,"#1d4ed8","#67e8f9","Tempered glass, easy to fit."),("Feature Phone","☎️",1200,3500,"#334155","#38bdf8","Long battery life.")],
"Electronics":[("Bluetooth Speaker","🔊",1200,8000,"#7c3aed","#22d3ee","Loud clear sound, long battery."),("Earphones","🎧",500,5000,"#2563eb","#a78bfa","Comfortable, good bass."),("Smart TV 32 inch","📺",14000,28000,"#1e293b","#38bdf8","HD display with built-in apps."),("Home Theatre System","📻",6000,22000,"#475569","#f43f5e","Strong bass, remote included."),("Smart Watch","⌚",2000,9000,"#7e22ce","#f0abfc","Tracks steps and sleep."),("Digital Camera","📷",8000,30000,"#1e293b","#f43f5e","Takes sharp photos.")],
"Computing":[("Laptop","💻",18000,90000,"#4f46e5","#06b6d4","Runs fast, charger included."),("Wireless Mouse","🖱️",400,1800,"#4338ca","#67e8f9","Smooth, USB receiver included."),("Flash Disk","💾",400,2500,"#1d4ed8","#34d399","Fast transfer speeds."),("Laptop Bag","💼",900,3500,"#0f766e","#99f6e4","Padded, fits 15.6 inch laptops."),("Keyboard","⌨️",700,3000,"#3730a3","#a5b4fc","Full size, quiet keys."),("External Hard Drive","🗄️",4500,12000,"#334155","#60a5fa","1TB, USB 3.0.")],
"Fashion":[("Sneakers","👟",1200,6000,"#db2777","#fda4af","Comfortable for daily wear."),("Jacket","🧥",900,4500,"#1d4ed8","#38bdf8","Warm and stylish."),("Jeans","👖",600,2800,"#1e40af","#60a5fa","Good fit, no tears."),("Backpack","🎒",800,3500,"#0d9488","#5eead4","Strong zips, many pockets."),("Dress","👗",700,3500,"#c026d3","#f9a8d4","Light and stylish."),("Official Shoes","👞",1200,4500,"#78350f","#d6a461","Polished, good for presentations."),("Wrist Watch","⌚",700,4000,"#92400e","#fcd34d","Stainless steel strap.")],
"Home & Kitchen":[("Electric Kettle","☕",700,2500,"#dc2626","#fb923c","Boils fast, works perfectly."),("Cooking Set","🥘",900,4500,"#ea580c","#fde047","Sufuria set with lids."),("Bedding Set","🛏️",1500,5500,"#ec4899","#f97316","Soft cotton, fits a single bed."),("Curtains","🪟",500,2200,"#a21caf","#f0abfc","Fits a standard window."),("Dinner Set","🍽️",1500,6000,"#0369a1","#7dd3fc","24 pieces, strong and clean."),("Study Table","🪑",2500,8000,"#b45309","#fbbf24","Sturdy wooden table.")],
"Appliances":[("Microwave","📻",5500,14000,"#334155","#fb7185","Works well, 20L."),("Two-Plate Cooker","🍳",1800,5000,"#475569","#f43f5e","Both plates work."),("Mini Fridge","🧊",12000,28000,"#0e7490","#a5f3fc","Quiet and energy saving."),("Blender","🥤",1800,6000,"#16a34a","#bef264","Strong motor, 1.5L jug."),("Iron Box","🧺",700,2500,"#b91c1c","#fca5a5","Heats evenly."),("Standing Fan","🌀",1800,5000,"#0f766e","#99f6e4","Quiet and powerful.")],
"Health & Beauty":[("Hair Dryer","💇",900,3500,"#be185d","#f9a8d4","Two speed settings."),("Perfume","🧴",800,6000,"#7e22ce","#f0abfc","Long lasting scent."),("Shaving Kit","🪒",600,2500,"#0f766e","#5eead4","Trimmer with 4 combs."),("Skin Care Set","🧼",900,4000,"#db2777","#fecdd3","Face wash, toner and cream."),("Makeup Kit","💄",1000,5000,"#e11d48","#fda4af","Complete set, barely used."),("Digital Thermometer","🌡️",300,1200,"#0284c7","#bae6fd","Quick and accurate.")],
"Sporting Goods":[("Football","⚽",500,2200,"#0f766e","#a3e635","Match quality."),("Mountain Bicycle","🚲",6000,18000,"#16a34a","#22d3ee","Smooth gears, strong brakes."),("Gym Dumbbells","🏋️",800,4000,"#b91c1c","#fdba74","Pair, cast iron."),("Yoga Mat","🧘",500,2000,"#7c3aed","#5eead4","Non-slip, thick."),("Running Shoes","🏃",1500,6000,"#2563eb","#4ade80","Light and comfortable."),("Basketball","🏀",600,2200,"#ea580c","#fdba74","Good grip.")],
"Books & Stationery":[("Textbook","📘",300,3500,"#f59e0b","#ef4444","Few highlights, no torn pages."),("Revision Notes","📝",150,800,"#10b981","#84cc16","Neat and complete."),("Scientific Calculator","🧮",800,2800,"#0f766e","#38bdf8","Allowed in exams."),("Notebook Pack","📒",200,900,"#ca8a04","#fde68a","Pack of 6, A4."),("Dictionary","📚",300,1500,"#d97706","#fcd34d","Oxford, hardcover."),("Art Set","🎨",500,2500,"#db2777","#fde047","Brushes, paints and canvas.")],
"Gaming":[("Game Controller","🎮",1200,6000,"#4f46e5","#a78bfa","Wireless, works perfectly."),("Gaming Headset","🎧",1500,6500,"#1e293b","#f43f5e","Clear mic, comfortable."),("Gaming Console","🕹️",18000,55000,"#1d4ed8","#06b6d4","With two controllers."),("Gaming Mouse","🖱️",900,3500,"#7c3aed","#f472b6","RGB lights, adjustable DPI."),("Mouse Pad","🟦",300,1200,"#0891b2","#c4b5fd","Large non-slip pad."),("Game CD","💿",800,3500,"#334155","#fbbf24","Works perfectly, no scratches.")]
}
ADJ = ["","","","Neat ","Clean ","Almost new ","Strong ","Original ","Quality ","Affordable "]
NOTE = ["", " Price slightly negotiable.", " Pick up from main gate.", " Selling because I am graduating.", " Hostel delivery possible.", " Serious buyers only.", " Used for one semester."]
COND = ["New","Used - Good","Used - Good","Used - Fair"]
NAMES = ["Brian","Faith","Kevin","Mary","Peter","Grace","Alex","Linda","Samuel","Dorcas","Victor","Ian","Esther","Dennis","Joyce","Collins","Winnie","Felix","Mercy","Eric","Naomi","Oscar","Beatrice","Kennedy","Lilian","Moses","Ruth","Patrick","Janet","Isaac"]
INIT = "ABCDEFGHJKMNOPRSTW"
cats = list(C)
items = []; seen = set(); i = 0
TOTAL = 10000                      # change this number to make more or fewer items
SUFFIX = ['','','','',' (Set A)',' (Set B)',' (Large)',' (Small)',' (Black)',' (Blue)',' (Red)',' (Grey)',' Pro',' Lite',' Plus',' 2nd Edition',' X1',' S2',' 2024',' 2025']
while len(items) < TOTAL:
    cat = cats[i % len(cats)]; i += 1
    name, emo, lo, hi, c1, c2, desc = random.choice(C[cat])
    title = random.choice(ADJ) + name + random.choice(SUFFIX)   # titles may repeat, ids never do
    price = round(random.randint(lo, hi) / 50) * 50 or lo
    items.append({"id": len(items) + 1, "title": title, "category": cat, "price": price,
      "condition": random.choice(COND), "seller": "%s %s." % (random.choice(NAMES), random.choice(INIT)),
      "phone": "07%s" % random.randint(10000000, 99999999), "desc": desc + random.choice(NOTE),
      "emoji": emo, "c1": c1, "c2": c2})
json.dump(items, open("data/items.json", "w"), ensure_ascii=False, separators=(",", ":"))
print(len(items), len({x["id"] for x in items}))
