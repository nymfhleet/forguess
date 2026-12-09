# ---------------------------------------------------------------------------
# word_expansion.py — Forguess Expanded Word Library & Answer Equivalence Engine
#
# Dynamically merged into engine["clues"] AFTER data/meta.json signature checks,
# so zero setup_data.py re-run is required! Every new word is filtered against
# the active GloVe vocabulary (w2i) so only 100%-scored words are activated.
# ---------------------------------------------------------------------------

# ===========================================================================
# 1. BRITISH <-> AMERICAN SPELLING EQUIVALENTS (normalized cleanly to canonical form)
# ===========================================================================
SPELLING_MAP = {
    "colour": "color", "colours": "colors",
    "flavour": "flavor", "flavours": "flavors",
    "armour": "armor", "armours": "armors",
    "harbour": "harbor", "harbours": "harbors",
    "neighbour": "neighbor", "neighbours": "neighbors",
    "humour": "humor", "honour": "honor", "valour": "valor",
    "vigour": "vigor", "splendour": "splendor", "odour": "odor",
    "rumour": "rumor", "tumour": "tumor", "savour": "savor",
    "favour": "favor", "favourite": "favorite",
    "grey": "gray",
    "centre": "center", "centres": "centers",
    "theatre": "theater", "theatres": "theaters",
    "metre": "meter", "metres": "meters",
    "litre": "liter", "litres": "liters",
    "fibre": "fiber", "lustre": "luster", "sombre": "somber",
    "spectre": "specter", "sceptre": "scepter", "sabre": "saber",
    "jewellery": "jewelry",
    "pyjamas": "pajamas", "pyjama": "pajama",
    "moustache": "mustache", "moustaches": "mustaches",
    "ax": "axe",
    "doughnut": "donut", "doughnuts": "donuts",
    "catalogue": "catalog", "dialogue": "dialog", "prologue": "prolog",
    "programme": "program", "plough": "plow", "tyre": "tire", "tyres": "tires",
    "aeroplane": "airplane", "aeroplanes": "airplanes",
    "aluminium": "aluminum", "sulphur": "sulfur",
    "cheque": "check", "sceptic": "skeptic", "sceptical": "skeptical",
    "travelling": "traveling", "travelled": "traveled", "traveller": "traveler",
    "marvellous": "marvelous", "woollen": "woolen",
    "defence": "defense", "offence": "offense", "licence": "license",
    "practise": "practice", "analyse": "analyze", "organise": "organize",
    "realise": "realize", "recognise": "recognize", "apologise": "apologize",
    "criticise": "criticize", "emphasise": "emphasize", "memorise": "memorize",
    "minimise": "minimize", "maximise": "maximize", "visualise": "visualize",
    "cosy": "cozy", "cozy": "cozy",
    "yoghurt": "yogurt", "yoghourt": "yogurt",
    "omelette": "omelet", "cacao": "cocoa",
    "whisky": "whiskey", "barbeque": "barbecue", "bbq": "barbecue",
    "chilli": "chili", "chili": "chili",
    "donut": "donut",
    "artefact": "artifact", "artifact": "artifact",
    "manoeuvre": "maneuver", "manoeuvres": "maneuvers",
    "mould": "mold", "moult": "molt", "smoulder": "smolder",
}

LEADING_ARTICLES = ("the ", "a ", "an ")

# ===========================================================================
# 2. BIDIRECTIONAL ANSWER SYNONYM / SHORTHAND GROUPS
# ===========================================================================
ANSWER_SYNONYM_GROUPS = [
    # Vehicles & Transport
    {"bicycle", "bike", "cycle", "pushbike"},
    {"motorcycle", "motorbike", "moped"},
    {"automobile", "car", "auto", "sedan"},
    {"airplane", "plane", "aeroplane", "aircraft", "jet"},
    {"helicopter", "chopper", "heli"},
    {"submarine", "sub", "uboat"},
    {"locomotive", "train"},
    {"tram", "streetcar", "trolley"},
    {"cab", "taxi", "taxicab"},
    {"truck", "lorry", "pickup"},
    {"yacht", "sailboat"},
    {"canoe", "kayak"},
    {"sled", "sledge", "toboggan"},
    {"wagon", "cart", "carriage"},
    {"skateboard", "board"},
    {"tractor", "harvester"},
    {"ambulance", "medic"},

    # Everyday Gadgets, Home & Tools
    {"refrigerator", "fridge", "icebox"},
    {"television", "tv", "telly"},
    {"telephone", "phone", "handset"},
    {"smartphone", "cellphone", "mobile"},
    {"computer", "pc", "desktop"},
    {"laptop", "notebook"},
    {"microphone", "mic", "mike"},
    {"photograph", "photo", "pic", "picture", "snapshot"},
    {"calculator", "calc"},
    {"eyeglasses", "glasses", "spectacles", "specs"},
    {"sunglasses", "shades"},
    {"wristwatch", "watch", "timepiece"},
    {"flashlight", "torch"},
    {"elevator", "lift"},
    {"faucet", "tap", "spigot"},
    {"umbrella", "brolly", "parasol"},
    {"backpack", "rucksack", "knapsack", "bookbag"},
    {"suitcase", "luggage", "baggage"},
    {"handbag", "purse", "satchel"},
    {"wallet", "billfold"},
    {"sofa", "couch", "settee", "loveseat"},
    {"pillow", "cushion"},
    {"carpet", "rug"},
    {"blanket", "quilt", "comforter", "duvet"},
    {"wardrobe", "closet", "armoire", "cupboard"},
    {"cabinet", "cupboard"},
    {"cellar", "basement"},
    {"attic", "loft", "garret"},
    {"porch", "veranda", "patio", "balcony"},
    {"corridor", "hallway", "hall"},
    {"stove", "cooker", "range"},
    {"skillet", "pan", "frying pan"},
    {"kettle", "teakettle", "teapot"},
    {"napkin", "serviette"},
    {"trash", "garbage", "rubbish"},
    {"sidewalk", "pavement", "footpath"},
    {"wrench", "spanner"},
    {"hammer", "mallet"},
    {"axe", "ax", "hatchet"},
    {"scissors", "shears"},
    {"lantern", "lamp"},
    {"candle", "taper"},
    {"mirror", "looking glass"},
    {"calendar", "almanac"},
    {"magnifying glass", "magnifier", "loupe"},
    {"thermometer", "temperature gauge"},
    {"stopwatch", "chronometer", "timer"},
    {"binoculars", "field glasses"},
    {"megaphone", "bullhorn"},

    # Clothing & Fabrics
    {"sweater", "jumper", "pullover", "cardigan"},
    {"sneakers", "trainers", "runners", "kicks"},
    {"trousers", "pants", "slacks"},
    {"jeans", "denim"},
    {"tuxedo", "tux"},
    {"overcoat", "coat", "trenchcoat"},
    {"jacket", "blazer", "windbreaker"},
    {"hoodie", "sweatshirt"},
    {"pajamas", "pyjamas", "pjs"},
    {"necktie", "tie", "cravat"},
    {"scarf", "muffler", "shawl"},
    {"mittens", "gloves"},
    {"sandals", "flip flops", "slippers"},
    {"cap", "hat", "beanie"},
    {"apron", "smock"},
    {"kimono", "robe"},

    # Musical Instruments
    {"saxophone", "sax"},
    {"harmonica", "mouth organ"},
    {"accordion", "concertina"},
    {"violin", "fiddle"},
    {"ukulele", "uke"},
    {"percussion", "drums"},
    {"xylophone", "marimba"},
    {"keyboard", "synthesizer", "synth"},

    # Animals & Nature
    {"hippopotamus", "hippo"},
    {"rhinoceros", "rhino"},
    {"crocodile", "croc"},
    {"alligator", "gator"},
    {"chimpanzee", "chimp"},
    {"orangutan", "orang"},
    {"kangaroo", "roo"},
    {"porcupine", "hedgehog"},
    {"tortoise", "turtle"},
    {"hare", "rabbit", "bunny"},
    {"hound", "dog", "canine"},
    {"feline", "cat", "kitty"},
    {"stallion", "horse", "steed", "mustang"},
    {"serpent", "snake", "viper"},
    {"shrimp", "prawn"},
    {"orca", "killer whale"},
    {"butterfly", "moth"},
    {"firefly", "lightning bug", "glowworm"},
    {"ladybug", "ladybird"},
    {"grasshopper", "locust"},
    {"autumn", "fall"},
    {"woods", "forest", "woodland"},
    {"brook", "stream", "creek"},
    {"ocean", "sea"},
    {"summit", "peak", "mountaintop"},
    {"canyon", "gorge", "ravine"},
    {"cavern", "cave", "grotto"},
    {"hurricane", "typhoon", "cyclone"},
    {"tornado", "twister", "whirlwind"},
    {"blizzard", "snowstorm"},
    {"tempest", "storm", "gale"},
    {"breeze", "wind", "gust"},
    {"fog", "mist", "haze"},
    {"aurora", "northern lights"},

    # Food & Drink
    {"donut", "doughnut"},
    {"cookie", "biscuit"},
    {"candy", "sweets", "confection"},
    {"soda", "pop", "cola", "soft drink"},
    {"eggplant", "aubergine"},
    {"zucchini", "courgette"},
    {"cilantro", "coriander"},
    {"scallion", "green onion", "spring onion"},
    {"bell pepper", "capsicum"},
    {"fries", "french fries", "chips"},
    {"hamburger", "burger"},
    {"hotdog", "hot dog", "frankfurter"},
    {"sandwich", "sub", "hoagie"},
    {"pancake", "flapjack", "hotcake"},
    {"espresso", "coffee", "java"},
    {"cocoa", "hot chocolate"},
    {"gelato", "ice cream"},
    {"tangerine", "mandarin", "clementine"},
    {"cantaloupe", "melon", "muskmelon"},
    {"garbanzo", "chickpea"},
    {"peanut", "groundnut"},

    # People, Roles & Places
    {"doctor", "physician", "doc", "medic"},
    {"lawyer", "attorney", "barrister", "solicitor"},
    {"chef", "cook", "culinarian"},
    {"firefighter", "fireman"},
    {"policeman", "police officer", "cop", "constable"},
    {"astronaut", "cosmonaut", "spaceman"},
    {"blacksmith", "smith", "forgemaster"},
    {"magician", "illusionist", "conjurer", "wizard"},
    {"detective", "investigator", "sleuth"},
    {"journalist", "reporter"},
    {"merchant", "trader", "shopkeeper"},
    {"captain", "skipper"},
    {"monarch", "king", "queen", "sovereign"},
    {"gymnasium", "gym"},
    {"laboratory", "lab"},
    {"cinema", "movie theater", "theater", "theatre"},
    {"university", "college", "campus"},
    {"library", "archive"},
    {"pharmacy", "drugstore", "chemist", "apothecary"},
    {"cemetery", "graveyard"},
    {"fortress", "citadel", "stronghold", "castle"},
    {"labyrinth", "maze"},
    {"harbor", "port", "marina"},
    {"tavern", "pub", "inn"},

    # Geography & Countries
    {"united states", "usa", "us", "america"},
    {"united kingdom", "uk", "britain", "great britain", "england"},
    {"netherlands", "holland"},
    {"earth", "globe", "world"},
    {"sahara", "sahara desert"},
    {"everest", "mount everest", "mt everest"},
    {"kilimanjaro", "mount kilimanjaro"},
    {"fuji", "mount fuji", "mt fuji"},

    # Verbs, Adjectives & Emotions
    {"joy", "happiness", "delight", "bliss", "gladness"},
    {"anger", "fury", "rage", "wrath"},
    {"fear", "terror", "fright", "dread"},
    {"sadness", "sorrow", "grief", "melancholy"},
    {"courage", "bravery", "valor"},
    {"envy", "jealousy"},
    {"wonder", "awe", "amazement"},
    {"tranquil", "serene", "calm", "peaceful", "placid"},
    {"swift", "fast", "rapid", "speedy", "quick"},
    {"ancient", "antique", "archaic"},
    {"fragile", "delicate", "brittle"},
    {"clever", "smart", "intelligent", "bright"},
    {"brave", "courageous", "valiant", "fearless"},
    {"timid", "shy", "bashful"},
    {"huge", "enormous", "gigantic", "massive", "colossal"},
    {"tiny", "miniature", "minuscule", "petite"},
    {"radiant", "luminous", "glowing", "brilliant"},
    {"gloomy", "dreary", "bleak", "somber"},
    {"nimble", "agile", "lithe"},
    {"stubborn", "obstinate", "headstrong"},
    {"scarce", "rare", "sparse"},
    {"abundant", "plentiful", "ample"},
    {"transparent", "clear", "translucent"},
    {"sprint", "dash", "bolt"},
    {"leap", "jump", "bound", "vault"},
    {"whisper", "murmur", "mutter"},
    {"giggle", "chuckle", "snicker"},
    {"slumber", "sleep", "doze", "nap"},
    {"wander", "roam", "stroll", "ramble"},
    {"ponder", "contemplate", "muse", "reflect"},
    {"sculpt", "carve", "chisel"},
    {"vanish", "disappear", "fade"},
    {"shatter", "smash", "splinter"},
    {"ignite", "kindle", "spark"},
    {"soar", "glide", "swoop"},

    # Sports & Games
    {"soccer", "football"},
    {"ping pong", "table tennis"},

    # Pop Culture, Movies, TV, Heroes, Games, Anime & Music Aliases (Chunk 2)
    {"spider man", "spiderman", "spidey", "peter parker"},
    {"iron man", "ironman", "tony stark"},
    {"batman", "bruce wayne", "dark knight"},
    {"superman", "clark kent"},
    {"wonder woman", "diana prince"},
    {"black panther", "tchalla"},
    {"darth vader", "vader", "anakin skywalker"},
    {"harry potter", "potter"},
    {"sherlock holmes", "sherlock"},
    {"spongebob", "sponge bob", "spongebob squarepants"},
    {"luffy", "monkey d luffy"},
    {"gojo", "satoru gojo"},
    {"tanjiro", "tanjiro kamado"},
    {"naruto", "naruto uzumaki"},
    {"goku", "son goku"},
    {"lord of the rings", "lotr"},
    {"game of thrones", "got"},
    {"the matrix", "matrix"},
    {"the godfather", "godfather"},
    {"the office", "office"},
    {"the mandalorian", "mandalorian", "mando"},
    {"lion king", "the lion king"},
    {"hunger games", "the hunger games"},
    {"grand theft auto", "gta"},
    {"league of legends", "lol", "league"},
    {"mobile legends", "mlbb", "ml"},
    {"counter strike", "csgo", "cs"},
    {"call of duty", "cod"},
    {"legend of zelda", "zelda", "the legend of zelda"},
    {"super mario", "mario", "super mario bros"},
    {"pacman", "pac man"},
    {"pokemon", "pocket monsters"},
    {"genshin impact", "genshin"},
    {"animal crossing", "acnh"},
    {"stardew valley", "stardew"},
    {"god of war", "gow"},
    {"the beatles", "beatles"},
    {"elvis presley", "elvis"},
    {"michael jackson", "mj"},
    {"the weeknd", "weeknd"},
    {"bts", "bangtan", "bangtan boys"},
    {"blackpink", "black pink"},
    {"one piece", "onepiece"},
    {"dragon ball", "dragonball", "dbz", "dragon ball z"},
    {"attack on titan", "aot", "shingeki no kyojin"},
    {"demon slayer", "kimetsu no yaiba"},
    {"jujutsu kaisen", "jjk"},
    {"my hero academia", "mha", "boku no hero"},
    {"fullmetal alchemist", "fma", "fmab"},
    {"solo leveling", "sung jinwoo"},
    {"the last airbender", "avatar the last airbender", "atla"},
    {"rick and morty", "rick morty"},
    {"lightsaber", "light saber"},
    {"pokeball", "poke ball"},
    {"death star", "deathstar"},
    {"infinity gauntlet", "thanos gauntlet"},
    {"mjolnir", "thor hammer"},
    {"bikini bottom", "bikinibottom"},
    {"middle earth", "middleearth"},
    {"tiktok", "tik tok"},
    {"youtube", "you tube"},
]

_SYNONYM_LOOKUP = {}


def _canonical_token(tok: str) -> str:
    t = (tok or "").strip().lower()
    return SPELLING_MAP.get(t, t)


def canonical_phrase(text: str) -> str:
    cleaned = "".join(ch if (ch.isalpha() or ch in " -") else " " for ch in (text or "").lower())
    norm = " ".join(cleaned.replace("-", " ").split())
    for art in LEADING_ARTICLES:
        if norm.startswith(art) and len(norm) > len(art) + 1:
            norm = norm[len(art):].strip()
            break
    if not norm:
        return ""
    toks = [_canonical_token(t) for t in norm.split()]
    return " ".join(toks)


def _simple_forms(w: str) -> set:
    forms = {w, w + "s", w + "es"}
    if w.endswith("y") and len(w) > 2:
        forms.add(w[:-1] + "ies")
    if w.endswith("ies") and len(w) > 3:
        forms.add(w[:-3] + "y")
    if w.endswith("es") and len(w) > 3:
        forms.add(w[:-2])
    if w.endswith("s") and len(w) > 2 and not w.endswith(("ss", "us", "is")):
        forms.add(w[:-1])
    return forms


def _init_synonym_index() -> None:
    for grp in ANSWER_SYNONYM_GROUPS:
        canon_grp = {canonical_phrase(x) for x in grp if canonical_phrase(x)}
        for item in canon_grp:
            existing = _SYNONYM_LOOKUP.setdefault(item, set())
            existing |= canon_grp


_init_synonym_index()


def aliases_for(target: str) -> set:
    ct = canonical_phrase(target)
    if not ct:
        return set()
    out = {ct}
    if ct in _SYNONYM_LOOKUP:
        out |= _SYNONYM_LOOKUP[ct]
    for f in _simple_forms(ct):
        if f in _SYNONYM_LOOKUP:
            out |= _SYNONYM_LOOKUP[f]
    return out


def is_equivalent_answer(guess: str, target: str, base_same_fn=None, stems_fn=None) -> bool:
    if not guess or not target:
        return False
    if base_same_fn and base_same_fn(guess, target):
        return True

    cg = canonical_phrase(guess)
    ct = canonical_phrase(target)
    if not cg or not ct:
        return False
    if cg == ct or cg.replace(" ", "") == ct.replace(" ", ""):
        return True
    if base_same_fn and base_same_fn(cg, ct):
        return True

    t_aliases = aliases_for(ct)
    g_forms = {cg, cg.replace(" ", "")}
    if " " not in cg:
        g_forms |= _simple_forms(cg)
    for gf in g_forms:
        if gf in t_aliases:
            return True
        if base_same_fn and any(base_same_fn(gf, al) for al in t_aliases):
            return True

    if stems_fn and " " not in cg and " " not in ct and len(cg) >= 4 and len(ct) >= 4:
        sg = stems_fn(cg)
        st = stems_fn(ct)
        if sg and st and (sg & st):
            if any(len(x) >= 4 for x in (sg & st)):
                return True
    return False


# ===========================================================================
# 3. EXPANDED CURATED WORD LIBRARY (329 NEW TARGETS ACROSS 37 CATEGORIES)
# ===========================================================================
EXTRA_CLUES = [
    {
        "category": "A country",
        "level": 1,
        "targets": {
            "iceland": {
                "clue": "Fire-and-ice island of geysers and black sands",
                "desc": ["geysers", "glaciers", "nordic", "volcanic", "reykjavik"],
                "core": ["geothermal", "waterfall", "aurora", "island", "viking"],
                "loose": ["cold", "lagoon", "moss", "atlantic", "steam"],
            },
            "morocco": {
                "clue": "North African kingdom of vibrant souks and Sahara dunes",
                "desc": ["marrakesh", "sahara", "spices", "bazaar", "atlas"],
                "core": ["desert", "lantern", "mint", "mosaic", "camel"],
                "loose": ["sand", "arch", "carpet", "casablanca", "tagine"],
            },
            "peru": {
                "clue": "Andean nation cradling ancient cloud-top ruins",
                "desc": ["andes", "inca", "llama", "alpaca", "lima"],
                "core": ["mountain", "ruins", "highland", "gold", "terrace"],
                "loose": ["flute", "poncho", "canyon", "amazon", "temple"],
            },
            "portugal": {
                "clue": "Atlantic coast nation of tiled streets and sea explorers",
                "desc": ["lisbon", "atlantic", "tiles", "explorers", "fado"],
                "core": ["coast", "harbor", "wine", "sailor", "tram"],
                "loose": ["cliff", "sardine", "guitar", "castle", "ocean"],
            },
            "switzerland": {
                "clue": "Alpine homeland of precision watches and snowy peaks",
                "desc": ["alps", "watches", "chocolate", "neutral", "zurich"],
                "core": ["cheese", "mountain", "clock", "bank", "chalet"],
                "loose": ["snow", "train", "fondue", "lake", "glacier"],
            },
            "vietnam": {
                "clue": "Southeast Asian curve of emerald bays and noodle broth",
                "desc": ["hanoi", "mekong", "pho", "lantern", "bamboo"],
                "core": ["rice", "bay", "river", "dragon", "conical"],
                "loose": ["coffee", "motorbike", "limestone", "lotus", "market"],
            },
            "kenya": {
                "clue": "East African savanna famous for sweeping wildlife migrations",
                "desc": ["safari", "savanna", "nairobi", "migration", "rift"],
                "core": ["lion", "giraffe", "zebra", "acacia", "plains"],
                "loose": ["marathon", "coffee", "sunset", "elephant", "grassland"],
            },
            "ireland": {
                "clue": "Emerald Atlantic isle of cliffs, folklore, and fiddles",
                "desc": ["emerald", "dublin", "clover", "celtic", "cliffs"],
                "core": ["harp", "green", "rain", "castle", "folklore"],
                "loose": ["sheep", "stew", "fiddle", "mist", "meadow"],
            },
            "thailand": {
                "clue": "Golden-templed land of street markets and tropical islands",
                "desc": ["bangkok", "temples", "curry", "elephant", "tropical"],
                "core": ["silk", "orchid", "lotus", "beach", "spice"],
                "loose": ["boat", "mango", "tuk", "golden", "monsoon"],
            },
            "chile": {
                "clue": "Long slender ribbon stretching from arid desert to glaciers",
                "desc": ["andes", "atacama", "patagonia", "santiago", "pacific"],
                "core": ["coast", "desert", "glacier", "copper", "wine"],
                "loose": ["stargazing", "narrow", "volcano", "penguin", "fjord"],
            },
        },
    },
    {
        "category": "A famous city",
        "level": 2,
        "targets": {
            "venice": {
                "clue": "Floating Italian labyrinth crossed by slender gondolas",
                "desc": ["canals", "gondola", "lagoon", "italy", "masks"],
                "core": ["bridge", "water", "carnival", "piazza", "palace"],
                "loose": ["glass", "boat", "marble", "arch", "romantic"],
            },
            "kyoto": {
                "clue": "Former imperial capital of vermilion gates and bamboo groves",
                "desc": ["shrines", "temples", "bamboo", "geisha", "japan"],
                "core": ["cherry", "tea", "garden", "lantern", "kimono"],
                "loose": ["zen", "maple", "wooden", "pagoda", "silk"],
            },
            "istanbul": {
                "clue": "Strait-straddling metropolis linking Europe and Asia",
                "desc": ["bosphorus", "bazaar", "domes", "turkey", "minarets"],
                "core": ["bridge", "mosque", "spice", "ferry", "strait"],
                "loose": ["carpet", "coffee", "empire", "tulip", "harbor"],
            },
            "prague": {
                "clue": "City of a hundred spires and a medieval astronomical clock",
                "desc": ["spires", "bohemia", "clock", "bridge", "czech"],
                "core": ["castle", "cobblestone", "river", "gothic", "square"],
                "loose": ["marionette", "tower", "amber", "viola", "arch"],
            },
            "sydney": {
                "clue": "Sunlit harbor city crowned by white sail-shaped shells",
                "desc": ["harbor", "opera", "australia", "sails", "bridge"],
                "core": ["beach", "surf", "bay", "ferry", "coast"],
                "loose": ["koala", "sunshine", "concert", "ocean", "shell"],
            },
            "cairo": {
                "clue": "Bustling Nile capital watched over by ancient desert tombs",
                "desc": ["nile", "pyramids", "egypt", "sphinx", "desert"],
                "core": ["pharaoh", "bazaar", "sand", "museum", "papyrus"],
                "loose": ["heat", "camel", "stone", "ancient", "river"],
            },
        },
    },
    {
        "category": "A natural landform",
        "level": 1,
        "targets": {
            "glacier": {
                "clue": "Slow-moving river of compressed blue ice carving valleys",
                "desc": ["ice", "frozen", "arctic", "melting", "valley"],
                "core": ["snow", "cold", "mountain", "iceberg", "polar"],
                "loose": ["blue", "slow", "ridge", "frost", "tundra"],
            },
            "canyon": {
                "clue": "Deep steep-walled gorge carved over millennia by water",
                "desc": ["gorge", "cliff", "river", "red", "steep"],
                "core": ["rock", "valley", "desert", "echo", "ravine"],
                "loose": ["rim", "erosion", "trail", "sandstone", "depth"],
            },
            "archipelago": {
                "clue": "Scattered chain or cluster of islands across open sea",
                "desc": ["islands", "chain", "ocean", "cluster", "sea"],
                "core": ["coast", "reef", "bay", "tropical", "strait"],
                "loose": ["boat", "shore", "lagoon", "volcanic", "map"],
            },
            "oasis": {
                "clue": "Lush green spring offering relief amid endless sand",
                "desc": ["desert", "palm", "water", "spring", "mirage"],
                "core": ["sand", "green", "shade", "pond", "caravan"],
                "loose": ["date", "camel", "relief", "thirst", "refuge"],
            },
            "fjord": {
                "clue": "Narrow sea inlet framed by towering glacial cliffs",
                "desc": ["norway", "inlet", "cliffs", "glacial", "narrow"],
                "core": ["sea", "water", "steep", "mountain", "waterfall"],
                "loose": ["nordic", "deep", "cold", "ship", "valley"],
            },
            "plateau": {
                "clue": "Elevated flat-topped highland rising sharply above plains",
                "desc": ["flat", "highland", "mesa", "elevated", "tableland"],
                "core": ["cliff", "plain", "rock", "altitude", "summit"],
                "loose": ["arid", "horizon", "ridge", "canyon", "slope"],
            },
            "geyser": {
                "clue": "Underground hot spring erupting in towering jets of steam",
                "desc": ["steam", "eruption", "boiling", "thermal", "spring"],
                "core": ["water", "heat", "vent", "pressure", "volcanic"],
                "loose": ["plume", "mineral", "yellowstone", "iceland", "spray"],
            },
        },
    },
    {
        "category": "A mythical or legendary being",
        "level": 1,
        "targets": {
            "phoenix": {
                "clue": "Immortal firebird reborn from its own glowing ashes",
                "desc": ["ashes", "fire", "rebirth", "wings", "immortal"],
                "core": ["flame", "bird", "feather", "rise", "myth"],
                "loose": ["gold", "ember", "crimson", "legend", "flight"],
            },
            "kraken": {
                "clue": "Colossal tentacled sea monster dragging galleons under",
                "desc": ["tentacles", "octopus", "ocean", "ship", "monster"],
                "core": ["deep", "sea", "squid", "sailor", "giant"],
                "loose": ["abyss", "storm", "norse", "anchor", "waves"],
            },
            "pegasus": {
                "clue": "Snow-white winged stallion soaring above ancient Olympus",
                "desc": ["winged", "horse", "flying", "greek", "feathers"],
                "core": ["clouds", "myth", "stallion", "sky", "white"],
                "loose": ["hero", "constellation", "flight", "mane", "hooves"],
            },
            "sphinx": {
                "clue": "Lion-bodied guardian posing deadly riddles to travelers",
                "desc": ["riddle", "lion", "egypt", "guardian", "wings"],
                "core": ["statue", "desert", "mystery", "puzzle", "myth"],
                "loose": ["stone", "pharaoh", "ancient", "gaze", "sand"],
            },
            "centaur": {
                "clue": "Wild archer uniting a human torso with a horse's body",
                "desc": ["horse", "archer", "greek", "hooves", "half"],
                "core": ["bow", "forest", "warrior", "myth", "gallop"],
                "loose": ["stars", "arrow", "mentor", "wild", "spear"],
            },
            "griffin": {
                "clue": "Treasure-guarding beast with an eagle's head and lion's body",
                "desc": ["eagle", "lion", "wings", "beak", "claws"],
                "core": ["gold", "guardian", "crest", "myth", "talons"],
                "loose": ["heraldry", "nest", "feathers", "royal", "sky"],
            },
            "mermaid": {
                "clue": "Enchanting ocean dweller with a shimmering fishtail",
                "desc": ["fishtail", "ocean", "scales", "song", "sea"],
                "core": ["shell", "sailor", "waves", "pearl", "swim"],
                "loose": ["coral", "lagoon", "hair", "rock", "siren"],
            },
            "minotaur": {
                "clue": "Bull-headed beast trapped inside a twisting Cretan maze",
                "desc": ["bull", "maze", "labyrinth", "horns", "crete"],
                "core": ["monster", "thread", "greek", "trap", "beast"],
                "loose": ["corridor", "stone", "shadow", "axe", "hero"],
            },
        },
    },
    {
        "category": "A historical weapon or defense",
        "level": 2,
        "targets": {
            "catapult": {
                "clue": "Timber siege engine hurling boulders across castle walls",
                "desc": ["siege", "boulder", "medieval", "throw", "castle"],
                "core": ["wood", "rope", "launch", "war", "stone"],
                "loose": ["arm", "fortress", "tension", "wheel", "battle"],
            },
            "crossbow": {
                "clue": "Trigger-fired horizontal bow launching heavy steel bolts",
                "desc": ["bolt", "trigger", "bow", "medieval", "aim"],
                "core": ["arrow", "string", "archer", "wood", "steel"],
                "loose": ["hunt", "crank", "range", "sight", "knight"],
            },
            "boomerang": {
                "clue": "Curved throwing blade engineered to arc back to hand",
                "desc": ["curved", "return", "throw", "australia", "wood"],
                "core": ["spin", "flight", "arc", "hunt", "air"],
                "loose": ["wind", "carved", "wing", "catch", "loop"],
            },
            "halberd": {
                "clue": "Long polearm combining an axe blade with a spear spike",
                "desc": ["polearm", "axe", "spear", "guard", "medieval"],
                "core": ["steel", "blade", "pike", "knight", "shaft"],
                "loose": ["armor", "castle", "royal", "thrust", "iron"],
            },
            "gauntlet": {
                "clue": "Articulated steel glove shielding a knight's grip",
                "desc": ["glove", "armor", "steel", "knight", "hand"],
                "core": ["iron", "metal", "plate", "fist", "duel"],
                "loose": ["challenge", "wrist", "forge", "shield", "mail"],
            },
        },
    },
    {
        "category": "A literary or artistic form",
        "level": 2,
        "targets": {
            "origami": {
                "clue": "Japanese craft folding crisp paper into cranes without cuts",
                "desc": ["paper", "folding", "crane", "japan", "crease"],
                "core": ["art", "craft", "square", "delicate", "shape"],
                "loose": ["wing", "geometry", "hobby", "patient", "neat"],
            },
            "mosaic": {
                "clue": "Picture assembled from hundreds of tiny colored tiles",
                "desc": ["tiles", "glass", "pattern", "colored", "pieces"],
                "core": ["art", "stone", "floor", "roman", "design"],
                "loose": ["grout", "wall", "fragment", "sparkle", "craft"],
            },
            "calligraphy": {
                "clue": "Expressive brush-and-ink craft turning script into art",
                "desc": ["ink", "brush", "pen", "handwriting", "scroll"],
                "core": ["letters", "script", "art", "stroke", "paper"],
                "loose": ["elegant", "quill", "font", "nib", "bamboo"],
            },
            "haiku": {
                "clue": "Three-line nature poem measured in five, seven, five",
                "desc": ["poem", "syllables", "three", "japan", "nature"],
                "core": ["verse", "poetry", "season", "brief", "line"],
                "loose": ["zen", "autumn", "ink", "rhythm", "frog"],
            },
            "fresco": {
                "clue": "Mural painted directly onto freshly laid wet plaster",
                "desc": ["plaster", "mural", "wall", "ceiling", "renaissance"],
                "core": ["paint", "pigment", "art", "cathedral", "wet"],
                "loose": ["italy", "brush", "dome", "color", "ancient"],
            },
        },
    },
    {
        "category": "Something in space",
        "level": 1,
        "targets": {
            "nebula": {
                "clue": "Vast glowing interstellar cloud where new stars are born",
                "desc": ["cloud", "gas", "stars", "dust", "cosmic"],
                "core": ["space", "galaxy", "glow", "universe", "birth"],
                "loose": ["purple", "telescope", "light", "vast", "void"],
            },
            "eclipse": {
                "clue": "Celestial alignment casting a brief daytime shadow",
                "desc": ["shadow", "sun", "moon", "alignment", "corona"],
                "core": ["dark", "sky", "ring", "orbit", "solar"],
                "loose": ["rare", "glow", "crescent", "astronomy", "total"],
            },
            "meteor": {
                "clue": "Blazing streak of space rock burning across night skies",
                "desc": ["shooting", "rock", "streak", "atmosphere", "shower"],
                "core": ["fire", "space", "sky", "crater", "falling"],
                "loose": ["wish", "trail", "flash", "iron", "night"],
            },
            "constellation": {
                "clue": "Mythic pattern traced by connecting bright night stars",
                "desc": ["stars", "pattern", "zodiac", "night", "sky"],
                "core": ["orion", "dipper", "astronomy", "myth", "map"],
                "loose": ["bright", "guide", "sailor", "lines", "cosmos"],
            },
            "satellite": {
                "clue": "Orbiting relay circling high above Earth's clouds",
                "desc": ["orbit", "signal", "solar", "antenna", "space"],
                "core": ["dish", "earth", "launch", "radio", "gps"],
                "loose": ["metal", "wings", "beam", "weather", "rocket"],
            },
            "supernova": {
                "clue": "Cataclysmic final explosion outshining an entire galaxy",
                "desc": ["explosion", "star", "collapse", "bright", "cosmic"],
                "core": ["blast", "galaxy", "energy", "light", "space"],
                "loose": ["shockwave", "dust", "rare", "core", "nova"],
            },
        },
    },
    {
        "category": "Science or measurement gear",
        "level": 1,
        "targets": {
            "telescope": {
                "clue": "Long lens tube bringing distant moons and nebulae close",
                "desc": ["lens", "stars", "astronomy", "zoom", "observatory"],
                "core": ["sky", "mirror", "space", "tripod", "night"],
                "loose": ["galileo", "planet", "focus", "dome", "glass"],
            },
            "microscope": {
                "clue": "Lab instrument revealing tiny cells invisible to the eye",
                "desc": ["cells", "lens", "magnify", "slide", "lab"],
                "core": ["biology", "tiny", "focus", "science", "glass"],
                "loose": ["bacteria", "light", "stage", "research", "zoom"],
            },
            "compass": {
                "clue": "Pocket dial whose magnetized needle always seeks north",
                "desc": ["north", "needle", "magnet", "direction", "navigate"],
                "core": ["map", "east", "west", "south", "explorer"],
                "loose": ["brass", "sailor", "hike", "trail", "dial"],
            },
            "hourglass": {
                "clue": "Pinched glass twin-bulb measuring time in trickling grains",
                "desc": ["sand", "time", "glass", "flip", "grains"],
                "core": ["timer", "clock", "minute", "flow", "bulb"],
                "loose": ["wood", "frame", "antique", "countdown", "trickle"],
            },
            "barometer": {
                "clue": "Weather dial sensing shifts in atmospheric pressure",
                "desc": ["pressure", "weather", "storm", "atmosphere", "mercury"],
                "core": ["dial", "forecast", "air", "needle", "measure"],
                "loose": ["rain", "brass", "ship", "rising", "climate"],
            },
            "prism": {
                "clue": "Clear glass triangle splitting white light into a rainbow",
                "desc": ["rainbow", "glass", "spectrum", "refract", "light"],
                "core": ["triangle", "color", "beam", "crystal", "optics"],
                "loose": ["newton", "ray", "shine", "angle", "clear"],
            },
            "pendulum": {
                "clue": "Suspended weight swinging back and forth in steady rhythm",
                "desc": ["swing", "clock", "weight", "rhythm", "gravity"],
                "core": ["arc", "tick", "steady", "string", "brass"],
                "loose": ["motion", "balance", "time", "hypnotic", "bob"],
            },
        },
    },
    {
        "category": "A rock, mineral, or metal",
        "level": 1,
        "targets": {
            "obsidian": {
                "clue": "Razor-sharp jet-black volcanic glass cooled from lava",
                "desc": ["volcanic", "black", "glass", "sharp", "lava"],
                "core": ["dark", "blade", "stone", "shiny", "mineral"],
                "loose": ["arrow", "magma", "glossy", "edge", "igneous"],
            },
            "amber": {
                "clue": "Golden fossilized tree resin sometimes sealing ancient insects",
                "desc": ["resin", "golden", "fossil", "insect", "tree"],
                "core": ["gem", "yellow", "orange", "sap", "jewelry"],
                "loose": ["warm", "translucent", "prehistoric", "honey", "polish"],
            },
            "emerald": {
                "clue": "Deep verdant gemstone prized by ancient crowns",
                "desc": ["green", "gem", "jewel", "crystal", "precious"],
                "core": ["ring", "crown", "sparkle", "mineral", "stone"],
                "loose": ["bright", "cut", "treasure", "beryl", "rare"],
            },
            "sapphire": {
                "clue": "Rich royal-blue gemstone nearly as hard as diamond",
                "desc": ["blue", "gem", "jewel", "precious", "crystal"],
                "core": ["ring", "crown", "sparkle", "mineral", "hard"],
                "loose": ["royal", "ocean", "cut", "treasure", "rare"],
            },
            "titanium": {
                "clue": "Featherlight aerospace metal famed for fierce strength",
                "desc": ["metal", "strong", "lightweight", "aerospace", "alloy"],
                "core": ["silver", "steel", "hard", "jet", "durable"],
                "loose": ["frame", "armor", "element", "modern", "tough"],
            },
            "quartz": {
                "clue": "Common crystalline mineral keeping modern watches ticking",
                "desc": ["crystal", "watch", "mineral", "clear", "silica"],
                "core": ["rock", "gem", "sand", "clock", "vibrate"],
                "loose": ["pink", "white", "prism", "granite", "sharp"],
            },
            "marble": {
                "clue": "Veined pale stone carved into timeless statues and columns",
                "desc": ["statue", "white", "veins", "stone", "sculpture"],
                "core": ["temple", "column", "smooth", "polished", "quarry"],
                "loose": ["greek", "floor", "heavy", "palace", "chisel"],
            },
        },
    },
    {
        "category": "Modern technology or computing",
        "level": 2,
        "targets": {
            "drone": {
                "clue": "Unmanned buzzing quadcopter filming from above the treetops",
                "desc": ["quadcopter", "flying", "camera", "remote", "rotors"],
                "core": ["propeller", "aerial", "robot", "battery", "sky"],
                "loose": ["buzz", "delivery", "pilot", "hover", "video"],
            },
            "hologram": {
                "clue": "Three-dimensional floating projection sculpted from laser light",
                "desc": ["projection", "laser", "floating", "light", "image"],
                "core": ["glow", "scifi", "beam", "illusion", "visual"],
                "loose": ["blue", "shimmer", "future", "display", "ghost"],
            },
            "microchip": {
                "clue": "Thumbnail-sized silicon wafer powering every smart device",
                "desc": ["silicon", "circuit", "processor", "computer", "tiny"],
                "core": ["board", "transistor", "electronics", "cpu", "data"],
                "loose": ["gold", "pins", "memory", "fast", "digital"],
            },
            "firewall": {
                "clue": "Digital gatekeeper blocking unauthorized network traffic",
                "desc": ["security", "network", "shield", "block", "cyber"],
                "core": ["filter", "traffic", "protect", "server", "hacker"],
                "loose": ["packet", "guard", "internet", "rule", "wall"],
            },
            "podcast": {
                "clue": "Episodic spoken-word audio show streamed to earbuds",
                "desc": ["audio", "episodes", "microphone", "host", "listen"],
                "core": ["radio", "talk", "stream", "interview", "voice"],
                "loose": ["earbuds", "subscribe", "channel", "studio", "commute"],
            },
        },
    },
    {
        "category": "A physical action (verb)",
        "level": 1,
        "targets": {
            "juggle": {
                "clue": "Keep three or more spinning objects aloft in rhythmic arcs",
                "desc": ["toss", "catch", "balls", "circus", "rhythm"],
                "core": ["hands", "air", "balance", "trick", "throw"],
                "loose": ["clown", "pin", "skill", "drop", "focus"],
            },
            "sculpt": {
                "clue": "Shape raw clay, stone, or bronze into lifelike form",
                "desc": ["carve", "clay", "chisel", "statue", "shape"],
                "core": ["art", "marble", "mold", "hands", "form"],
                "loose": ["studio", "figure", "craft", "stone", "tool"],
            },
            "sprint": {
                "clue": "Burst forward at full top speed over a short stretch",
                "desc": ["run", "fast", "dash", "race", "track"],
                "core": ["speed", "burst", "finish", "feet", "quick"],
                "loose": ["breath", "lane", "bolt", "athlete", "start"],
            },
            "weave": {
                "clue": "Interlace threads over and under across a wooden loom",
                "desc": ["loom", "thread", "fabric", "interlace", "yarn"],
                "core": ["cloth", "basket", "pattern", "craft", "knit"],
                "loose": ["spider", "textile", "warp", "shuttle", "wool"],
            },
            "whisper": {
                "clue": "Speak in a hushed breathy voice meant for one ear",
                "desc": ["quiet", "secret", "soft", "hush", "murmur"],
                "core": ["voice", "ear", "low", "speak", "gentle"],
                "loose": ["silent", "library", "breath", "rumor", "calm"],
            },
            "ignite": {
                "clue": "Strike a spark that wakes dormant fuel into flame",
                "desc": ["spark", "fire", "burn", "flame", "kindle"],
                "core": ["light", "heat", "match", "blaze", "start"],
                "loose": ["torch", "fuel", "ember", "flash", "engine"],
            },
            "soar": {
                "clue": "Rise high and glide effortlessly on warm air currents",
                "desc": ["fly", "glide", "wings", "sky", "high"],
                "core": ["eagle", "wind", "clouds", "climb", "float"],
                "loose": ["hawk", "freedom", "air", "upward", "swoop"],
            },
        },
    },
    {
        "category": "A feeling or human emotion",
        "level": 1,
        "targets": {
            "nostalgia": {
                "clue": "Bittersweet longing for treasured moments of the past",
                "desc": ["memory", "past", "longing", "childhood", "wistful"],
                "core": ["bittersweet", "remember", "old", "warm", "vintage"],
                "loose": ["photo", "home", "song", "yesterday", "heart"],
            },
            "euphoria": {
                "clue": "Overwhelming rush of pure electric joy and elation",
                "desc": ["elation", "joy", "bliss", "ecstasy", "thrill"],
                "core": ["happy", "high", "rush", "triumph", "excite"],
                "loose": ["glow", "smile", "celebrate", "cloud", "cheer"],
            },
            "serenity": {
                "clue": "Deep unshakable calm like still water at dawn",
                "desc": ["calm", "peace", "tranquil", "stillness", "quiet"],
                "core": ["harmony", "gentle", "rest", "zen", "balance"],
                "loose": ["lake", "breath", "soft", "dawn", "relax"],
            },
            "gratitude": {
                "clue": "Warm heartfelt thankfulness for kindness received",
                "desc": ["thankful", "appreciation", "thanks", "blessed", "kindness"],
                "core": ["warm", "heart", "gift", "grace", "humble"],
                "loose": ["smile", "give", "letter", "generous", "joy"],
            },
            "curiosity": {
                "clue": "Restless itch to open closed doors and uncover how things work",
                "desc": ["wonder", "question", "explore", "interest", "discover"],
                "core": ["inquire", "mystery", "learn", "seek", "mind"],
                "loose": ["cat", "clue", "spark", "search", "peek"],
            },
            "resilience": {
                "clue": "Quiet inner toughness that bends under storms without breaking",
                "desc": ["strength", "grit", "endure", "recover", "tough"],
                "core": ["courage", "bounce", "persevere", "steady", "will"],
                "loose": ["storm", "steel", "stand", "rise", "heart"],
            },
        },
    },
    {
        "category": "A descriptive adjective",
        "level": 1,
        "targets": {
            "luminous": {
                "clue": "Radiating a soft steady glow even in deep darkness",
                "desc": ["glowing", "bright", "radiant", "shining", "light"],
                "core": ["moon", "star", "gleam", "vivid", "clear"],
                "loose": ["lantern", "pearl", "beam", "sparkle", "neon"],
            },
            "whimsical": {
                "clue": "Playfully quirky and full of storybook imagination",
                "desc": ["playful", "quirky", "fanciful", "magical", "charming"],
                "core": ["dreamy", "creative", "fun", "fantasy", "lighthearted"],
                "loose": ["carousel", "fairy", "art", "smile", "curious"],
            },
            "tenacious": {
                "clue": "Refusing to loosen your grip no matter how hard the pull",
                "desc": ["persistent", "determined", "stubborn", "relentless", "firm"],
                "core": ["grit", "strong", "hold", "driven", "fierce"],
                "loose": ["climb", "focus", "will", "resolve", "tough"],
            },
            "tranquil": {
                "clue": "Free of noise, hurry, or ripples across the surface",
                "desc": ["peaceful", "calm", "serene", "quiet", "still"],
                "core": ["gentle", "restful", "hushed", "soft", "placid"],
                "loose": ["pond", "garden", "breeze", "morning", "zen"],
            },
            "ornate": {
                "clue": "Lavishly decorated with intricate scrollwork and fine details",
                "desc": ["decorated", "fancy", "intricate", "elaborate", "carved"],
                "core": ["gold", "palace", "frame", "baroque", "detailed"],
                "loose": ["mirror", "crown", "lace", "royal", "elegant"],
            },
            "arid": {
                "clue": "Parched and bone-dry under a relentless rainless sky",
                "desc": ["dry", "desert", "parched", "barren", "dusty"],
                "core": ["sand", "heat", "drought", "sun", "cracked"],
                "loose": ["cactus", "wind", "canyon", "thirst", "plain"],
            },
        },
    },
    {
        "category": "A fruit",
        "level": 1,
        "targets": {
            "avocado": {
                "clue": "Creamy green alligator-skinned fruit hugging one large pit",
                "desc": ["green", "creamy", "guacamole", "pit", "toast"],
                "core": ["smooth", "seed", "salad", "butter", "tropical"],
                "loose": ["lime", "bowl", "mexico", "rich", "slice"],
            },
            "pomegranate": {
                "clue": "Leathery crimson orb packed with hundreds of jewel-like seeds",
                "desc": ["seeds", "ruby", "red", "juice", "crown"],
                "core": ["tart", "sweet", "autumn", "peel", "gems"],
                "loose": ["greek", "myth", "burst", "crisp", "cluster"],
            },
            "mango": {
                "clue": "Golden fragrant tropical stone fruit dripping sweet nectar",
                "desc": ["tropical", "sweet", "golden", "juicy", "orange"],
                "core": ["pit", "smoothie", "summer", "ripe", "yellow"],
                "loose": ["island", "slice", "sticky", "nectar", "chutney"],
            },
            "kiwi": {
                "clue": "Fuzzy brown oval hiding bright emerald flesh and tiny black seeds",
                "desc": ["fuzzy", "green", "tart", "seeds", "brown"],
                "core": ["sweet", "slice", "tropical", "tangy", "vitamin"],
                "loose": ["spoon", "salad", "zealand", "bright", "juicy"],
            },
            "blueberry": {
                "clue": "Tiny indigo berry famous in warm breakfast muffins and pancakes",
                "desc": ["blue", "small", "muffin", "pancake", "sweet"],
                "core": ["berry", "pie", "jam", "bush", "purple"],
                "loose": ["summer", "basket", "yogurt", "syrup", "tart"],
            },
            "coconut": {
                "clue": "Hairy hard-shelled palm fruit filled with clear refreshing water",
                "desc": ["palm", "shell", "tropical", "milk", "island"],
                "core": ["white", "beach", "water", "hard", "tree"],
                "loose": ["crack", "husk", "sweet", "oil", "sand"],
            },
            "fig": {
                "clue": "Teardrop Mediterranean fruit bursting with honeyed pink seeds",
                "desc": ["sweet", "purple", "seeds", "honey", "tree"],
                "core": ["jam", "dried", "soft", "mediterranean", "autumn"],
                "loose": ["leaf", "cheese", "pastry", "orchard", "ancient"],
            },
        },
    },
    {
        "category": "A bread, pastry, or dish",
        "level": 1,
        "targets": {
            "croissant": {
                "clue": "Flaky crescent-shaped French pastry layered with butter",
                "desc": ["flaky", "butter", "crescent", "french", "bakery"],
                "core": ["pastry", "breakfast", "golden", "layers", "warm"],
                "loose": ["coffee", "paris", "crumb", "dough", "oven"],
            },
            "pretzel": {
                "clue": "Twisted knot of glossy baked dough sprinkled with coarse salt",
                "desc": ["twisted", "knot", "salt", "baked", "dough"],
                "core": ["soft", "crunchy", "snack", "mustard", "german"],
                "loose": ["brown", "bakery", "cart", "warm", "braid"],
            },
            "ramen": {
                "clue": "Steaming bowl of springy wheat noodles in rich savory broth",
                "desc": ["noodles", "broth", "japan", "bowl", "chopsticks"],
                "core": ["soup", "egg", "savory", "hot", "pork"],
                "loose": ["steam", "seaweed", "slurp", "scallion", "miso"],
            },
            "pancake": {
                "clue": "Griddle-cooked golden disc stacked tall with maple syrup",
                "desc": ["syrup", "breakfast", "stack", "butter", "griddle"],
                "core": ["fluffy", "batter", "morning", "sweet", "round"],
                "loose": ["maple", "berry", "flip", "warm", "diner"],
            },
            "dumpling": {
                "clue": "Savory pocket of tender dough pleated around seasoned filling",
                "desc": ["dough", "filling", "steamed", "pleated", "savory"],
                "core": ["wrapper", "pan", "dip", "soy", "bite"],
                "loose": ["bamboo", "broth", "ginger", "basket", "warm"],
            },
            "lasagna": {
                "clue": "Oven-baked Italian tower of pasta sheets, cheese, and ragu",
                "desc": ["layers", "pasta", "cheese", "tomato", "baked"],
                "core": ["italian", "sauce", "oven", "ricotta", "dish"],
                "loose": ["basil", "pan", "bubbling", "hearty", "slice"],
            },
            "waffle": {
                "clue": "Crisp grid-patterned breakfast cake holding pockets of syrup",
                "desc": ["grid", "crispy", "syrup", "breakfast", "iron"],
                "core": ["butter", "batter", "sweet", "belgian", "golden"],
                "loose": ["berry", "cream", "square", "morning", "warm"],
            },
        },
    },
    {
        "category": "A drink or beverage",
        "level": 1,
        "targets": {
            "espresso": {
                "clue": "Concentrated dark coffee shot crowned with velvety crema",
                "desc": ["coffee", "shot", "strong", "caffeine", "italian"],
                "core": ["dark", "bean", "roast", "cup", "cafe"],
                "loose": ["bitter", "steam", "barista", "morning", "latte"],
            },
            "lemonade": {
                "clue": "Tart ice-cold citrus refresher sold from summer sidewalk stands",
                "desc": ["lemon", "citrus", "cold", "summer", "sugar"],
                "core": ["sweet", "sour", "pitcher", "ice", "yellow"],
                "loose": ["stand", "mint", "glass", "sunny", "straw"],
            },
            "smoothie": {
                "clue": "Thick chilly fruit blend whirled smooth with yogurt or ice",
                "desc": ["blender", "fruit", "thick", "cold", "berry"],
                "core": ["yogurt", "banana", "drink", "fresh", "straw"],
                "loose": ["healthy", "mango", "cup", "sweet", "morning"],
            },
            "cider": {
                "clue": "Spiced autumn orchard drink pressed from crisp apples",
                "desc": ["apple", "autumn", "cinnamon", "orchard", "pressed"],
                "core": ["warm", "sweet", "fall", "mug", "spice"],
                "loose": ["harvest", "clove", "golden", "jug", "crisp"],
            },
        },
    },
    {
        "category": "An animal on land",
        "level": 1,
        "targets": {
            "chameleon": {
                "clue": "Swivel-eyed tree lizard famed for shifting its skin colors",
                "desc": ["color", "camouflage", "lizard", "tongue", "tail"],
                "core": ["reptile", "branch", "blend", "change", "eyes"],
                "loose": ["green", "slow", "insect", "jungle", "grip"],
            },
            "hedgehog": {
                "clue": "Compact nocturnal mammal curling into a ball of spines",
                "desc": ["spines", "quills", "curl", "small", "nocturnal"],
                "core": ["prickly", "ball", "snout", "garden", "mammal"],
                "loose": ["cute", "leaves", "burrow", "beetle", "woodland"],
            },
            "cheetah": {
                "clue": "Spotted savanna sprinter built for explosive bursts of speed",
                "desc": ["fast", "spotted", "sprint", "cat", "savanna"],
                "core": ["speed", "africa", "predator", "chase", "sleek"],
                "loose": ["gazelle", "yellow", "tail", "claw", "plains"],
            },
            "panda": {
                "clue": "Black-and-white mountain bear munching crisp bamboo stalks",
                "desc": ["bamboo", "black", "white", "bear", "china"],
                "core": ["gentle", "fluffy", "forest", "round", "eat"],
                "loose": ["cub", "climb", "peaceful", "spots", "rare"],
            },
            "koala": {
                "clue": "Sleepy gray marsupial clinging to eucalyptus branches",
                "desc": ["eucalyptus", "australia", "tree", "marsupial", "sleepy"],
                "core": ["gray", "fluffy", "ears", "climb", "leaves"],
                "loose": ["pouch", "nose", "nap", "branch", "cute"],
            },
            "otter": {
                "clue": "Playful whiskered river swimmer cracking shells on its belly",
                "desc": ["river", "playful", "swim", "fur", "whiskers"],
                "core": ["water", "float", "shell", "fish", "sleek"],
                "loose": ["kelp", "paws", "bank", "slide", "stream"],
            },
            "alpaca": {
                "clue": "Fluffy Andean herd animal prized for silky warm fleece",
                "desc": ["wool", "fluffy", "andes", "fleece", "llama"],
                "core": ["peru", "soft", "neck", "yarn", "herd"],
                "loose": ["sweater", "mountain", "gentle", "farm", "hum"],
            },
            "porcupine": {
                "clue": "Slow forest rodent armored in thousands of barbed quills",
                "desc": ["quills", "sharp", "spikes", "rodent", "defense"],
                "core": ["forest", "bark", "prickly", "tree", "bristle"],
                "loose": ["woodland", "slow", "needle", "climb", "armor"],
            },
        },
    },
    {
        "category": "A sea creature",
        "level": 1,
        "targets": {
            "seahorse": {
                "clue": "Upright tiny fish with a curled tail and horse-like snout",
                "desc": ["curled", "tail", "tiny", "coral", "snout"],
                "core": ["ocean", "reef", "fish", "drift", "seaweed"],
                "loose": ["delicate", "pouch", "swim", "kelp", "aquarium"],
            },
            "narwhal": {
                "clue": "Arctic whale bearing a long spiraled ivory tusk",
                "desc": ["tusk", "unicorn", "arctic", "whale", "spiral"],
                "core": ["ice", "ocean", "sea", "horn", "polar"],
                "loose": ["ivory", "cold", "pod", "deep", "rare"],
            },
            "starfish": {
                "clue": "Five-armed tide-pool crawler able to regrow lost limbs",
                "desc": ["five", "arms", "reef", "tide", "coral"],
                "core": ["sea", "ocean", "sand", "shell", "orange"],
                "loose": ["rock", "beach", "regrow", "suction", "floor"],
            },
            "jellyfish": {
                "clue": "Translucent pulsing sea bell trailing stinging ribbons",
                "desc": ["tentacles", "sting", "glow", "clear", "drift"],
                "core": ["ocean", "float", "bell", "transparent", "sea"],
                "loose": ["current", "blue", "soft", "deep", "pulse"],
            },
            "walrus": {
                "clue": "Whiskered Arctic giant hauling out onto ice with twin tusks",
                "desc": ["tusks", "whiskers", "arctic", "blubber", "ice"],
                "core": ["seal", "ocean", "flippers", "cold", "heavy"],
                "loose": ["clam", "floe", "bark", "polar", "mustache"],
            },
            "stingray": {
                "clue": "Flat diamond-shaped ocean glider sweeping over sandy floors",
                "desc": ["flat", "wings", "tail", "glide", "sand"],
                "core": ["ocean", "reef", "barb", "swim", "ray"],
                "loose": ["shallow", "smooth", "sea", "graceful", "floor"],
            },
        },
    },
    {
        "category": "A bird",
        "level": 1,
        "targets": {
            "peacock": {
                "clue": "Regal bird fanning an iridescent train of spotted feathers",
                "desc": ["feathers", "fan", "tail", "colorful", "blue"],
                "core": ["plume", "green", "proud", "garden", "royal"],
                "loose": ["eye", "shimmer", "strut", "bird", "display"],
            },
            "flamingo": {
                "clue": "Long-legged pink wader balancing gracefully on one foot",
                "desc": ["pink", "legs", "balance", "lagoon", "feathers"],
                "core": ["wade", "beak", "tropical", "flock", "tall"],
                "loose": ["shrimp", "neck", "water", "graceful", "bright"],
            },
            "penguin": {
                "clue": "Tuxedo-clad flightless swimmer darting through icy waters",
                "desc": ["ice", "tuxedo", "waddle", "swim", "antarctica"],
                "core": ["cold", "flippers", "snow", "black", "white"],
                "loose": ["colony", "fish", "slide", "polar", "flightless"],
            },
            "hummingbird": {
                "clue": "Jewel-sized hoverer beating blurred wings at flower nectar",
                "desc": ["hover", "tiny", "nectar", "wings", "fast"],
                "core": ["flower", "beak", "buzz", "garden", "bright"],
                "loose": ["emerald", "ruby", "sip", "dart", "sweet"],
            },
            "pelican": {
                "clue": "Coastal diver scooping whole fish into its stretchy throat pouch",
                "desc": ["pouch", "beak", "fish", "dive", "coast"],
                "core": ["pier", "ocean", "wings", "scoop", "white"],
                "loose": ["harbor", "glide", "sea", "gullet", "dock"],
            },
            "toucan": {
                "clue": "Rainforest perch dweller sporting a huge rainbow-painted bill",
                "desc": ["beak", "colorful", "jungle", "tropical", "bill"],
                "core": ["rainforest", "fruit", "feathers", "bright", "canopy"],
                "loose": ["amazon", "black", "orange", "branch", "perch"],
            },
        },
    },
    {
        "category": "A tree or plant",
        "level": 1,
        "targets": {
            "cactus": {
                "clue": "Spiny water-storing desert sentinel thriving under harsh sun",
                "desc": ["desert", "spines", "prickly", "dry", "green"],
                "core": ["sand", "needles", "sun", "arid", "succulent"],
                "loose": ["flower", "pot", "mexico", "tall", "thorn"],
            },
            "bamboo": {
                "clue": "Hollow fast-growing woody grass prized from groves to scaffolds",
                "desc": ["hollow", "stalk", "panda", "green", "tall"],
                "core": ["grove", "asia", "wood", "grass", "fast"],
                "loose": ["flute", "shoot", "forest", "stem", "flexible"],
            },
            "sunflower": {
                "clue": "Towering golden bloom turning its dark seeded face toward light",
                "desc": ["yellow", "petals", "seeds", "tall", "sun"],
                "core": ["bloom", "field", "summer", "garden", "bright"],
                "loose": ["stem", "oil", "bee", "warm", "golden"],
            },
            "lavender": {
                "clue": "Fragrant violet herb grown in purple rows to soothe the mind",
                "desc": ["purple", "scent", "fragrant", "herb", "calm"],
                "core": ["flower", "oil", "garden", "soothe", "field"],
                "loose": ["provence", "tea", "sleep", "bee", "bloom"],
            },
            "bonsai": {
                "clue": "Living miniature tree sculpted in a shallow ceramic tray",
                "desc": ["miniature", "tree", "pot", "japan", "prune"],
                "core": ["tiny", "branches", "art", "patient", "zen"],
                "loose": ["roots", "leaf", "tray", "ancient", "care"],
            },
            "willow": {
                "clue": "Graceful waterside tree draped in long weeping green curtains",
                "desc": ["weeping", "branches", "river", "draped", "slender"],
                "core": ["tree", "pond", "leaves", "breeze", "shade"],
                "loose": ["sway", "bank", "gentle", "wicker", "green"],
            },
        },
    },
    {
        "category": "A weather event or climate",
        "level": 1,
        "targets": {
            "tornado": {
                "clue": "Roaring funnel cloud twisting down across flat plains",
                "desc": ["funnel", "twister", "wind", "spin", "storm"],
                "core": ["vortex", "cyclone", "siren", "sky", "debris"],
                "loose": ["plains", "gust", "cloud", "shelter", "fierce"],
            },
            "monsoon": {
                "clue": "Seasonal wind reversal drenching tropics in torrential rain",
                "desc": ["rain", "seasonal", "wind", "tropical", "downpour"],
                "core": ["storm", "wet", "flood", "asia", "clouds"],
                "loose": ["umbrella", "heavy", "harvest", "humid", "thunder"],
            },
            "blizzard": {
                "clue": "Blinding winter gale whipping snow into howling whiteouts",
                "desc": ["snow", "winter", "wind", "freezing", "storm"],
                "core": ["cold", "whiteout", "drift", "ice", "gale"],
                "loose": ["frost", "shovel", "cabin", "chill", "flake"],
            },
            "rainbow": {
                "clue": "Seven-banded arc painted across mist when sun breaks rain",
                "desc": ["colors", "arc", "rain", "sun", "sky"],
                "core": ["prism", "mist", "bright", "bridge", "spectrum"],
                "loose": ["cloud", "gold", "shower", "violet", "promise"],
            },
            "avalanche": {
                "clue": "Thundering cascade of loosened snow roaring down a mountainside",
                "desc": ["snow", "slide", "mountain", "slope", "roar"],
                "core": ["winter", "danger", "alpine", "rush", "peak"],
                "loose": ["ski", "drift", "ice", "rumble", "steep"],
            },
        },
    },
    {
        "category": "A tool or workshop item",
        "level": 1,
        "targets": {
            "wrench": {
                "clue": "Steel-jawed grip turning stubborn hex nuts and bolts",
                "desc": ["bolt", "nut", "turn", "steel", "mechanic"],
                "core": ["tool", "tighten", "pipe", "metal", "repair"],
                "loose": ["garage", "handle", "jaw", "fix", "socket"],
            },
            "chisel": {
                "clue": "Beveled steel edge tapped with a mallet to carve wood or stone",
                "desc": ["carve", "wood", "blade", "stone", "mallet"],
                "core": ["tool", "sharp", "sculpt", "carpenter", "edge"],
                "loose": ["shaving", "handle", "craft", "detail", "bench"],
            },
            "bellows": {
                "clue": "Pleated leather lung pumping gusts of air into hot forge coals",
                "desc": ["air", "forge", "leather", "fire", "pump"],
                "core": ["blacksmith", "flame", "ember", "squeeze", "wind"],
                "loose": ["hearth", "coal", "nozzle", "heat", "wood"],
            },
            "crowbar": {
                "clue": "Curved iron pry-bar built to lever crates and stubborn nails",
                "desc": ["pry", "iron", "lever", "nail", "curved"],
                "core": ["tool", "heavy", "metal", "force", "open"],
                "loose": ["crate", "hook", "steel", "pull", "workshop"],
            },
            "blowtorch": {
                "clue": "Handheld gas nozzle spitting a focused blue flame",
                "desc": ["flame", "heat", "gas", "blue", "weld"],
                "core": ["fire", "metal", "burn", "tool", "solder"],
                "loose": ["spark", "hot", "workshop", "nozzle", "melt"],
            },
        },
    },
    {
        "category": "A musical instrument",
        "level": 1,
        "targets": {
            "accordion": {
                "clue": "Pleated bellows box played by squeezing keys and buttons",
                "desc": ["bellows", "keys", "squeeze", "folk", "polka"],
                "core": ["music", "air", "buttons", "strap", "reed"],
                "loose": ["paris", "street", "dance", "waltz", "melody"],
            },
            "harmonica": {
                "clue": "Pocket-sized brass reed bar singing blues from breath alone",
                "desc": ["pocket", "blues", "breath", "mouth", "reed"],
                "core": ["music", "metal", "blow", "folk", "note"],
                "loose": ["campfire", "tune", "harp", "solo", "railroad"],
            },
            "saxophone": {
                "clue": "Curved golden brass horn defining smoky midnight jazz",
                "desc": ["jazz", "brass", "reed", "horn", "golden"],
                "core": ["music", "solo", "curved", "keys", "melody"],
                "loose": ["club", "band", "smooth", "breath", "blues"],
            },
            "xylophone": {
                "clue": "Row of tuned wooden bars tapped bright with dual mallets",
                "desc": ["bars", "mallet", "wood", "percussion", "notes"],
                "core": ["music", "chime", "rhythm", "tap", "scale"],
                "loose": ["bright", "orchestra", "rainbow", "play", "hammer"],
            },
            "ukulele": {
                "clue": "Cheerful four-string island cousin of the acoustic guitar",
                "desc": ["hawaii", "strings", "small", "strum", "island"],
                "core": ["guitar", "music", "wood", "beach", "bright"],
                "loose": ["chord", "melody", "sunny", "compact", "song"],
            },
            "bagpipes": {
                "clue": "Tartan-draped wind instrument droning across misty hills",
                "desc": ["scotland", "drone", "reeds", "wind", "highlands"],
                "core": ["music", "bag", "pipes", "march", "loud"],
                "loose": ["tartan", "parade", "kilt", "air", "folk"],
            },
        },
    },
    {
        "category": "A land vehicle",
        "level": 1,
        "targets": {
            "bicycle": {
                "clue": "Two-wheeled pedal machine balanced by momentum alone",
                "desc": ["pedals", "wheels", "chain", "handlebars", "ride"],
                "core": ["bike", "cycle", "spokes", "helmet", "road"],
                "loose": ["bell", "tire", "frame", "seat", "lane"],
            },
            "tractor": {
                "clue": "Heavy treaded farm machine hauling plows across fields",
                "desc": ["farm", "plow", "field", "wheels", "harvest"],
                "core": ["engine", "crop", "soil", "rural", "haul"],
                "loose": ["barn", "diesel", "mud", "green", "tractor"],
            },
            "ambulance": {
                "clue": "Flashing siren van racing paramedics to urgent rescues",
                "desc": ["siren", "hospital", "rescue", "medical", "emergency"],
                "core": ["van", "stretcher", "lights", "doctor", "fast"],
                "loose": ["red", "white", "help", "cross", "road"],
            },
            "rickshaw": {
                "clue": "Lightweight passenger cart weaving briskly through busy lanes",
                "desc": ["cart", "wheels", "street", "passenger", "asia"],
                "core": ["ride", "city", "taxi", "canopy", "pull"],
                "loose": ["market", "pedal", "alley", "driver", "fare"],
            },
            "bulldozer": {
                "clue": "Tracked steel powerhouse pushing earth with a broad front blade",
                "desc": ["blade", "earth", "construction", "tracks", "heavy"],
                "core": ["push", "dirt", "yellow", "engine", "site"],
                "loose": ["rubble", "steel", "clear", "dig", "loud"],
            },
        },
    },
    {
        "category": "A water or air vehicle",
        "level": 1,
        "targets": {
            "submarine": {
                "clue": "Pressurized steel hull gliding unseen beneath ocean waves",
                "desc": ["underwater", "periscope", "sonar", "dive", "ocean"],
                "core": ["vessel", "deep", "navy", "hull", "sea"],
                "loose": ["hatch", "torpedo", "silent", "crew", "depth"],
            },
            "helicopter": {
                "clue": "Whirling overhead rotor craft able to hover motionless in midair",
                "desc": ["rotor", "blades", "hover", "fly", "chopper"],
                "core": ["air", "rescue", "pilot", "vertical", "sky"],
                "loose": ["pad", "spin", "wind", "tail", "cockpit"],
            },
            "parachute": {
                "clue": "Billowing fabric canopy slowing a skydiver's descent to earth",
                "desc": ["canopy", "skydive", "float", "jump", "cord"],
                "core": ["air", "fall", "silk", "glide", "land"],
                "loose": ["wind", "pack", "harness", "open", "sky"],
            },
            "kayak": {
                "clue": "Sleek narrow hull propelled through rapids by a double paddle",
                "desc": ["paddle", "river", "narrow", "boat", "rapids"],
                "core": ["water", "canoe", "lake", "row", "glide"],
                "loose": ["vest", "stream", "coast", "sport", "oar"],
            },
            "gondola": {
                "clue": "Slender black flat-bottomed boat poled down Venetian canals",
                "desc": ["venice", "canal", "oar", "boat", "italy"],
                "core": ["water", "bridge", "glide", "wood", "song"],
                "loose": ["stripe", "lagoon", "narrow", "evening", "pole"],
            },
        },
    },
    {
        "category": "A building or place",
        "level": 1,
        "targets": {
            "lighthouse": {
                "clue": "Coastal stone tower sweeping a guiding beam across dark surf",
                "desc": ["beacon", "tower", "coast", "beam", "ships"],
                "core": ["sea", "light", "cliff", "harbor", "guide"],
                "loose": ["fog", "rocks", "spiral", "ocean", "keeper"],
            },
            "windmill": {
                "clue": "Sailed countryside tower harnessing breezes to grind grain",
                "desc": ["sails", "wind", "grain", "blades", "spin"],
                "core": ["mill", "flour", "farm", "tower", "breeze"],
                "loose": ["holland", "field", "wood", "turn", "tulip"],
            },
            "observatory": {
                "clue": "Domed hilltop sanctuary peering deep into starlit space",
                "desc": ["dome", "telescope", "stars", "astronomy", "night"],
                "core": ["sky", "science", "mountain", "lens", "cosmos"],
                "loose": ["moon", "orbit", "research", "clear", "tower"],
            },
            "greenhouse": {
                "clue": "Sun-drenched glass pavilion sheltering tender tropical plants",
                "desc": ["glass", "plants", "warm", "garden", "sunlight"],
                "core": ["flowers", "humid", "grow", "botanical", "roof"],
                "loose": ["pots", "fern", "orchid", "mist", "seedling"],
            },
            "aquarium": {
                "clue": "Glowing glass-walled sanctuary showcasing reefs and ocean life",
                "desc": ["fish", "tank", "glass", "coral", "water"],
                "core": ["ocean", "shark", "reef", "blue", "swim"],
                "loose": ["bubbles", "tunnel", "jellyfish", "marine", "kelp"],
            },
            "labyrinth": {
                "clue": "Twisting stone puzzle of dead-end corridors hiding a center",
                "desc": ["maze", "corridors", "puzzle", "lost", "walls"],
                "core": ["path", "stone", "twist", "turn", "myth"],
                "loose": ["thread", "secret", "minotaur", "trap", "center"],
            },
        },
    },
    {
        "category": "A vintage or everyday gadget",
        "level": 1,
        "targets": {
            "kaleidoscope": {
                "clue": "Mirrored viewing tube tumbling colored beads into endless symmetry",
                "desc": ["mirrors", "colors", "pattern", "tube", "twist"],
                "core": ["symmetry", "glass", "beads", "prism", "toy"],
                "loose": ["sparkle", "eye", "bright", "spin", "mosaic"],
            },
            "typewriter": {
                "clue": "Clacking mechanical desk machine stamping ink letters onto paper",
                "desc": ["keys", "ink", "ribbon", "paper", "clack"],
                "core": ["vintage", "write", "author", "bell", "letter"],
                "loose": ["desk", "novel", "metal", "carriage", "retro"],
            },
            "gramophone": {
                "clue": "Brass-horned vintage player spinning grooved vinyl melodies",
                "desc": ["horn", "needle", "vinyl", "record", "brass"],
                "core": ["music", "vintage", "spin", "sound", "antique"],
                "loose": ["crank", "groove", "jazz", "retro", "warm"],
            },
            "metronome": {
                "clue": "Ticking pyramid keeping musicians locked to an exact tempo",
                "desc": ["tempo", "tick", "beat", "pendulum", "rhythm"],
                "core": ["music", "piano", "steady", "practice", "time"],
                "loose": ["click", "wood", "arm", "speed", "measure"],
            },
            "abacus": {
                "clue": "Wooden counting frame sliding colored beads along rods",
                "desc": ["beads", "count", "math", "frame", "rods"],
                "core": ["calculate", "wood", "ancient", "numbers", "slide"],
                "loose": ["school", "row", "merchant", "tally", "add"],
            },
            "refrigerator": {
                "clue": "Humming kitchen vault keeping groceries crisp and chilled",
                "desc": ["cold", "kitchen", "food", "fridge", "freezer"],
                "core": ["chill", "milk", "door", "ice", "fresh"],
                "loose": ["magnet", "shelf", "light", "appliance", "cool"],
            },
        },
    },
    {
        "category": "A sport, game, or ride",
        "level": 1,
        "targets": {
            "trampoline": {
                "clue": "Spring-ringed taut mat launching jumpers skyward in bounces",
                "desc": ["bounce", "jump", "springs", "mat", "air"],
                "core": ["flip", "backyard", "elastic", "high", "fun"],
                "loose": ["gym", "round", "net", "acrobat", "leap"],
            },
            "carousel": {
                "clue": "Spinning carnival platform of painted wooden horses and music",
                "desc": ["horses", "spin", "carnival", "ride", "music"],
                "core": ["fair", "lights", "round", "painted", "organ"],
                "loose": ["childhood", "pole", "ticket", "joy", "whirl"],
            },
            "archery": {
                "clue": "Steady-handed discipline loosing feathered arrows at rings",
                "desc": ["bow", "arrow", "target", "quiver", "bullseye"],
                "core": ["aim", "string", "sport", "focus", "shoot"],
                "loose": ["feather", "range", "ring", "steady", "draw"],
            },
            "fencing": {
                "clue": "Masked lightning-fast duel fought with slender flexible blades",
                "desc": ["foil", "sword", "mask", "duel", "lunge"],
                "core": ["blade", "parry", "sport", "white", "touch"],
                "loose": ["epee", "salute", "quick", "guard", "olympic"],
            },
            "dominoes": {
                "clue": "Ivory-dotted rectangular tiles matched end-to-end or toppled in chains",
                "desc": ["tiles", "dots", "chain", "fall", "game"],
                "core": ["table", "match", "row", "topple", "number"],
                "loose": ["click", "wood", "cascade", "classic", "pip"],
            },
            "hammock": {
                "clue": "Woven sling hung between two shady palms for lazy swaying",
                "desc": ["swing", "trees", "nap", "rope", "relax"],
                "core": ["hang", "beach", "woven", "summer", "sway"],
                "loose": ["breeze", "shade", "rest", "canvas", "porch"],
            },
        },
    },
    {
        "category": "A job or role",
        "level": 1,
        "targets": {
            "blacksmith": {
                "clue": "Hammer-wielding artisan shaping glowing iron over an anvil",
                "desc": ["anvil", "hammer", "forge", "iron", "fire"],
                "core": ["steel", "metal", "sparks", "tongs", "hearth"],
                "loose": ["apron", "blade", "molten", "craft", "ember"],
            },
            "astronaut": {
                "clue": "Visored explorer drifting weightless outside Earth's sky",
                "desc": ["space", "rocket", "suit", "moon", "orbit"],
                "core": ["helmet", "zero", "gravity", "mission", "stars"],
                "loose": ["float", "launch", "station", "nasa", "visor"],
            },
            "architect": {
                "clue": "Blueprint visionary designing skylines, bridges, and halls",
                "desc": ["blueprint", "design", "building", "plan", "draft"],
                "core": ["structure", "tower", "draw", "model", "city"],
                "loose": ["ruler", "bridge", "modern", "studio", "sketch"],
            },
            "alchemist": {
                "clue": "Candlelit medieval seeker chasing gold inside bubbling flasks",
                "desc": ["potion", "gold", "flask", "elixir", "magic"],
                "core": ["chemistry", "ancient", "transmute", "herbs", "stone"],
                "loose": ["smoke", "scroll", "vial", "mystery", "candle"],
            },
            "cartographer": {
                "clue": "Ink-and-compass artisan charting coastlines and mountain passes",
                "desc": ["map", "atlas", "compass", "chart", "geography"],
                "core": ["draw", "coast", "explorer", "ink", "scale"],
                "loose": ["scroll", "island", "route", "quill", "globe"],
            },
            "librarian": {
                "clue": "Quiet keeper of towering shelves, catalogs, and rare volumes",
                "desc": ["books", "shelves", "quiet", "catalog", "reading"],
                "core": ["library", "archive", "index", "story", "desk"],
                "loose": ["glasses", "stamp", "whisper", "pages", "guide"],
            },
        },
    },
    {
        "category": "A kitchen or cooking item",
        "level": 1,
        "targets": {
            "skillet": {
                "clue": "Heavy cast-iron frying pan searing meals with even heat",
                "desc": ["pan", "fry", "iron", "sear", "stove"],
                "core": ["cook", "heavy", "handle", "kitchen", "sizzle"],
                "loose": ["oil", "butter", "egg", "campfire", "hot"],
            },
            "whisk": {
                "clue": "Looped wire wand whipping cream and eggs into airy peaks",
                "desc": ["wire", "beat", "eggs", "cream", "mix"],
                "core": ["bowl", "batter", "bake", "stir", "fluffy"],
                "loose": ["kitchen", "chef", "frosting", "handle", "fast"],
            },
            "colander": {
                "clue": "Perforated kitchen bowl draining steaming pasta in the sink",
                "desc": ["drain", "holes", "pasta", "strainer", "sink"],
                "core": ["rinse", "water", "bowl", "metal", "kitchen"],
                "loose": ["steam", "vegetable", "wash", "mesh", "handles"],
            },
            "kettle": {
                "clue": "Spouted stovetop pot whistling sharply once water boils",
                "desc": ["boil", "whistle", "tea", "steam", "spout"],
                "core": ["water", "hot", "stove", "pour", "kitchen"],
                "loose": ["mug", "copper", "morning", "brew", "handle"],
            },
            "cauldron": {
                "clue": "Pot-bellied iron kettle hung bubbling over an open hearth",
                "desc": ["iron", "pot", "bubble", "brew", "fire"],
                "core": ["stew", "soup", "witch", "black", "hearth"],
                "loose": ["ladle", "steam", "heavy", "magic", "hang"],
            },
        },
    },
    {
        "category": "A piece of clothing",
        "level": 1,
        "targets": {
            "tuxedo": {
                "clue": "Crisp black satin-lapel suit reserved for gala evenings",
                "desc": ["formal", "suit", "black", "bowtie", "gala"],
                "core": ["evening", "wedding", "jacket", "elegant", "white"],
                "loose": ["opera", "satin", "red", "carpet", "tailor"],
            },
            "kimono": {
                "clue": "Flowing silk Japanese robe tied neatly with a broad sash",
                "desc": ["silk", "robe", "japan", "obi", "sleeves"],
                "core": ["traditional", "sash", "pattern", "floral", "wrap"],
                "loose": ["festival", "kyoto", "elegant", "fabric", "grace"],
            },
            "sweater": {
                "clue": "Cozy knitted wool pullover warding off crisp autumn chills",
                "desc": ["knit", "wool", "warm", "cozy", "pullover"],
                "core": ["winter", "yarn", "sleeves", "soft", "autumn"],
                "loose": ["pattern", "fireside", "chunky", "jumper", "cable"],
            },
            "backpack": {
                "clue": "Twin-strapped canvas pack riding across shoulders on trails",
                "desc": ["straps", "bag", "hike", "school", "zipper"],
                "core": ["carry", "shoulders", "camp", "books", "travel"],
                "loose": ["pockets", "canvas", "trail", "rucksack", "gear"],
            },
            "umbrella": {
                "clue": "Folding spoked canopy popping open at the first raindrop",
                "desc": ["rain", "canopy", "handle", "open", "dry"],
                "core": ["storm", "wet", "shelter", "ribs", "fold"],
                "loose": ["puddle", "wind", "street", "cloud", "shade"],
            },
        },
    },
    {
        "category": 'A movie or TV series',
        "level": 1,
        "targets": {
            'star wars': {
                "clue": 'Galactic space opera of Jedi knights and dark lords',
                "desc": ['galaxy', 'jedi', 'lightsaber', 'space', 'empire'],
                "core": ['force', 'vader', 'planets', 'rebel', 'spaceship'],
                "loose": ['robot', 'cinema', 'laser', 'trilogy', 'saga'],
            },
            'jurassic park': {
                "clue": 'Remote tropical attraction overrun by cloned prehistoric dinosaurs',
                "desc": ['dinosaurs', 'island', 'park', 'amber', 'fossil'],
                "core": ['prehistoric', 'raptor', 'science', 'jungle', 'monster'],
                "loose": ['dna', 'fence', 'escape', 'adventure', 'roar'],
            },
            'titanic': {
                "clue": 'Doomed ocean liner romance that struck an iceberg',
                "desc": ['ship', 'iceberg', 'ocean', 'romance', 'sinking'],
                "core": ['atlantic', 'cruise', 'tragedy', 'deck', 'voyage'],
                "loose": ['lifeboat', 'necklace', 'cold', 'cinema', 'classic'],
            },
            'stranger things': {
                "clue": 'Eighties small-town kids facing a shadowy parallel dimension',
                "desc": ['eighties', 'monsters', 'supernatural', 'kids', 'portal'],
                "core": ['mystery', 'psychic', 'bikes', 'netflix', 'horror'],
                "loose": ['lights', 'waffles', 'arcade', 'shadow', 'series'],
            },
            'breaking bad': {
                "clue": 'Chemistry teacher turned desert underworld kingpin',
                "desc": ['chemistry', 'teacher', 'desert', 'crime', 'drama'],
                "core": ['cartel', 'lab', 'money', 'secret', 'criminal'],
                "loose": ['hat', 'blue', 'series', 'thriller', 'television'],
            },
            'squid game': {
                "clue": 'High-stakes Korean survival tournament disguised as childhood playground contests',
                "desc": ['survival', 'korean', 'contest', 'masks', 'money'],
                "core": ['elimination', 'tracksuit', 'doll', 'debt', 'thriller'],
                "loose": ['island', 'netflix', 'shapes', 'players', 'prize'],
            },
            'game of thrones': {
                "clue": 'Warring noble houses battling with dragons for an iron seat',
                "desc": ['dragons', 'medieval', 'kingdoms', 'throne', 'winter'],
                "core": ['swords', 'fantasy', 'betrayal', 'crown', 'castle'],
                "loose": ['wolves', 'wall', 'knights', 'royal', 'epic'],
            },
            'toy story': {
                "clue": 'Animated tale of bedroom toys that come alive when unseen',
                "desc": ['toys', 'cowboy', 'astronaut', 'animated', 'friendship'],
                "core": ['woody', 'buzz', 'pixar', 'bedroom', 'adventure'],
                "loose": ['child', 'plastic', 'doll', 'family', 'disney'],
            },
            'the matrix': {
                "clue": 'Cyberpunk thriller revealing humanity lives inside a simulation',
                "desc": ['simulation', 'cyberpunk', 'hacker', 'reality', 'code'],
                "core": ['pills', 'machines', 'sunglasses', 'virtual', 'action'],
                "loose": ['green', 'kung', 'bullets', 'digital', 'future'],
            },
            'inception': {
                "clue": 'Mind-bending heist planting an idea inside layered dreams',
                "desc": ['dreams', 'heist', 'subconscious', 'spinning', 'mind'],
                "core": ['sleep', 'layers', 'thriller', 'labyrinth', 'memory'],
                "loose": ['totem', 'city', 'bending', 'cinema', 'puzzle'],
            },
            'interstellar': {
                "clue": 'Astronauts cross a cosmic wormhole to find a new home for Earth',
                "desc": ['wormhole', 'space', 'astronaut', 'gravity', 'time'],
                "core": ['planets', 'cosmos', 'rocket', 'orbit', 'galaxy'],
                "loose": ['dust', 'bookshelf', 'daughter', 'stars', 'science'],
            },
            'the godfather': {
                "clue": 'Classic crime saga chronicling a powerful Italian mob family',
                "desc": ['mafia', 'family', 'crime', 'italian', 'mob'],
                "core": ['boss', 'loyalty', 'classic', 'cinema', 'drama'],
                "loose": ['suit', 'rose', 'offer', 'gangster', 'power'],
            },
            'lord of the rings': {
                "clue": 'Epic quest to cast a dark golden band into volcanic fire',
                "desc": ['ring', 'fantasy', 'hobbit', 'wizard', 'quest'],
                "core": ['elves', 'dwarves', 'volcano', 'fellowship', 'sword'],
                "loose": ['trilogy', 'mountain', 'magic', 'orc', 'epic'],
            },
            'finding nemo': {
                "clue": 'Anxious clownfish crosses the ocean to rescue his lost son',
                "desc": ['clownfish', 'ocean', 'reef', 'father', 'rescue'],
                "core": ['pixar', 'animated', 'fish', 'sydney', 'turtle'],
                "loose": ['shark', 'dentist', 'coral', 'sea', 'disney'],
            },
            'lion king': {
                "clue": "Exiled savanna cub returns to reclaim his father's pride",
                "desc": ['lion', 'savanna', 'cub', 'africa', 'prince'],
                "core": ['disney', 'musical', 'animated', 'pride', 'royal'],
                "loose": ['hyena', 'sunset', 'cliff', 'circle', 'classic'],
            },
            'frozen': {
                "clue": 'Royal sisters face an accidental eternal winter in a Nordic kingdom',
                "desc": ['ice', 'snow', 'sisters', 'princess', 'winter'],
                "core": ['disney', 'snowman', 'magic', 'castle', 'song'],
                "loose": ['reindeer', 'gloves', 'frost', 'kingdom', 'animated'],
            },
            'hunger games': {
                "clue": 'Dystopian televised arena where tributes fight for survival',
                "desc": ['archery', 'arena', 'survival', 'dystopian', 'rebellion'],
                "core": ['bow', 'arrow', 'districts', 'capitol', 'contest'],
                "loose": ['mockingjay', 'forest', 'trilogy', 'fire', 'heroine'],
            },
            'the office': {
                "clue": 'Mockumentary sitcom about quirky employees at a paper company',
                "desc": ['sitcom', 'comedy', 'paper', 'workplace', 'boss'],
                "core": ['desk', 'pranks', 'coworkers', 'television', 'humor'],
                "loose": ['camera', 'coffee', 'stapler', 'funny', 'series'],
            },
            'friends': {
                "clue": 'Beloved nineties sitcom following six roommates in New York',
                "desc": ['sitcom', 'roommates', 'coffee', 'couch', 'comedy'],
                "core": ['manhattan', 'nineties', 'apartment', 'television', 'humor'],
                "loose": ['cafe', 'fountain', 'dating', 'laugh', 'series'],
            },
            'peaky blinders': {
                "clue": 'Razor-capped gangster clan ruling industrial Birmingham streets',
                "desc": ['gangster', 'british', 'caps', 'crime', 'family'],
                "core": ['birmingham', 'twenties', 'suits', 'drama', 'betting'],
                "loose": ['smoke', 'whiskey', 'horses', 'sharp', 'series'],
            },
            'the mandalorian': {
                "clue": 'Armored galactic bounty hunter protecting a tiny green child',
                "desc": ['bounty', 'armor', 'helmet', 'space', 'western'],
                "core": ['galaxy', 'laser', 'alien', 'starship', 'jedi'],
                "loose": ['cape', 'desert', 'force', 'series', 'disney'],
            },
            'black mirror': {
                "clue": 'Chilling anthology exploring dark twists of future technology',
                "desc": ['anthology', 'dystopian', 'technology', 'screens', 'future'],
                "core": ['twists', 'digital', 'netflix', 'dark', 'scifi'],
                "loose": ['phones', 'memory', 'virtual', 'satire', 'series'],
            },
            'barbie': {
                "clue": 'Pink-world fashion icon ventures out to discover real life',
                "desc": ['pink', 'doll', 'fashion', 'comedy', 'plastic'],
                "core": ['blonde', 'dreamhouse', 'cinema', 'pop', 'bright'],
                "loose": ['heels', 'convertible', 'beach', 'glamour', 'blockbuster'],
            },
            'dune': {
                "clue": 'Desert planet epic of giant sandworms and precious spice',
                "desc": ['desert', 'spice', 'sandworms', 'scifi', 'planet'],
                "core": ['sand', 'empire', 'prophecy', 'futuristic', 'epic'],
                "loose": ['blue', 'eyes', 'water', 'noble', 'cinema'],
            },
        },
    },
    {
        "category": 'A superhero or fictional character',
        "level": 1,
        "targets": {
            'batman': {
                "clue": 'Caped billionaire vigilante guarding Gotham City by night',
                "desc": ['gotham', 'cape', 'vigilante', 'detective', 'dark'],
                "core": ['bat', 'superhero', 'mask', 'gadgets', 'knight'],
                "loose": ['cave', 'billionaire', 'night', 'dc', 'comic'],
            },
            'spider man': {
                "clue": 'Web-slinging New York hero bitten by a radioactive arachnid',
                "desc": ['web', 'spider', 'swinging', 'mask', 'marvel'],
                "core": ['superhero', 'red', 'blue', 'acrobat', 'teen'],
                "loose": ['wall', 'camera', 'city', 'comic', 'hero'],
            },
            'iron man': {
                "clue": 'Genius inventor flying in a powered crimson-and-gold suit',
                "desc": ['armor', 'suit', 'genius', 'flying', 'marvel'],
                "core": ['superhero', 'technology', 'billionaire', 'metal', 'avengers'],
                "loose": ['laser', 'red', 'gold', 'reactor', 'hero'],
            },
            'superman': {
                "clue": 'Kryptonian champion faster than a speeding bullet in a red cape',
                "desc": ['kryptonite', 'flying', 'cape', 'alien', 'strong'],
                "core": ['superhero', 'laser', 'reporter', 'metropolis', 'dc'],
                "loose": ['glasses', 'blue', 'red', 'hero', 'comic'],
            },
            'wonder woman': {
                "clue": 'Amazonian warrior princess wielding a golden lasso of truth',
                "desc": ['amazon', 'lasso', 'shield', 'tiara', 'warrior'],
                "core": ['superhero', 'princess', 'bracelet', 'dc', 'heroine'],
                "loose": ['myth', 'sword', 'island', 'justice', 'strong'],
            },
            'black panther': {
                "clue": 'Regal Wakandan king clad in a vibranium-woven feline suit',
                "desc": ['wakanda', 'claws', 'king', 'africa', 'marvel'],
                "core": ['superhero', 'panther', 'metal', 'suit', 'avengers'],
                "loose": ['purple', 'mask', 'warrior', 'royal', 'agile'],
            },
            'thor': {
                "clue": 'Asgardian god of thunder summoning storms with an enchanted hammer',
                "desc": ['hammer', 'thunder', 'lightning', 'asgard', 'norse'],
                "core": ['superhero', 'marvel', 'cape', 'avengers', 'god'],
                "loose": ['storm', 'viking', 'royal', 'strong', 'mjolnir'],
            },
            'hulk': {
                "clue": 'Gamma-powered emerald giant who grows stronger when enraged',
                "desc": ['green', 'giant', 'smash', 'angry', 'gamma'],
                "core": ['superhero', 'monster', 'strong', 'marvel', 'scientist'],
                "loose": ['rage', 'avengers', 'muscle', 'purple', 'comic'],
            },
            'deadpool': {
                "clue": 'Wisecracking red-suited mercenary who breaks the fourth wall',
                "desc": ['mercenary', 'funny', 'swords', 'red', 'healing'],
                "core": ['antihero', 'marvel', 'mask', 'katana', 'comedy'],
                "loose": ['sarcastic', 'guns', 'comic', 'action', 'mutant'],
            },
            'wolverine': {
                "clue": 'Fierce clawed mutant with an unbreakable metal skeleton',
                "desc": ['claws', 'mutant', 'metal', 'healing', 'fierce'],
                "core": ['marvel', 'xmen', 'blades', 'yellow', 'hero'],
                "loose": ['beard', 'wild', 'canada', 'comic', 'rage'],
            },
            'joker': {
                "clue": 'Chaotic green-haired clown prince of crime haunting Gotham',
                "desc": ['clown', 'villain', 'laugh', 'chaos', 'gotham'],
                "core": ['purple', 'green', 'cards', 'makeup', 'batman'],
                "loose": ['smile', 'crime', 'dc', 'madness', 'comic'],
            },
            'thanos': {
                "clue": 'Purple cosmic warlord seeking six gems to snap away half of life',
                "desc": ['gauntlet', 'stones', 'snap', 'purple', 'villain'],
                "core": ['titan', 'marvel', 'avengers', 'cosmic', 'giant'],
                "loose": ['balance', 'gems', 'armor', 'space', 'cinema'],
            },
            'darth vader': {
                "clue": 'Black-armored Sith lord with a booming mechanical breath',
                "desc": ['sith', 'helmet', 'lightsaber', 'empire', 'villain'],
                "core": ['force', 'black', 'cape', 'space', 'galaxy'],
                "loose": ['breathing', 'father', 'red', 'mask', 'cinema'],
            },
            'harry potter': {
                "clue": 'Lightning-scarred boy wizard studying spells at a magic castle',
                "desc": ['wizard', 'scar', 'wand', 'glasses', 'hogwarts'],
                "core": ['magic', 'broomstick', 'owl', 'spells', 'fantasy'],
                "loose": ['cloak', 'potion', 'school', 'british', 'novel'],
            },
            'sherlock holmes': {
                "clue": 'Razor-sharp London detective solving mysteries by pure deduction',
                "desc": ['detective', 'london', 'deduction', 'mystery', 'pipe'],
                "core": ['clues', 'magnifier', 'watson', 'crime', 'genius'],
                "loose": ['hat', 'violin', 'victorian', 'novel', 'logic'],
            },
            'gandalf': {
                "clue": 'Bearded wandering wizard guiding hobbits against dark forces',
                "desc": ['wizard', 'beard', 'staff', 'magic', 'fantasy'],
                "core": ['gray', 'white', 'ring', 'fellowship', 'wise'],
                "loose": ['hat', 'fireworks', 'pipe', 'quest', 'mentor'],
            },
            'shrek': {
                "clue": 'Grumpy swamp-dwelling green ogre with a talking donkey friend',
                "desc": ['ogre', 'swamp', 'green', 'donkey', 'fairy'],
                "core": ['animated', 'funny', 'princess', 'onion', 'layers'],
                "loose": ['ears', 'castle', 'dragon', 'comedy', 'meme'],
            },
            'spongebob': {
                "clue": 'Cheerful yellow sea sponge flipping burgers inside a pineapple',
                "desc": ['sponge', 'pineapple', 'yellow', 'underwater', 'cartoon'],
                "core": ['burger', 'ocean', 'funny', 'jellyfish', 'bubbles'],
                "loose": ['starfish', 'pants', 'laugh', 'squid', 'nickelodeon'],
            },
            'pikachu': {
                "clue": 'Rosy-cheeked yellow electric mouse with a lightning-bolt tail',
                "desc": ['electric', 'yellow', 'mouse', 'lightning', 'pokemon'],
                "core": ['cute', 'anime', 'tail', 'thunder', 'mascot'],
                "loose": ['nintendo', 'sparks', 'ears', 'trainer', 'pocket'],
            },
            'goku': {
                "clue": 'Spiky-haired Saiyan martial artist firing blazing energy beams',
                "desc": ['saiyan', 'anime', 'martial', 'beam', 'fighting'],
                "core": ['orange', 'golden', 'hair', 'dragon', 'warrior'],
                "loose": ['cloud', 'power', 'training', 'alien', 'hero'],
            },
            'naruto': {
                "clue": 'Orange-clad ninja orphan dreaming of becoming his village leader',
                "desc": ['ninja', 'anime', 'orange', 'fox', 'headband'],
                "core": ['shinobi', 'ramen', 'clone', 'village', 'chakra'],
                "loose": ['kunai', 'scroll', 'manga', 'hero', 'japan'],
            },
            'luffy': {
                "clue": 'Stretchy rubber-bodied pirate captain wearing a straw hat',
                "desc": ['pirate', 'straw', 'hat', 'rubber', 'anime'],
                "core": ['captain', 'crew', 'treasure', 'ocean', 'stretchy'],
                "loose": ['ship', 'meat', 'scar', 'manga', 'adventure'],
            },
            'gojo': {
                "clue": 'Blindfolded white-haired sorcerer wielding limitless cursed energy',
                "desc": ['blindfold', 'sorcerer', 'white', 'anime', 'infinity'],
                "core": ['curse', 'magic', 'teacher', 'eyes', 'strongest'],
                "loose": ['blue', 'domain', 'jujutsu', 'manga', 'cool'],
            },
            'tanjiro': {
                "clue": 'Kind-hearted checkered-cloak swordsman hunting demons for his sister',
                "desc": ['demon', 'sword', 'checkered', 'anime', 'katana'],
                "core": ['water', 'fire', 'slayer', 'sister', 'earrings'],
                "loose": ['scar', 'breathing', 'japan', 'manga', 'hero'],
            },
        },
    },
    {
        "category": 'A video game or franchise',
        "level": 1,
        "targets": {
            'minecraft': {
                "clue": 'Blocky sandbox world of mining diamonds and crafting shelters',
                "desc": ['blocks', 'mining', 'crafting', 'pixel', 'sandbox'],
                "core": ['survival', 'diamond', 'pickaxe', 'building', 'creeper'],
                "loose": ['cube', 'cave', 'zombie', 'portal', 'world'],
            },
            'fortnite': {
                "clue": 'Colorful battle royale island of rapid building and shrinking storms',
                "desc": ['battle', 'island', 'shooter', 'building', 'storm'],
                "core": ['royale', 'glider', 'dance', 'survival', 'victory'],
                "loose": ['bus', 'loot', 'skins', 'squad', 'esports'],
            },
            'valorant': {
                "clue": 'Tactical five-on-five shooter pairing sharp aim with agent powers',
                "desc": ['tactical', 'shooter', 'agents', 'abilities', 'esports'],
                "core": ['team', 'spike', 'weapons', 'rounds', 'competitive'],
                "loose": ['headshot', 'maps', 'smoke', 'flash', 'pc'],
            },
            'roblox': {
                "clue": 'Vast online platform packed with player-created blocky worlds',
                "desc": ['platform', 'avatar', 'blocks', 'virtual', 'online'],
                "core": ['sandbox', 'players', 'building', 'social', 'worlds'],
                "loose": ['obby', 'kids', 'custom', 'minigames', 'studio'],
            },
            'pokemon': {
                "clue": 'Monster-catching RPG adventure to train creatures and earn badges',
                "desc": ['monsters', 'trainer', 'capture', 'pikachu', 'badges'],
                "core": ['nintendo', 'pokeball', 'battle', 'evolution', 'cards'],
                "loose": ['pocket', 'gym', 'anime', 'starter', 'quest'],
            },
            'legend of zelda': {
                "clue": 'Fantasy quest across Hyrule solving dungeons to save a princess',
                "desc": ['hyrule', 'sword', 'princess', 'dungeon', 'nintendo'],
                "core": ['link', 'shield', 'triforce', 'adventure', 'fantasy'],
                "loose": ['puzzles', 'hearts', 'rupees', 'kingdom', 'quest'],
            },
            'super mario': {
                "clue": 'Mustachioed red-capped plumber leaping over pipes and turtles',
                "desc": ['plumber', 'mushroom', 'nintendo', 'jump', 'pipes'],
                "core": ['coins', 'princess', 'castle', 'platformer', 'red'],
                "loose": ['star', 'turtle', 'kart', 'classic', 'arcade'],
            },
            'tetris': {
                "clue": 'Timeless puzzle game rotating falling blocks to clear full rows',
                "desc": ['blocks', 'falling', 'puzzle', 'rotate', 'rows'],
                "core": ['stack', 'classic', 'arcade', 'shapes', 'speed'],
                "loose": ['retro', 'score', 'fit', 'lines', 'russian'],
            },
            'pacman': {
                "clue": 'Chomping yellow circle racing ghosts through a glowing neon maze',
                "desc": ['maze', 'ghosts', 'yellow', 'arcade', 'dots'],
                "core": ['retro', 'classic', 'cherries', 'chase', 'pellet'],
                "loose": ['eat', 'eighties', 'coin', 'score', 'circle'],
            },
            'among us': {
                "clue": 'Spaceship deduction thriller hunting hidden saboteurs aboard a drifting vessel',
                "desc": ['impostor', 'spaceship', 'crewmate', 'deduction', 'tasks'],
                "core": ['sabotage', 'vote', 'emergency', 'vents', 'mystery'],
                "loose": ['beans', 'colors', 'meeting', 'suspect', 'online'],
            },
            'elden ring': {
                "clue": 'Dark open-world fantasy RPG famed for towering bosses and lore',
                "desc": ['fantasy', 'boss', 'dark', 'medieval', 'open'],
                "core": ['sword', 'knight', 'magic', 'horse', 'ring'],
                "loose": ['challenging', 'dragon', 'castle', 'rpg', 'runes'],
            },
            'grand theft auto': {
                "clue": 'Sprawling open-city crime sandbox of fast cars and daring heists',
                "desc": ['cars', 'heist', 'city', 'crime', 'sandbox'],
                "core": ['open', 'missions', 'police', 'driving', 'action'],
                "loose": ['streets', 'radio', 'wanted', 'chase', 'gang'],
            },
            'league of legends': {
                "clue": 'Competitive five-on-five lane arena pushing toward the enemy nexus',
                "desc": ['moba', 'champions', 'lanes', 'esports', 'nexus'],
                "core": ['team', 'turrets', 'strategy', 'jungle', 'competitive'],
                "loose": ['dragon', 'spells', 'rank', 'arena', 'pc'],
            },
            'genshin impact': {
                "clue": 'Anime-style open-world fantasy RPG combining seven elemental powers',
                "desc": ['anime', 'elements', 'fantasy', 'gacha', 'open'],
                "core": ['magic', 'adventure', 'quest', 'world', 'glider'],
                "loose": ['sword', 'party', 'explore', 'mobile', 'rpg'],
            },
            'mobile legends': {
                "clue": 'Fast-paced smartphone five-on-five battle arena huge across Southeast Asia',
                "desc": ['mobile', 'moba', 'heroes', 'lanes', 'esports'],
                "core": ['team', 'towers', 'battle', 'phone', 'rank'],
                "loose": ['jungle', 'skills', 'match', 'arena', 'asia'],
            },
            'dota': {
                "clue": 'Deep tactical battle arena defending ancient strongholds across three lanes',
                "desc": ['moba', 'ancient', 'heroes', 'esports', 'lanes'],
                "core": ['strategy', 'team', 'tournament', 'pc', 'competitive'],
                "loose": ['runes', 'gold', 'items', 'fantasy', 'arena'],
            },
            'counter strike': {
                "clue": 'Classic precision shooter pitting bomb-planting squads against defusers',
                "desc": ['shooter', 'bomb', 'tactical', 'esports', 'weapons'],
                "core": ['rounds', 'team', 'aim', 'pc', 'competitive'],
                "loose": ['smoke', 'flash', 'map', 'knife', 'classic'],
            },
            'call of duty': {
                "clue": 'Blockbuster military first-person shooter franchise with fast multiplayer',
                "desc": ['military', 'shooter', 'war', 'fps', 'multiplayer'],
                "core": ['weapons', 'campaign', 'squad', 'action', 'zombies'],
                "loose": ['sniper', 'map', 'killstreak', 'combat', 'console'],
            },
            'animal crossing': {
                "clue": 'Cozy island life sim decorating homes alongside friendly woodland villagers',
                "desc": ['cozy', 'island', 'villagers', 'nintendo', 'decorate'],
                "core": ['fishing', 'gardening', 'relax', 'house', 'cute'],
                "loose": ['bells', 'bugs', 'seasons', 'furniture', 'chill'],
            },
            'stardew valley': {
                "clue": 'Pixel-art countryside farming RPG growing crops and befriending townsfolk',
                "desc": ['farming', 'pixel', 'crops', 'cozy', 'village'],
                "core": ['seasons', 'mining', 'fishing', 'indie', 'relax'],
                "loose": ['barn', 'seeds', 'romance', 'animals', 'rpg'],
            },
            'god of war': {
                "clue": 'Mythic action saga of a fierce Spartan warrior battling ancient gods',
                "desc": ['spartan', 'mythology', 'axe', 'norse', 'greek'],
                "core": ['gods', 'action', 'blades', 'father', 'epic'],
                "loose": ['playstation', 'giant', 'combat', 'story', 'beard'],
            },
            'cyberpunk': {
                "clue": 'Neon-soaked futuristic metropolis RPG of cybernetic implants and chrome',
                "desc": ['neon', 'futuristic', 'cybernetic', 'city', 'scifi'],
                "core": ['hacker', 'chrome', 'rpg', 'cars', 'dystopian'],
                "loose": ['night', 'implants', 'open', 'tech', 'action'],
            },
        },
    },
    {
        "category": 'A music icon or band',
        "level": 2,
        "targets": {
            'the beatles': {
                "clue": 'Legendary Liverpool quartet that reshaped rock and pop history',
                "desc": ['liverpool', 'rock', 'british', 'quartet', 'classic'],
                "core": ['band', 'sixties', 'guitar', 'pop', 'abbey'],
                "loose": ['vinyl', 'yellow', 'submarine', 'legend', 'songs'],
            },
            'michael jackson': {
                "clue": 'Moonwalking King of Pop famed for Thriller and a sequined glove',
                "desc": ['moonwalk', 'pop', 'glove', 'thriller', 'dance'],
                "core": ['king', 'singer', 'legend', 'eighties', 'stage'],
                "loose": ['fedora', 'music', 'video', 'voice', 'icon'],
            },
            'taylor swift': {
                "clue": 'Record-breaking singer-songwriter touring through musical eras',
                "desc": ['eras', 'pop', 'songwriter', 'guitar', 'concert'],
                "core": ['albums', 'singer', 'country', 'tour', 'lyrics'],
                "loose": ['bracelets', 'midnight', 'grammy', 'fans', 'star'],
            },
            'beyonce': {
                "clue": 'Powerhouse pop and R&B icon celebrated by her devoted Beyhive',
                "desc": ['pop', 'rnb', 'diva', 'queen', 'dance'],
                "core": ['singer', 'grammy', 'stage', 'concert', 'vocal'],
                "loose": ['lemonade', 'gold', 'halo', 'performer', 'icon'],
            },
            'queen': {
                "clue": 'Theatrical British rock band behind Bohemian Rhapsody',
                "desc": ['rock', 'british', 'opera', 'anthem', 'stadium'],
                "core": ['band', 'guitar', 'freddie', 'classic', 'rhapsody'],
                "loose": ['crown', 'piano', 'champions', 'concert', 'legend'],
            },
            'elvis presley': {
                "clue": 'Swivel-hipped King of Rock and Roll from Graceland',
                "desc": ['rock', 'graceland', 'fifties', 'pompadour', 'king'],
                "core": ['singer', 'guitar', 'memphis', 'classic', 'jumpsuit'],
                "loose": ['vegas', 'hound', 'suede', 'legend', 'vintage'],
            },
            'bts': {
                "clue": 'Seven-member South Korean pop powerhouse conquering global charts',
                "desc": ['korean', 'kpop', 'boyband', 'seven', 'seoul'],
                "core": ['pop', 'dance', 'concert', 'army', 'music'],
                "loose": ['purple', 'dynamite', 'idol', 'fans', 'charts'],
            },
            'blackpink': {
                "clue": 'Fierce four-member Korean girl group blending pop and hip-hop',
                "desc": ['korean', 'kpop', 'girl', 'four', 'pink'],
                "core": ['band', 'pop', 'dance', 'seoul', 'concert'],
                "loose": ['fashion', 'rap', 'lightstick', 'stage', 'idol'],
            },
            'twice': {
                "clue": 'Bright nine-member K-pop girl group famous for catchy dance hooks',
                "desc": ['korean', 'kpop', 'nine', 'girl', 'pop'],
                "core": ['dance', 'seoul', 'cheerful', 'band', 'concert'],
                "loose": ['idol', 'candy', 'music', 'charts', 'asia'],
            },
            'eminem': {
                "clue": 'Rapid-fire Detroit lyricist known as Slim Shady',
                "desc": ['rap', 'detroit', 'hiphop', 'lyrics', 'fast'],
                "core": ['rapper', 'microphone', 'rhyme', 'album', 'music'],
                "loose": ['hoodie', 'slim', 'battle', 'grammy', 'verse'],
            },
            'billie eilish': {
                "clue": 'Whispery alt-pop phenomenon known for moody basslines and baggy style',
                "desc": ['pop', 'whisper', 'alternative', 'grammy', 'dark'],
                "core": ['singer', 'neon', 'green', 'moody', 'youth'],
                "loose": ['baggy', 'ocean', 'synth', 'charts', 'modern'],
            },
            'bruno mars': {
                "clue": 'Velvet-voiced funk and pop showman lighting up retro stages',
                "desc": ['funk', 'pop', 'soul', 'dance', 'retro'],
                "core": ['singer', 'hawaii', 'groove', 'grammy', 'band'],
                "loose": ['gold', 'sunglasses', 'smooth', 'concert', 'hit'],
            },
            'ed sheeran': {
                "clue": 'Red-haired British troubadour strumming romantic hits with a loop pedal',
                "desc": ['acoustic', 'guitar', 'british', 'pop', 'romantic'],
                "core": ['singer', 'songwriter', 'loop', 'folk', 'ballad'],
                "loose": ['ginger', 'wedding', 'stadium', 'chords', 'charts'],
            },
            'the weeknd': {
                "clue": 'Falsetto synth-pop star behind Blinding Lights and midnight vibes',
                "desc": ['synth', 'pop', 'rnb', 'falsetto', 'neon'],
                "core": ['singer', 'eighties', 'canadian', 'lights', 'night'],
                "loose": ['suit', 'red', 'album', 'streaming', 'charts'],
            },
            'ariana grande': {
                "clue": 'High-ponytail pop vocalist famous for soaring four-octave whistle notes',
                "desc": ['pop', 'vocals', 'ponytail', 'singer', 'rnb'],
                "core": ['high', 'notes', 'charts', 'broadway', 'concert'],
                "loose": ['glamour', 'sweet', 'hit', 'grammy', 'star'],
            },
            'rihanna': {
                "clue": 'Barbadian pop and beauty mogul behind Umbrella and Diamonds',
                "desc": ['pop', 'rnb', 'umbrella', 'diamonds', 'fashion'],
                "core": ['singer', 'barbados', 'beauty', 'stage', 'icon'],
                "loose": ['halftime', 'red', 'glamour', 'charts', 'hit'],
            },
            'lady gaga': {
                "clue": 'Avant-garde pop chameleon blending theatrical couture with powerhouse vocals',
                "desc": ['theatrical', 'pop', 'fashion', 'piano', 'avant'],
                "core": ['singer', 'costume', 'dance', 'oscar', 'grammy'],
                "loose": ['poker', 'romance', 'monster', 'stage', 'bold'],
            },
            'coldplay': {
                "clue": 'Anthemic British band lighting stadiums with glowing wristbands',
                "desc": ['british', 'band', 'stadium', 'piano', 'rock'],
                "core": ['pop', 'yellow', 'lights', 'concert', 'melodic'],
                "loose": ['stars', 'sky', 'guitar', 'tour', 'chorus'],
            },
            'linkin park': {
                "clue": 'Pioneering rock band fusing heavy guitars with hip-hop verses',
                "desc": ['rock', 'numetal', 'rap', 'guitar', 'loud'],
                "core": ['band', 'hybrid', 'alternative', 'concert', 'drums'],
                "loose": ['numb', 'scream', 'synth', 'twothousands', 'anthem'],
            },
            'nirvana': {
                "clue": 'Seattle grunge trio that defined nineties alternative rock',
                "desc": ['grunge', 'seattle', 'nineties', 'rock', 'guitar'],
                "core": ['band', 'flannel', 'alternative', 'trio', 'punk'],
                "loose": ['teen', 'spirit', 'drums', 'raw', 'classic'],
            },
            'drake': {
                "clue": 'Chart-dominating Toronto rapper and melodic R&B hitmaker',
                "desc": ['rap', 'toronto', 'hiphop', 'rnb', 'canadian'],
                "core": ['rapper', 'streaming', 'charts', 'album', 'owl'],
                "loose": ['beat', 'melody', 'concert', 'modern', 'hit'],
            },
            'adele': {
                "clue": 'Soulful London ballad powerhouse behind Rolling in the Deep',
                "desc": ['soul', 'ballad', 'london', 'vocal', 'british'],
                "core": ['singer', 'piano', 'grammy', 'heartbreak', 'powerful'],
                "loose": ['hello', 'skyfall', 'velvet', 'classic', 'voice'],
            },
            'olivia rodrigo': {
                "clue": 'Grammy-winning pop-rock songwriter behind Drivers License and Sour',
                "desc": ['pop', 'rock', 'teen', 'songwriter', 'ballad'],
                "core": ['singer', 'guitar', 'purple', 'grammy', 'heartbreak'],
                "loose": ['driver', 'sour', 'guts', 'piano', 'charts'],
            },
            'bini': {
                "clue": "Vibrant eight-member Filipino girl group known as the Nation's Girl Group",
                "desc": ['filipino', 'ppop', 'girl', 'eight', 'manila'],
                "core": ['pop', 'dance', 'bright', 'philippines', 'concert'],
                "loose": ['bloom', 'summer', 'idol', 'catchy', 'asia'],
            },
        },
    },
    {
        "category": 'An anime or animated classic',
        "level": 1,
        "targets": {
            'one piece': {
                "clue": 'Grand pirate voyage across treacherous seas for a legendary treasure',
                "desc": ['pirates', 'treasure', 'ocean', 'anime', 'crew'],
                "core": ['luffy', 'ship', 'devil', 'fruit', 'adventure'],
                "loose": ['island', 'straw', 'hat', 'manga', 'voyage'],
            },
            'dragon ball': {
                "clue": 'Martial arts saga gathering seven mystical orbs to summon a wish-granting serpent',
                "desc": ['dragon', 'martial', 'orbs', 'anime', 'saiyan'],
                "core": ['goku', 'wish', 'fighting', 'energy', 'power'],
                "loose": ['tournament', 'golden', 'hair', 'manga', 'classic'],
            },
            'attack on titan': {
                "clue": 'Walled humanity battling towering man-eating giants with grappling gear',
                "desc": ['giants', 'walls', 'blades', 'anime', 'survival'],
                "core": ['titan', 'scouts', 'grapple', 'action', 'dark'],
                "loose": ['freedom', 'cape', 'mystery', 'manga', 'war'],
            },
            'demon slayer': {
                "clue": 'Katana-wielding corps using elemental breathing styles against nocturnal fiends',
                "desc": ['demons', 'katana', 'breathing', 'anime', 'samurai'],
                "core": ['tanjiro', 'sword', 'water', 'fire', 'japan'],
                "loose": ['mask', 'lantern', 'sister', 'manga', 'action'],
            },
            'jujutsu kaisen': {
                "clue": 'High school sorcerers exorcising dark human curses in modern Japan',
                "desc": ['curses', 'sorcerer', 'anime', 'magic', 'battle'],
                "core": ['gojo', 'domain', 'tokyo', 'school', 'action'],
                "loose": ['fingers', 'dark', 'fighting', 'manga', 'supernatural'],
            },
            'death note': {
                "clue": 'Cat-and-mouse detective thriller over a supernatural black ledger',
                "desc": ['notebook', 'detective', 'shinigami', 'anime', 'mystery'],
                "core": ['genius', 'justice', 'names', 'thriller', 'dark'],
                "loose": ['apple', 'pen', 'police', 'manga', 'psychological'],
            },
            'spirited away': {
                "clue": 'Young girl trapped working inside a magical bathhouse for ghostly guests',
                "desc": ['bathhouse', 'spirits', 'ghibli', 'anime', 'magic'],
                "core": ['dragon', 'pigs', 'fantasy', 'japan', 'cinema'],
                "loose": ['gold', 'mask', 'train', 'dream', 'classic'],
            },
            'my hero academia': {
                "clue": 'Superpowered Japanese high school where aspiring champions train their quirks',
                "desc": ['heroes', 'school', 'quirks', 'anime', 'superhero'],
                "core": ['training', 'villains', 'academy', 'action', 'powers'],
                "loose": ['cape', 'class', 'comic', 'manga', 'youth'],
            },
            'chainsaw man': {
                "clue": 'Gritty dark-fantasy anime about a devil hunter with revving blades',
                "desc": ['chainsaw', 'devil', 'hunter', 'anime', 'dark'],
                "core": ['blades', 'action', 'horror', 'dog', 'fighting'],
                "loose": ['urban', 'wild', 'manga', 'supernatural', 'blood'],
            },
            'fullmetal alchemist': {
                "clue": "Two transmuting brothers questing for a legendary philosopher's stone",
                "desc": ['alchemy', 'brothers', 'armor', 'anime', 'magic'],
                "core": ['metal', 'stone', 'transmute', 'adventure', 'fantasy'],
                "loose": ['circle', 'science', 'military', 'manga', 'classic'],
            },
            'bleach': {
                "clue": 'Soul-reaping swordsmen defending the living world from spectral hollows',
                "desc": ['swords', 'souls', 'reaper', 'anime', 'spirits'],
                "core": ['katana', 'hollow', 'bankai', 'action', 'supernatural'],
                "loose": ['black', 'robe', 'orange', 'manga', 'battle'],
            },
            'spy family': {
                "clue": 'Wholesome comedy about a secret agent, assassin, and telepathic child',
                "desc": ['spy', 'family', 'telepath', 'anime', 'comedy'],
                "core": ['secret', 'assassin', 'school', 'peanuts', 'cute'],
                "loose": ['mission', 'dog', 'disguise', 'manga', 'wholesome'],
            },
            'solo leveling': {
                "clue": 'Weakest dungeon hunter awakens a system to grow endlessly stronger',
                "desc": ['dungeon', 'hunter', 'shadows', 'anime', 'level'],
                "core": ['gates', 'monsters', 'korean', 'daggers', 'power'],
                "loose": ['army', 'rpg', 'quests', 'action', 'fantasy'],
            },
            'evangelion': {
                "clue": 'Psychological sci-fi classic of teen pilots inside towering bio-mechs',
                "desc": ['mecha', 'robot', 'pilots', 'anime', 'scifi'],
                "core": ['angels', 'tokyo', 'giant', 'psychological', 'classic'],
                "loose": ['purple', 'nineties', 'apocalypse', 'drama', 'deep'],
            },
            'cowboy bebop': {
                "clue": 'Jazz-fueled space western following stylish bounty hunters',
                "desc": ['jazz', 'space', 'bounty', 'anime', 'western'],
                "core": ['spaceship', 'noir', 'cool', 'classic', 'music'],
                "loose": ['corgi', 'mars', 'retro', 'stylish', 'scifi'],
            },
            'sailor moon': {
                "clue": 'Magical schoolgirls defending Earth by starlight in glowing cosmic tiaras',
                "desc": ['moon', 'magical', 'tiara', 'anime', 'girls'],
                "core": ['planets', 'ribbon', 'cat', 'classic', 'stars'],
                "loose": ['nineties', 'wand', 'crystal', 'manga', 'transform'],
            },
            'totoro': {
                "clue": 'Gentle giant forest spirit waiting beside children at a rainy bus stop',
                "desc": ['forest', 'spirit', 'ghibli', 'anime', 'umbrella'],
                "core": ['cute', 'bus', 'rain', 'acorn', 'gentle'],
                "loose": ['cat', 'countryside', 'tree', 'magic', 'classic'],
            },
            'haikyuu': {
                "clue": 'High-flying underdog high school volleyball anime full of grit',
                "desc": ['volleyball', 'sports', 'team', 'anime', 'jump'],
                "core": ['spike', 'court', 'net', 'school', 'crow'],
                "loose": ['orange', 'match', 'pass', 'manga', 'rivalry'],
            },
            'your name': {
                "clue": 'Romantic comet-crossed anime of two teens mysteriously swapping bodies',
                "desc": ['comet', 'romance', 'body', 'anime', 'time'],
                "core": ['tokyo', 'shrine', 'ribbon', 'memory', 'cinema'],
                "loose": ['twilight', 'meteor', 'tears', 'music', 'love'],
            },
            'the last airbender': {
                "clue": 'Four-element animated epic of a young monk restoring world balance',
                "desc": ['elements', 'water', 'fire', 'earth', 'air'],
                "core": ['bison', 'monk', 'martial', 'animated', 'arrow'],
                "loose": ['nation', 'glider', 'tea', 'journey', 'classic'],
            },
            'adventure time': {
                "clue": 'Surreal candy-kingdom cartoons of a boy and his stretchy yellow dog',
                "desc": ['cartoon', 'dog', 'sword', 'candy', 'fantasy'],
                "core": ['princess', 'funny', 'magical', 'friendship', 'quest'],
                "loose": ['ice', 'crown', 'guitar', 'treehouse', 'quirky'],
            },
            'rick and morty': {
                "clue": 'Wild sci-fi comedy of a mad genius and grandson hopping dimensions',
                "desc": ['portal', 'scifi', 'scientist', 'comedy', 'dimensions'],
                "core": ['cartoon', 'space', 'aliens', 'grandson', 'wild'],
                "loose": ['green', 'garage', 'multiverse', 'satire', 'adult'],
            },
        },
    },
    {
        "category": 'Fictional worlds, items & internet',
        "level": 2,
        "targets": {
            'hogwarts': {
                "clue": 'Enchanted Scottish boarding castle teaching magic to four houses',
                "desc": ['castle', 'wizard', 'magic', 'school', 'houses'],
                "core": ['potter', 'wand', 'owl', 'sorting', 'spells'],
                "loose": ['broomstick', 'train', 'hall', 'fantasy', 'potions'],
            },
            'gotham': {
                "clue": 'Rain-slicked gothic metropolis patrolled from gargoyle rooftops',
                "desc": ['city', 'dark', 'batman', 'gothic', 'crime'],
                "core": ['vigilante', 'night', 'alley', 'signal', 'dc'],
                "loose": ['rain', 'asylum', 'joker', 'comic', 'shadows'],
            },
            'wakanda': {
                "clue": 'Hidden hyper-advanced African nation rich in rare vibranium metal',
                "desc": ['africa', 'hidden', 'vibranium', 'kingdom', 'marvel'],
                "core": ['panther', 'technology', 'shield', 'royal', 'futuristic'],
                "loose": ['metal', 'superhero', 'tribe', 'waterfall', 'cinema'],
            },
            'middle earth': {
                "clue": 'Mythic fantasy continent of shires, elven woods, and volcanic peaks',
                "desc": ['fantasy', 'hobbit', 'elves', 'dwarves', 'ring'],
                "core": ['shire', 'wizards', 'mountains', 'quest', 'tolkien'],
                "loose": ['dragons', 'map', 'swords', 'kingdoms', 'epic'],
            },
            'hyrule': {
                "clue": 'Sunlit fantasy realm of temples, fields, and a sacred golden relic',
                "desc": ['zelda', 'kingdom', 'nintendo', 'fantasy', 'castle'],
                "core": ['link', 'triforce', 'sword', 'adventure', 'temples'],
                "loose": ['horse', 'rupees', 'shield', 'forest', 'game'],
            },
            'bikini bottom': {
                "clue": 'Quirky underwater cartoon town built beneath a tropical lagoon',
                "desc": ['underwater', 'spongebob', 'ocean', 'cartoon', 'town'],
                "core": ['pineapple', 'burger', 'sea', 'coral', 'funny'],
                "loose": ['bubbles', 'rock', 'lagoon', 'fish', 'anchor'],
            },
            'lightsaber': {
                "clue": 'Humming plasma blade wielded by galactic knights and dark lords',
                "desc": ['jedi', 'laser', 'blade', 'sword', 'glowing'],
                "core": ['plasma', 'duel', 'space', 'force', 'galaxy'],
                "loose": ['hilt', 'crystal', 'blue', 'red', 'scifi'],
            },
            'kryptonite': {
                "clue": "Glowing emerald space mineral that drains a hero's strength",
                "desc": ['green', 'crystal', 'superman', 'weakness', 'alien'],
                "core": ['mineral', 'glowing', 'meteor', 'radioactive', 'dc'],
                "loose": ['rock', 'comic', 'villain', 'planet', 'power'],
            },
            'pokeball': {
                "clue": 'Red-and-white pocket sphere thrown to capture wild creatures',
                "desc": ['pokemon', 'sphere', 'capture', 'red', 'white'],
                "core": ['ball', 'trainer', 'monster', 'button', 'throw'],
                "loose": ['pocket', 'nintendo', 'anime', 'gadget', 'round'],
            },
            'infinity gauntlet': {
                "clue": 'Gilded cosmic glove inlaid with six universe-shaping gems',
                "desc": ['glove', 'gems', 'gold', 'thanos', 'snap'],
                "core": ['marvel', 'stones', 'cosmic', 'power', 'avengers'],
                "loose": ['metal', 'armor', 'purple', 'space', 'weapon'],
            },
            'one ring': {
                "clue": 'Cursed golden band forged in fire that turns wearers invisible',
                "desc": ['ring', 'gold', 'invisible', 'cursed', 'fantasy'],
                "core": ['volcano', 'hobbit', 'power', 'inscribed', 'tolkien'],
                "loose": ['precious', 'fire', 'quest', 'dark', 'jewelry'],
            },
            'master sword': {
                "clue": 'Sacred blue-hilted blade sleeping inside a forest pedestal',
                "desc": ['sword', 'zelda', 'blade', 'sacred', 'hyrule'],
                "core": ['nintendo', 'link', 'forest', 'hero', 'fantasy'],
                "loose": ['blue', 'light', 'stone', 'dungeon', 'weapon'],
            },
            'mjolnir': {
                "clue": 'Enchanted storm-forged warhammer liftable only by the worthy',
                "desc": ['hammer', 'thor', 'lightning', 'worthy', 'norse'],
                "core": ['thunder', 'marvel', 'asgard', 'heavy', 'metal'],
                "loose": ['storm', 'flying', 'weapon', 'myth', 'iron'],
            },
            'death star': {
                "clue": 'Moon-sized armored space station armed with a planet-destroying beam',
                "desc": ['station', 'moon', 'laser', 'empire', 'space'],
                "core": ['sphere', 'galaxy', 'scifi', 'weapon', 'vader'],
                "loose": ['trench', 'metal', 'giant', 'rebel', 'cinema'],
            },
            'tiktok': {
                "clue": 'Vertical short-video app fueling viral dances, trends, and sounds',
                "desc": ['video', 'viral', 'dance', 'short', 'social'],
                "core": ['app', 'phone', 'trends', 'music', 'creator'],
                "loose": ['scroll', 'feed', 'algorithm', 'internet', 'clips'],
            },
            'netflix': {
                "clue": 'Red-logo streaming giant famous for binge-watched original series',
                "desc": ['streaming', 'movies', 'series', 'binge', 'red'],
                "core": ['television', 'watch', 'online', 'cinema', 'shows'],
                "loose": ['couch', 'remote', 'popcorn', 'screen', 'chill'],
            },
            'spotify': {
                "clue": 'Green-icon audio app streaming playlists, albums, and yearly recaps',
                "desc": ['music', 'streaming', 'playlist', 'audio', 'green'],
                "core": ['songs', 'album', 'podcast', 'headphones', 'app'],
                "loose": ['shuffle', 'wrapped', 'listen', 'tracks', 'online'],
            },
            'youtube': {
                "clue": 'Global video platform of creators, tutorials, vlogs, and play buttons',
                "desc": ['video', 'channel', 'creator', 'subscribe', 'online'],
                "core": ['streaming', 'watch', 'internet', 'red', 'uploads'],
                "loose": ['vlog', 'comments', 'tutorial', 'views', 'screen'],
            },
            'discord': {
                "clue": 'Community chat hub of voice channels, servers, and gamer hangouts',
                "desc": ['chat', 'voice', 'server', 'gaming', 'community'],
                "core": ['online', 'friends', 'channels', 'app', 'call'],
                "loose": ['mic', 'emoji', 'bot', 'ping', 'internet'],
            },
            'twitch': {
                "clue": 'Purple live-broadcast platform where gamers stream to scrolling chats',
                "desc": ['livestream', 'gaming', 'purple', 'chat', 'broadcast'],
                "core": ['streamer', 'online', 'esports', 'video', 'live'],
                "loose": ['emotes', 'camera', 'follow', 'subscribe', 'internet'],
            },
            'meme': {
                "clue": 'Viral captioned joke or image remixed endlessly across the web',
                "desc": ['viral', 'funny', 'internet', 'joke', 'image'],
                "core": ['caption', 'humor', 'social', 'trend', 'share'],
                "loose": ['laugh', 'template', 'post', 'culture', 'screen'],
            },
            'cosplay': {
                "clue": 'Handcrafted fan hobby dressing up as favorite game or anime icons',
                "desc": ['costume', 'anime', 'character', 'convention', 'dress'],
                "core": ['fandom', 'wig', 'props', 'craft', 'photo'],
                "loose": ['makeup', 'armor', 'stage', 'creative', 'hobby'],
            },
            'esports': {
                "clue": 'Pro-level competitive video gaming played in roaring arenas',
                "desc": ['gaming', 'tournament', 'competitive', 'pro', 'arena'],
                "core": ['team', 'championship', 'players', 'league', 'broadcast'],
                "loose": ['trophy', 'pc', 'crowd', 'match', 'coach'],
            },
            'streamer': {
                "clue": 'Online entertainer broadcasting live gameplay and commentary on camera',
                "desc": ['live', 'gaming', 'broadcast', 'camera', 'chat'],
                "core": ['online', 'microphone', 'video', 'creator', 'audience'],
                "loose": ['twitch', 'youtube', 'chair', 'headset', 'internet'],
            },
        },
    },
]

# ===========================================================================
# 4. HANDCRAFTED STAGE-1 RIDDLES FOR EVERY EXPANDED WORD
# ===========================================================================
EXTRA_RIDDLES = {
    "iceland": "Fire boils beneath my crust while ancient blue rivers of ice crown my peaks.",
    "morocco": "Spiced lantern markets hum at my heart where mountain trails meet golden dunes.",
    "peru": "My terraced stone cities touch the clouds where highland flocks roam.",
    "portugal": "Blue-painted tiles line my sunlit hills overlooking a restless western ocean.",
    "switzerland": "Snowy summits ring my quiet valleys where precision ticks inside every pocket.",
    "vietnam": "Emerald limestone pillars rise from my bays while fragrant broth steams at dawn.",
    "kenya": "Golden grasslands stretch beneath wide skies thundered by seasonal hooves.",
    "ireland": "Rain keeps my forty shades of green glowing along towering Atlantic cliffs.",
    "thailand": "Gilded spires shimmer above floating markets and warm tropical shores.",
    "chile": "Stretched thin between high cordillera and sea, I reach from driest sand to polar ice.",
    "venice": "Streets of water weave past my marble arches, crossed silently by slender oars.",
    "kyoto": "Vermilion gates climb my wooded hills where quiet gardens rake stone into waves.",
    "istanbul": "Two continents shake hands across my narrow strait beneath domed silhouettes.",
    "prague": "A hundred gothic spires keep watch over my cobblestone bridges and gilded clock.",
    "sydney": "White sculpted sails gleam above my sunlit harbor and surf-lined coves.",
    "cairo": "An ancient river feeds my bustling lanes under the gaze of timeless triangles.",
    "glacier": "I march slower than a whisper, yet my frozen weight carves mountains into valleys.",
    "canyon": "Patient water spent ages slicing through red rock to leave my echoing walls behind.",
    "archipelago": "I am a necklace of green stepping-stones scattered across wide blue water.",
    "oasis": "In an ocean of thirst, my palms guard a cool mirror of life.",
    "fjord": "Sheer stone walls plunge straight into my deep, narrow saltwater corridor.",
    "plateau": "I climb steep like a mountain, yet greet the sky with a level horizon.",
    "geyser": "Boiling patience builds deep below until I hurl a column of steam skyward.",
    "phoenix": "When my bright chapter burns to dust, I wake anew with fresher feathers.",
    "kraken": "Deep below the keel my coiled arms wait to pull proud masts under.",
    "pegasus": "Four hooves beat the wind as snowy wings carry me above the clouds.",
    "sphinx": "Answer my puzzle wisely and pass; stumble, and my stone gaze seals your fate.",
    "centaur": "Half forest runner, half keen-eyed archer—I gallop where myth meets wilderness.",
    "griffin": "Keen eyes of the sky and fierce strength of the pride guard my gleaming hoard.",
    "mermaid": "Above the foam I wear a human smile; below, shimmering scales steer my course.",
    "minotaur": "Twisting stone halls keep me hidden at the center, waiting for bold footsteps.",
    "catapult": "Wound tight with twisted rope, my wooden arm flings stone across castle walls.",
    "crossbow": "Drawn back and locked in wood, one pull sends my iron bolt flying straight.",
    "boomerang": "Send me spinning across the open field and I curve faithfully back to your palm.",
    "halberd": "Part spear for reach, part axe for bite—I stood watch at every medieval gate.",
    "gauntlet": "Plates of iron hug every knuckle; drop me on the ground to invite a duel.",
    "origami": "No glue or scissors touch me—only crisp folds turning a flat sheet into flight.",
    "mosaic": "Broken scraps of colored glass find harmony when set side by side in my frame.",
    "calligraphy": "Guided by breath and dark ink, I turn simple words into graceful visual dance.",
    "haiku": "Three brief breaths capture a passing season and leave silence humming after.",
    "fresco": "Painted fast before wet plaster dries, my colors become one with the wall itself.",
    "nebula": "I am a painted nursery of glowing dust where infant suns first open their eyes.",
    "eclipse": "For a few hushed minutes, day wears a silver ring and borrows night's shadow.",
    "meteor": "I race through darkness in a single bright farewell before vanishing into mist.",
    "constellation": "Ancient storytellers drew invisible lines between distant sparks to name me.",
    "satellite": "Silent above the clouds, I circle endlessly while bouncing voices across oceans.",
    "supernova": "In one blinding farewell, I outshine billions of neighbors and scatter new stardust.",
    "telescope": "Hold your eye to my glass and distant worlds step politely closer.",
    "microscope": "I shrink giants into nothing and reveal whole bustling cities in a single drop.",
    "compass": "Spin me in any storm—my faithful trembling needle always remembers home.",
    "hourglass": "Turn me on my head and watch silent golden grains trade top for bottom.",
    "barometer": "Before a single raindrop falls, my needle senses the sky growing heavy.",
    "prism": "One plain beam enters my clear side and leaves dressed in seven vivid bands.",
    "pendulum": "Gravity pulls me down and momentum lifts me back, keeping steady rhythm.",
    "obsidian": "Born from cooling fire, my mirror-black edge cuts sharper than worked iron.",
    "amber": "Golden tears of ancient trees hardened into treasure around tiny trapped wings.",
    "emerald": "I trap the lush heart of a spring forest inside facets of glowing green.",
    "sapphire": "Deep as midnight water and stubbornly hard, I crown rings with royal blue.",
    "titanium": "Light as a whisper yet fierce in strength, I sheath wings built for the sky.",
    "quartz": "Clear facets hide inside my rock, humming steadily to keep modern time.",
    "marble": "Pale stone laced with quiet veins, waiting for a chisel to set a figure free.",
    "drone": "Four tiny whirring wings carry my unblinking eye high above rooftops.",
    "hologram": "Reach through me and your hand meets only air—I am shape woven from pure light.",
    "microchip": "Smaller than a fingernail, millions of silent switches race inside my silicon.",
    "firewall": "Unwanted knocks stop at my invisible gate while trusted traffic glides through.",
    "podcast": "Voices travel straight to your ears in episodes whenever you press play.",
    "juggle": "Two hands keep three spinning arcs alive—pause a second and gravity wins.",
    "sculpt": "I free hidden faces from clay or stone one patient stroke at a time.",
    "sprint": "Every muscle explodes forward for a breathless flash toward the finish tape.",
    "weave": "Over, under, back and forth—single threads lock together into sturdy cloth.",
    "whisper": "Too soft for a crowded room, I carry secrets cleanly to a single waiting ear.",
    "ignite": "One small spark wakes sleeping timber into a bright roaring life.",
    "soar": "Wings spread wide without a flap, I climb invisible warm staircases of air.",
    "nostalgia": "An old melody unlocks me—half warm smile, half ache for days gone by.",
    "euphoria": "My sudden rush lifts feet off the floor in pure, weightless celebration.",
    "serenity": "No storm rattles my windows; I am the quiet harbor inside a calm mind.",
    "gratitude": "I turn what you already hold into plenty with a single warm thank-you.",
    "curiosity": "Locked boxes and unanswered whys pull me forward without ever tiring.",
    "resilience": "Knocked down by heavy weather, I bend cleanly and rise steadier than before.",
    "luminous": "Even when every lamp goes out, I keep a gentle glow shining around my edges.",
    "whimsical": "I tip my hat to playful daydreaming and turn ordinary corners into storybooks.",
    "tenacious": "Once I set my teeth into a challenge, storms cannot pry me loose.",
    "tranquil": "Not a ripple stirs my glass-smooth hush in the cool light of early morning.",
    "ornate": "Every inch of my surface blooms with gilded curls and painstaking craft.",
    "arid": "Clouds pass me by without a drop, leaving my baked floor cracked and dusty.",
    "avocado": "Rough dark armor hides my creamy green heart wrapped around one smooth stone.",
    "pomegranate": "Break my crimson leather skin to uncover chambers packed with ruby jewels.",
    "mango": "Golden summer sunshine hides sweet fragrant nectar around my flat inner stone.",
    "kiwi": "A fuzzy brown coat disguises my bright green center ringed in tiny dark seeds.",
    "blueberry": "Tiny indigo pearls of summer bursting bright inside warm morning batter.",
    "coconut": "High atop leaning palms my fibrous shell guards crisp white meat and clear water.",
    "fig": "Soft purple teardrop holding honeyed crimson seeds from sun-baked Mediterranean boughs.",
    "croissant": "Dozens of buttery layers puff into a flaky golden crescent fresh from the oven.",
    "pretzel": "Twisted arms folded neatly over my chest, I wear bright crystals of coarse salt.",
    "ramen": "Coiled noodles swim in steaming savory richness crowned with tender toppings.",
    "pancake": "Poured round onto hot iron and stacked high beneath a waterfall of amber syrup.",
    "dumpling": "Pinched shut in tender dough, I hide warm savory treasure in a single bite.",
    "lasagna": "Sheet after sheet of pasta, sauce, and melted cheese bake bubbling in my pan.",
    "waffle": "Pressed crisp in iron grids, my tiny squares catch every drop of sweet syrup.",
    "espresso": "Small in cup yet mighty in kick, I wear a velvety tan crown of crema.",
    "lemonade": "Squeezed tart and sweetened over clinking ice, I rescue sweltering afternoons.",
    "smoothie": "Whirling blades marry chilled fruit and cream into a thick colorful sip.",
    "cider": "Orchard apples pressed sweet and warmed with cinnamon welcome crisp autumn nights.",
    "chameleon": "My eyes look two ways at once while my skin borrows whatever leaf I grip.",
    "hedgehog": "Startle my nighttime stroll and I tuck my nose inside a tidy ball of spikes.",
    "cheetah": "Tear-streaked and spotted gold, I outrun every rival in a few blazing seconds.",
    "panda": "Clad in gentle ink and snow, I spend quiet misty days crunching green stalks.",
    "koala": "Cradled high in fragrant gum branches, I doze away most of the afternoon.",
    "otter": "Floating face-up in rushing currents, I use a stone table on my belly.",
    "alpaca": "High mountain winds ruffle my cloud-soft fleece as I hum gently to my herd.",
    "porcupine": "I hurry for no predator—my armored coat leaves a sharp lesson behind.",
    "seahorse": "I swim upright like a tiny chess knight, anchored to kelp by my curled tail.",
    "narwhal": "Beneath polar ice sheets I glide forward with a single spiraled ivory lance.",
    "starfish": "Five slow arms trace sunlit tide pools, and even a lost limb returns in time.",
    "jellyfish": "No bones, no haste—I drift like a glowing lantern trailing stinging ribbons.",
    "walrus": "Thick bristles frame my twin ivory tusks as I sunbathe atop drifting floes.",
    "stingray": "I fly silently through blue water on wide flat wings just above the sand.",
    "peacock": "One proud step unfolds a shimmering green-and-blue constellation of eyes behind me.",
    "flamingo": "Balanced neatly on one slender stilt, my feathers blush bright as sunset.",
    "penguin": "Formal in black and white, I trade the sky to fly swiftly beneath icy waves.",
    "hummingbird": "My blurred wings hum in midair while my needle beak sips sweet floral drops.",
    "pelican": "I plunge from coastal skies and carry home a whole silver catch under my chin.",
    "toucan": "High in emerald treetops my oversized painted beak flashes brighter than fruit.",
    "cactus": "Where rain forgets to visit, my pleated green body hoards cool water behind thorns.",
    "bamboo": "Hollow inside yet remarkably strong, I race skyward faster than any timber.",
    "sunflower": "Crowned with bright golden rays, I follow daylight across summer fields.",
    "lavender": "Purple spikes sway in warm breezes, sending a soothing perfume across the garden.",
    "bonsai": "Centuries of wild forest grace live patiently inside my shallow ceramic dish.",
    "willow": "My slender green curtains trail softly along riverbanks with every passing breeze.",
    "tornado": "A roaring dark finger touches down from bruised clouds, spinning everything aloft.",
    "monsoon": "When seasonal winds turn, my warm relentless curtain drenches parched lands.",
    "blizzard": "Howling gusts erase the horizon in stinging curtains of driving white snow.",
    "rainbow": "Sunbeams meet departing rain to paint my seven-colored bridge across the sky.",
    "avalanche": "One sharp crack on a steep white slope sends my thundering wave downhill.",
    "wrench": "My sturdy steel jaws clamp tight and turn stubborn bolts until they yield.",
    "chisel": "Tapped gently along the grain, my beveled steel edge peels wood into clean form.",
    "bellows": "Squeeze my wooden handles and my leather lungs roar dying embers back to life.",
    "crowbar": "A hooked bar of stubborn iron that turns small leverage into mighty lift.",
    "blowtorch": "A sharp hiss lights my focused blue tongue hot enough to bend stubborn metal.",
    "accordion": "Folded lungs breathe music between my palms as fingers dance across ivory keys.",
    "harmonica": "Tucked inside a shirt pocket, I turn simple breath into lonesome railcar melodies.",
    "saxophone": "Curved in gleaming brass, my velvety reed voice rules late-night jazz clubs.",
    "xylophone": "Twin mallets skip along my wooden ladder, ringing bright crisp notes.",
    "ukulele": "Four cheerful strings strummed under palm trees bring instant island sunshine.",
    "bagpipes": "Inflated lungs keep my steady drone humming across misty highland valleys.",
    "bicycle": "Two slim wheels stay upright only while your feet keep turning my chain.",
    "tractor": "Massive ribbed tires rumble steadily across rich soil, pulling rows straight.",
    "ambulance": "Flashing beacons part busy traffic as I race help straight to the scene.",
    "rickshaw": "Nimble wheels weave effortlessly through lively markets where larger cars stall.",
    "bulldozer": "Cleated steel tracks crawl forward while my broad front blade reshapes the earth.",
    "submarine": "Hidden beneath dark waves, I peer at the surface through a single glass eye.",
    "helicopter": "Spinning overhead blades lift me straight into the air without needing a runway.",
    "parachute": "Packed tight until the leap, I blossom wide in midair to turn a fall into a float.",
    "kayak": "One double-ended blade slices left and right to steer my slim hull through rapids.",
    "gondola": "Sleek and dark along quiet canals, I glide smoothly under arched stone bridges.",
    "lighthouse": "Through midnight fog and crashing spray, my sweeping eye keeps ships off the rocks.",
    "windmill": "Tall wooden sails catch passing gusts and turn invisible air into ground flour.",
    "observatory": "My silver dome parts after dusk so curious eyes can study distant galaxies.",
    "greenhouse": "Clear panes trap gentle warmth so fragile blooms thrive even while snow falls outside.",
    "aquarium": "Walk beside my glowing blue walls and watch whole coral reefs swim past dry shoes.",
    "labyrinth": "Every turn looks familiar inside my stone walls—carry a thread if you hope to leave.",
    "kaleidoscope": "One small twist tumbles bright shards into fresh symmetrical jewels before your eye.",
    "typewriter": "Metal hammers leap onto crisp paper, ringing a tiny bell at the end of every line.",
    "gramophone": "A brass flower blooms from my wooden box while a fine needle sings from spinning grooves.",
    "metronome": "Back and forth my weighted wand ticks so every musician stays true to the beat.",
    "abacus": "Before silicon chips existed, nimble fingers slid my wooden beads to tally fortunes.",
    "refrigerator": "My quiet cold hum greets you with a soft glow whenever midnight hunger strikes.",
    "trampoline": "Stretched tight on coiled steel, I trade every downward step for a joyful flight.",
    "carousel": "Painted steeds rise and dip in bright circles while cheerful organ pipes play.",
    "archery": "Steady breath, drawn bowstring, and a single feathered flight aimed at gold.",
    "fencing": "Masked rivals dart forward and back in a lightning conversation of slender steel.",
    "dominoes": "Spotted tiles wait patiently in a winding line—nudge the first and watch them race.",
    "hammock": "Tied between two shady trunks, I cradle lazy afternoons in a gentle breeze.",
    "blacksmith": "Sparks fly beneath my heavy hammer as I coax stubborn red iron into shape.",
    "astronaut": "Wrapped in white armor and gold visor, I drift weightless above a blue curve.",
    "architect": "Before a single brick is laid, whole towers rise neatly across my drafting desk.",
    "alchemist": "Among glowing retorts and cryptic notes, I sought the secret to turning lead into gold.",
    "cartographer": "With compass, scale, and steady ink, I shrink vast oceans onto a single page.",
    "librarian": "Among hushed aisles of endless worlds, I know the exact shelf for every question.",
    "skillet": "Seasoned dark iron holds blazing heat cleanly from stovetop straight to table.",
    "whisk": "Looping steel wires spin fast through bowls, folding air into light golden peaks.",
    "colander": "Pour boiling pasta into my perforated belly and watch steam rise while water escapes.",
    "kettle": "Silent while warming on the burner, I sing a sharp whistle once ready to pour.",
    "cauldron": "Round, heavy, and blackened by hearth smoke, I simmer rich brews over open flames.",
    "tuxedo": "Crisp black lapels and gleaming trim mark me for the grandest evening celebrations.",
    "kimono": "Folded smoothly in patterned silk and belted wide, I carry centuries of grace.",
    "sweater": "Rows of soft knitted wool wrap warm comfort around crisp autumn mornings.",
    "backpack": "Zip your essentials inside my pockets and sling my twin straps over your shoulders.",
    "umbrella": "Folded slim in sunshine, I bloom above your head the instant storm clouds open.",
    # Pop Culture & Media Riddles (Chunk 2)
    'star wars': 'Long ago and far beyond our sky, glowing blades clash between light and dark empires.',
    'jurassic park': 'Ancient DNA trapped in golden resin wakes thunderous giants inside a fenced island.',
    'titanic': 'An unsinkable floating palace meets midnight frost, leaving a timeless sea romance behind.',
    'stranger things': 'Bicycles race past flickering eighties bulbs while a dark mirror world creeps beneath town.',
    'breaking bad': 'A quiet classroom chemist trades chalk for desert dust and a dangerous double life.',
    'squid game': 'Childhood playground contests turn deadly for numbered contestants chasing a golden piggy bank.',
    'game of thrones': 'Rival banners scheme beneath coming winter while winged fire reshapes an iron seat.',
    'toy story': 'The moment footsteps leave the bedroom, plastic heroes and stuffed friends spring to life.',
    'the matrix': 'Choose the red pill over comfort and watch green falling code reveal a hidden cage.',
    'inception': 'A spinning metal top is the only anchor inside a heist built from dreams within dreams.',
    'interstellar': 'Gravity bends minutes into decades as explorers cross a distant cosmic tunnel for humanity.',
    'the godfather': 'Behind hushed family weddings and quiet favors, an empire rules with offers none refuse.',
    'lord of the rings': 'Small bare feet carry an unbearable golden burden across kingdoms toward volcanic fire.',
    'finding nemo': 'A worried father braves sharks and ocean currents to bring his bright little swimmer home.',
    'lion king': 'Exiled from sunlit cliffs, a young heir must remember who he is and return to roar.',
    'frozen': 'One sister hides winter inside her fingertips while the other braves blizzards to thaw her heart.',
    'hunger games': 'A volunteer archer steps into a televised arena where only one tribute may walk out.',
    'the office': 'Awkward glances straight into the lens turn ordinary paper sales into workplace comedy gold.',
    'friends': 'Six twenty-somethings share oversized mugs, an orange couch, and every twist of city life.',
    'peaky blinders': 'Tailored tweed, smoky brick alleys, and razor-stitched flat caps rule postwar streets.',
    'the mandalorian': 'A silent helmeted wanderer breaks his own code to guard a tiny green stowaway.',
    'black mirror': "Stare into a dark glass screen and watch tomorrow's shiny inventions twist into nightmares.",
    'barbie': 'Stepping out of a spotless pink paradise reveals that the real world is far messier.',
    'dune': "Across endless scorching sands, colossal burrowing beasts guard the universe's most precious spice.",
    'batman': 'No superpowers—just a dark cape, sharp wits, and a glowing signal in the midnight sky.',
    'spider man': 'Swinging between skyscrapers on silver silk, he learns great power carries great responsibility.',
    'iron man': 'A glowing chest core powers a flying crimson shell forged by a brilliant, witty mind.',
    'superman': 'Born under a distant star, he hides behind glasses until a red cape streaks across the sky.',
    'wonder woman': 'Raised on a hidden island, her golden cord compels pure truth from every rival.',
    'black panther': 'Silent claws of rare metal defend a hidden kingdom draped in royal purple pride.',
    'thor': 'Thunder rolls across the heavens whenever this prince calls his heavy weapon back to hand.',
    'hulk': 'Push a mild scientist past his limit and an unstoppable emerald titan shakes the pavement.',
    'deadpool': 'Twin blades, endless jokes, and a crimson mask that knows you are watching right now.',
    'wolverine': 'Gruff, tireless, and quick to heal, three gleaming metallic blades snap out from each knuckle.',
    'joker': "Painted grin, purple coat, and wild laughter—he turns Gotham's order into a twisted punchline.",
    'thanos': 'Collecting six cosmic jewels, one snap of his armored fingers could halve the universe.',
    'darth vader': 'Heavy mechanical breaths echo down dark corridors ahead of his blazing crimson blade.',
    'harry potter': 'A lightning mark on his brow opened letters to moving staircases, owls, and spellcraft.',
    'sherlock holmes': 'A glance at muddy boots and cufflinks tells this sharp mind what others miss in hours.',
    'gandalf': 'Pointed hat, flowing beard, and a wooden staff—he arrives precisely when he means to.',
    'shrek': 'He only asked for peace in his muddy swamp, yet ended up rescuing royalty with a loud steed.',
    'spongebob': 'Square, porous, and endlessly upbeat, he flips seaside patties beneath an ocean fruit.',
    'pikachu': 'Two rosy cheeks spark with thunderbolts beside a jagged yellow tail.',
    'goku': 'Always hungry for a meal or a tougher rival, his spiky hair turns blazing gold in battle.',
    'naruto': 'Once lonely in a bright orange jacket, his shadow clones and grit won an entire village.',
    'luffy': 'Stretching arms like rubber beneath a treasured straw brim, he sails to be pirate king.',
    'gojo': 'Behind a dark blindfold shine limitless eyes that no enemy strike can ever touch.',
    'tanjiro': 'Guided by keen scent and a gentle heart, he swings a dark blade to save his sister.',
    'minecraft': 'Punch a square tree at sunrise and build anything from mud huts to castles before dark.',
    'fortnite': 'Leap from a flying bus, gather gear, build fast towers, and outlast ninety-nine rivals.',
    'valorant': 'Plant or defuse the spike with razor aim and elemental tricks across tense tactical rounds.',
    'roblox': 'One blocky doorway opens millions of obstacle courses, tycoons, and worlds built by players.',
    'pokemon': 'Choose your starter, roam tall grass, collect eight badges, and catch them all.',
    'legend of zelda': 'Green tunic, ancient temples, and a silent hero drawing a sacred blade to rescue a realm.',
    'super mario': 'Stomp shells, shatter floating bricks, and leap down emerald pipes to reach the flagpole.',
    'tetris': 'Seven geometric shapes tumble faster and faster—leave no gap or the stack hits the top.',
    'pacman': 'Chomp glowing pellets through neon corridors while four colorful phantoms hunt every turn.',
    'among us': 'Complete ship repairs before the lights cut out—and watch who slips out of the vents.',
    'elden ring': 'Ride across shattered golden lands where towering foes test every dodge and swing.',
    'grand theft auto': 'Roam neon boulevards, outrun flashing sirens, and plan bold scores across a sprawling city.',
    'league of legends': 'Five champions push three lanes, slay dragons, and shatter the enemy crystal core.',
    'genshin impact': 'Glide across painterly cliffs blending wind, flame, frost, and lightning in a vast quest.',
    'mobile legends': 'Thumb-driven five-on-five clashes push lanes and topple turrets right on a phone screen.',
    'dota': 'Three lanes, deep strategy, and hundreds of heroes battling to fell an ancient fortress.',
    'counter strike': 'Hold the angle, toss a flashbang, and defuse the ticking timer with a split second left.',
    'call of duty': 'Boots on the ground, rapid firefights, and iconic squad campaigns across modern battlefields.',
    'animal crossing': 'Pay off a cozy mortgage by catching butterflies, fishing by moonlight, and greeting neighbors.',
    'stardew valley': 'Trade a grey cubicle for rusty tools, pixel crops, secret mines, and sleepy seasons.',
    'god of war': 'Armed with a frost-bitten axe and scarred past, a warrior teaches his son to survive gods.',
    'cyberpunk': 'Rain reflects glowing billboards off chrome limbs inside a restless city of future rebels.',
    'the beatles': 'Four lads crossed a famous London zebra stripe and changed popular music forever.',
    'michael jackson': 'A single sparkling glove, a tipped fedora, and steps that glided backward effortlessly.',
    'taylor swift': 'From country porch strings to shimmering stadium eras, her diary became global anthems.',
    'beyonce': 'Commanding every stage with thunderous vocals and razor choreography, her hive bows.',
    'queen': 'Stomping stadium beats and operatic rock harmonies crowned their unforgettable frontman.',
    'elvis presley': 'A curling lip, velvet croon, and blue suede steps shook fifties stages awake.',
    'bts': 'Seven voices from Seoul turned purple oceans and sharp choreography into global history.',
    'blackpink': 'Four fierce icons light up pink-and-noir stages with bold beats and high fashion.',
    'twice': 'Nine bright voices deliver infectious hooks and synchronized charm across packed arenas.',
    'eminem': 'Palms sweaty and syllables flying at lightning speed, this Detroit wordsmith owns the mic.',
    'billie eilish': 'Hushed vocals ride heavy, haunting basslines wrapped in oversized neon style.',
    'bruno mars': 'Slick retro funk, golden grooves, and effortless falsetto keep every dancefloor moving.',
    'ed sheeran': 'One wooden guitar, one loop pedal, and heartfelt stories fill stadiums solo.',
    'the weeknd': 'Shimmering eighties synths and velvet falsetto pulse through neon midnight highways.',
    'ariana grande': 'A sky-high ponytail and effortless whistle notes float over glossy pop hooks.',
    'rihanna': 'From island rhythms to umbrellas and diamonds, her bold style rules music and runways alike.',
    'lady gaga': 'Wild couture meets soaring piano ballads in a fearless theatrical pop spectacle.',
    'coldplay': 'Soaring piano chords turn darkened stadiums into glowing constellations of light.',
    'linkin park': "Crushing guitars collide with raw rap verses to voice a generation's storm.",
    'nirvana': 'Distorted chords and flannel shirts erupted out of rainy Seattle to upend rock.',
    'drake': 'Late-night Toronto beats blend smooth hooks with sharp verses atop streaming charts.',
    'adele': 'One lone spotlight and a thunderous, tender voice turn heartbreak into timeless ballads.',
    'olivia rodrigo': 'Turning diary heartbreak and punk guitars into purple-hued anthems, she took the charts by storm.',
    'bini': 'Eight radiant Filipino voices turned breezy pop anthems into a nationwide bloom.',
    'one piece': 'A thousand chapters of high-sea laughter, tears, and dreams chasing one hidden legend.',
    'dragon ball': 'Collect seven glowing spheres and watch sky-splitting clashes shake entire planets.',
    'attack on titan': 'Behind three towering rings of stone, scouts soar on cables to face giant nightmares.',
    'demon slayer': 'Painted waves and flames dance off forged blades through moonlit historical Japan.',
    'jujutsu kaisen': 'Swallowing a cursed relic pulls an athletic teen into a hidden war of sorcerers.',
    'death note': 'Write a name on its paper and fate answers—sparking a silent duel between two geniuses.',
    'spirited away': 'Cross an empty tunnel into a lantern-lit bathhouse realm where forgetting your name traps you.',
    'my hero academia': 'Born quirkless in a world of costumed legends, a determined teen inherits a blazing torch.',
    'chainsaw man': 'Rev a cord in his chest and a broke teen becomes a roaring devil-hunting hurricane.',
    'fullmetal alchemist': 'Equivalent exchange governs every transmutation as two brothers seek to restore what was lost.',
    'bleach': "An orange-haired teen borrows a soul reaper's towering blade to guard the unseen world.",
    'spy family': "None of them know the others' secret jobs—except the pink-haired child reading their minds.",
    'solo leveling': 'Left for dead in a hidden shrine, the weakest hunter unlocks a private quest to rise alone.',
    'evangelion': 'Beneath a futuristic fortress city, reluctant teens pilot towering biomechanical giants.',
    'cowboy bebop': 'Smooth horns wail while broke spacefaring drifters chase bounties across dusty moons.',
    'sailor moon': 'Spinning ribbons and lunar light transform a clumsy teen into a planetary guardian.',
    'totoro': 'Listen to the wind in ancient camphor trees and a giant fuzzy neighbor may share your umbrella.',
    'haikyuu': 'A short spiker leaps like a crow above the net to prove height never decides the match.',
    'your name': "Two strangers wake in each other's shoes while a split comet arcs across twilight skies.",
    'the last airbender': "Frozen in ice for a century, a playful nomad must master four elements before comet's fall.",
    'adventure time': 'Grab your friends and explore colorful post-apocalyptic lands of candy and ice crowns.',
    'rick and morty': 'One green swirling doorway drags an anxious teen across bizarre alternate universes.',
    'hogwarts': 'A talking hat sorts arriving students inside a candlelit Scottish castle hidden from ordinary eyes.',
    'gotham': 'Perpetual mist wraps towering gargoyles and shadowy alleys guarded by a dark silhouette.',
    'wakanda': 'Cloaked behind holographic forests lies a gleaming African utopia built on star-fallen metal.',
    'middle earth': 'From cozy round hillside doors to fiery dark towers, ancient races march across its map.',
    'hyrule': 'Rolling green plains, hidden shrines, and a sacred golden crest await a courageous traveler.',
    'bikini bottom': 'Beneath rolling tropical waves, sea critters commute past a stone head and a fruit house.',
    'lightsaber': 'Press the hilt switch and a humming beam of pure plasma slices through steel doors.',
    'kryptonite': 'A glowing green shard from a lost world that brings even the mightiest hero to his knees.',
    'pokeball': 'Red on top, white below—watch it wobble three times before a click seals the catch.',
    'infinity gauntlet': 'Six luminous gems seated across golden knuckles grant command over space, time, and reality.',
    'one ring': 'Plain gold until touched by flame, its fiery script whispers corruption to whoever wears it.',
    'master sword': 'Forged to banish darkness, this legendary blade waits quietly inside a sunlit woodland grove.',
    'mjolnir': 'Struck in the heart of a dying star, only the truly worthy can lift it an inch off the ground.',
    'death star': 'Mistaken at first for a small moon, its giant dish holds planet-shattering firepower.',
    'tiktok': 'Swipe upward once and vanish into an endless stream of fifteen-second dances and trends.',
    'netflix': 'A famous double chime opens an ocean of movies and cliffhangers that steal your sleep.',
    'spotify': 'Millions of tracks, custom mixes, and a year-end recap glowing inside a bright green circle.',
    'youtube': 'From homemade tutorials to billion-view music videos, creators chase silver and gold plaques here.',
    'discord': 'Hop into a voice channel, drop custom emotes, and squad up across custom community servers.',
    'twitch': 'Purple banners frame live broadcasts where thousands of viewers cheer in fast-scrolling chat.',
    'meme': "A single funny snapshot or phrase mutates overnight into the internet's shared inside joke.",
    'cosplay': 'Foam armor, bright wigs, and careful stitching bring fictional favorites onto convention floors.',
    'esports': 'Packed stadiums roar as pro squads clash pixel-for-pixel for gleaming championship cups.',
    'streamer': 'Ring light glowing and mic live, they entertain thousands of viewers in real time.',
}


# ===========================================================================
# 5. HYBRID SYNTHETIC VOCABULARY (OOV Pop Culture & Modern Terms)
#    For any token absent from data/words.txt, load_engine() computes a unit
#    100D vector from these weighted in-vocab anchors:
#        v_synth = sum(w_j * v_{a_j}) / ||sum(w_j * v_{a_j})||_2
#    Native GloVe words already in data/words.txt are ALWAYS preserved untouched.
# ===========================================================================
SYNTHETIC_VOCAB = {
    'fortnite': [('game', 1.5), ('battle', 1.4), ('shooter', 1.3), ('island', 1.2), ('building', 1.1), ('storm', 1.1), ('survival', 1.1), ('victory', 1.0), ('dance', 0.9)],
    'minecraft': [('blocks', 1.6), ('mining', 1.5), ('crafting', 1.5), ('pixel', 1.4), ('game', 1.3), ('survival', 1.2), ('building', 1.2), ('world', 1.0), ('cave', 0.9)],
    'valorant': [('shooter', 1.6), ('tactical', 1.5), ('game', 1.4), ('agents', 1.3), ('team', 1.2), ('bomb', 1.1), ('weapons', 1.1), ('abilities', 1.0), ('competitive', 1.0)],
    'roblox': [('game', 1.5), ('virtual', 1.4), ('blocks', 1.3), ('avatar', 1.3), ('online', 1.3), ('players', 1.2), ('building', 1.2), ('sandbox', 1.1), ('kids', 0.9)],
    'genshin': [('japanese', 1.4), ('fantasy', 1.5), ('adventure', 1.4), ('magic', 1.3), ('elements', 1.3), ('game', 1.4), ('world', 1.1), ('quest', 1.1), ('sword', 1.0)],
    'elden': [('fantasy', 1.5), ('medieval', 1.4), ('knight', 1.3), ('dragon', 1.3), ('dark', 1.2), ('sword', 1.2), ('boss', 1.2), ('ring', 1.1), ('magic', 1.0)],
    'stardew': [('farming', 1.6), ('village', 1.4), ('crops', 1.4), ('pixel', 1.3), ('game', 1.4), ('cozy', 1.2), ('seasons', 1.2), ('fishing', 1.1), ('valley', 1.1)],
    'dota': [('strategy', 1.5), ('battle', 1.5), ('arena', 1.5), ('heroes', 1.4), ('team', 1.3), ('game', 1.4), ('tournament', 1.3), ('online', 1.2), ('competitive', 1.2)],
    'pacman': [('arcade', 1.7), ('maze', 1.6), ('ghosts', 1.5), ('yellow', 1.4), ('retro', 1.4), ('game', 1.5), ('classic', 1.3), ('dots', 1.2), ('eighties', 1.1)],
    'zelda': [('adventure', 1.6), ('princess', 1.5), ('sword', 1.5), ('shield', 1.4), ('fantasy', 1.5), ('nintendo', 1.6), ('kingdom', 1.4), ('dungeon', 1.3), ('quest', 1.4)],
    'pokemon': [('monsters', 1.7), ('nintendo', 1.6), ('cartoon', 1.4), ('cards', 1.4), ('trainer', 1.5), ('pocket', 1.3), ('battle', 1.3), ('game', 1.5), ('japanese', 1.3)],
    'pikachu': [('electric', 1.7), ('yellow', 1.6), ('mouse', 1.5), ('lightning', 1.6), ('cute', 1.4), ('cartoon', 1.4), ('tail', 1.3), ('mascot', 1.3), ('nintendo', 1.4)],
    'pokeball': [('ball', 1.6), ('sphere', 1.5), ('capture', 1.4), ('red', 1.2), ('white', 1.1), ('monster', 1.4), ('trainer', 1.4), ('pocket', 1.2), ('nintendo', 1.3)],
    'hyrule': [('kingdom', 1.6), ('fantasy', 1.5), ('castle', 1.4), ('nintendo', 1.5), ('adventure', 1.4), ('sword', 1.3), ('princess', 1.3), ('forest', 1.1), ('quest', 1.2)],
    'triforce': [('golden', 1.6), ('triangle', 1.5), ('sacred', 1.4), ('fantasy', 1.4), ('nintendo', 1.5), ('kingdom', 1.3), ('magic', 1.3), ('courage', 1.2), ('wisdom', 1.2)],
    'creeper': [('green', 1.5), ('monster', 1.5), ('explode', 1.6), ('blocks', 1.4), ('pixel', 1.4), ('game', 1.3), ('cave', 1.2), ('survival', 1.2)],
    'crewmate': [('astronaut', 1.6), ('spaceship', 1.6), ('game', 1.4), ('tasks', 1.4), ('mystery', 1.3), ('team', 1.3), ('space', 1.2), ('colored', 1.1)],
    'impostor': [('traitor', 1.6), ('deceiver', 1.6), ('disguise', 1.5), ('fake', 1.5), ('sabotage', 1.4), ('mystery', 1.3), ('secret', 1.3), ('spy', 1.2)],
    'cyberpunk': [('futuristic', 1.6), ('neon', 1.6), ('cybernetic', 1.5), ('hacker', 1.5), ('city', 1.3), ('dystopian', 1.4), ('technology', 1.3), ('chrome', 1.2)],
    'esports': [('gaming', 1.7), ('tournament', 1.6), ('competitive', 1.6), ('players', 1.5), ('arena', 1.3), ('team', 1.3), ('championship', 1.4), ('video', 1.2)],
    'moba': [('strategy', 1.6), ('arena', 1.6), ('team', 1.5), ('heroes', 1.5), ('lanes', 1.4), ('game', 1.5), ('online', 1.3), ('competitive', 1.4)],
    'mmorpg': [('online', 1.6), ('fantasy', 1.5), ('role', 1.4), ('multiplayer', 1.6), ('quest', 1.5), ('guild', 1.4), ('game', 1.5), ('world', 1.2)],
    'rpg': [('role', 1.5), ('fantasy', 1.5), ('quest', 1.5), ('adventure', 1.4), ('level', 1.4), ('game', 1.5), ('magic', 1.3), ('story', 1.3)],
    'fps': [('shooter', 1.7), ('first', 1.3), ('person', 1.2), ('weapons', 1.5), ('aim', 1.4), ('game', 1.5), ('combat', 1.4), ('multiplayer', 1.3)],
    'gacha': [('lottery', 1.6), ('capsule', 1.5), ('spin', 1.5), ('rare', 1.4), ('collect', 1.4), ('game', 1.4), ('mobile', 1.3), ('prize', 1.3)],
    'sandbox': [('building', 1.6), ('creative', 1.5), ('open', 1.4), ('world', 1.4), ('game', 1.5), ('explore', 1.3), ('blocks', 1.2), ('freedom', 1.2)],
    'platformer': [('jump', 1.6), ('arcade', 1.5), ('levels', 1.5), ('game', 1.5), ('mario', 1.4), ('retro', 1.3), ('coins', 1.3), ('classic', 1.2)],
    'multiplayer': [('online', 1.6), ('players', 1.6), ('team', 1.5), ('game', 1.6), ('match', 1.4), ('coop', 1.3), ('lobby', 1.3), ('competitive', 1.3)],
    'respawn': [('revive', 1.6), ('return', 1.4), ('game', 1.5), ('spawn', 1.5), ('player', 1.3), ('checkpoint', 1.4), ('death', 1.2), ('arcade', 1.2)],
    'speedrun': [('fast', 1.6), ('timer', 1.5), ('record', 1.5), ('game', 1.5), ('race', 1.4), ('finish', 1.3), ('skill', 1.3), ('challenge', 1.2)],
    'noob': [('beginner', 1.7), ('rookie', 1.6), ('amateur', 1.5), ('new', 1.3), ('gamer', 1.4), ('online', 1.3), ('player', 1.3), ('inexperienced', 1.4)],
    'nerf': [('weaken', 1.6), ('reduce', 1.5), ('balance', 1.5), ('patch', 1.4), ('game', 1.4), ('power', 1.2), ('update', 1.2)],
    'buff': [('boost', 1.6), ('strengthen', 1.6), ('upgrade', 1.5), ('power', 1.4), ('bonus', 1.4), ('game', 1.3), ('magic', 1.1)],
    'playthrough': [('campaign', 1.5), ('game', 1.6), ('story', 1.4), ('video', 1.3), ('session', 1.4), ('finish', 1.3), ('walkthrough', 1.5)],
    'mlbb': [('mobile', 1.6), ('arena', 1.5), ('heroes', 1.5), ('battle', 1.5), ('team', 1.4), ('game', 1.5), ('phone', 1.3), ('asia', 1.2)],
    'csgo': [('shooter', 1.7), ('tactical', 1.6), ('bomb', 1.4), ('weapons', 1.5), ('team', 1.3), ('competitive', 1.4), ('game', 1.4), ('pc', 1.3)],
    'gta': [('cars', 1.5), ('heist', 1.5), ('city', 1.4), ('crime', 1.5), ('driving', 1.4), ('action', 1.4), ('game', 1.5), ('police', 1.3)],
    'acnh': [('island', 1.5), ('cozy', 1.5), ('nintendo', 1.6), ('villagers', 1.4), ('fishing', 1.3), ('house', 1.3), ('game', 1.5), ('relax', 1.3)],
    'xbox': [('console', 1.7), ('gaming', 1.6), ('controller', 1.6), ('microsoft', 1.6), ('video', 1.4), ('game', 1.5), ('green', 1.1), ('online', 1.2)],
    'playstation': [('console', 1.7), ('sony', 1.7), ('gaming', 1.6), ('controller', 1.6), ('video', 1.4), ('game', 1.5), ('blue', 1.0)],
    'nintendo': [('console', 1.6), ('mario', 1.6), ('gaming', 1.6), ('japanese', 1.4), ('arcade', 1.4), ('family', 1.3), ('game', 1.6), ('classic', 1.3)],
    'killstreak': [('combo', 1.5), ('shooter', 1.6), ('military', 1.4), ('bonus', 1.4), ('streak', 1.5), ('multiplayer', 1.4), ('game', 1.4)],
    'obby': [('obstacle', 1.7), ('course', 1.6), ('jump', 1.5), ('blocks', 1.4), ('game', 1.5), ('online', 1.3), ('parkour', 1.5)],
    'minigames': [('arcade', 1.6), ('short', 1.4), ('games', 1.6), ('party', 1.5), ('fun', 1.4), ('play', 1.3), ('casual', 1.3)],
    'pokedex': [('encyclopedia', 1.6), ('monsters', 1.5), ('database', 1.5), ('nintendo', 1.4), ('catalog', 1.5), ('trainer', 1.4), ('guide', 1.3)],
    'gamer': [('video', 1.6), ('games', 1.7), ('player', 1.6), ('console', 1.5), ('pc', 1.4), ('headset', 1.4), ('controller', 1.4), ('online', 1.3)],
    'battlepass': [('rewards', 1.6), ('tiers', 1.5), ('season', 1.5), ('skins', 1.4), ('game', 1.5), ('unlock', 1.5), ('online', 1.3)],
    'skins': [('costumes', 1.6), ('outfits', 1.6), ('cosmetic', 1.5), ('character', 1.5), ('avatar', 1.5), ('game', 1.4), ('unlock', 1.3)],
    'spiderman': [('spider', 1.7), ('superhero', 1.7), ('web', 1.6), ('marvel', 1.5), ('mask', 1.3), ('york', 1.2), ('hero', 1.3), ('swinging', 1.2)],
    'spidey': [('spider', 1.7), ('superhero', 1.6), ('web', 1.6), ('marvel', 1.5), ('mask', 1.3), ('hero', 1.3), ('comic', 1.2)],
    'ironman': [('iron', 1.5), ('armor', 1.6), ('superhero', 1.7), ('marvel', 1.6), ('suit', 1.5), ('technology', 1.4), ('flying', 1.3), ('genius', 1.3)],
    'deadpool': [('mercenary', 1.6), ('superhero', 1.5), ('marvel', 1.6), ('swords', 1.5), ('comedy', 1.4), ('red', 1.2), ('mask', 1.3), ('comic', 1.3)],
    'thanos': [('villain', 1.7), ('purple', 1.4), ('marvel', 1.6), ('cosmic', 1.5), ('gems', 1.5), ('glove', 1.4), ('giant', 1.3), ('space', 1.2)],
    'wakanda': [('africa', 1.6), ('panther', 1.6), ('superhero', 1.5), ('kingdom', 1.4), ('metal', 1.3), ('hidden', 1.2), ('technology', 1.3), ('marvel', 1.4)],
    'vibranium': [('metal', 1.7), ('shield', 1.6), ('africa', 1.4), ('indestructible', 1.5), ('marvel', 1.5), ('rare', 1.3), ('alloy', 1.4), ('strong', 1.3)],
    'avengers': [('superheroes', 1.7), ('marvel', 1.7), ('team', 1.6), ('heroes', 1.5), ('comic', 1.4), ('cinema', 1.3), ('battle', 1.3), ('earth', 1.2)],
    'mcu': [('marvel', 1.7), ('superheroes', 1.7), ('movies', 1.6), ('cinema', 1.5), ('universe', 1.5), ('comic', 1.4), ('blockbuster', 1.3)],
    'xmen': [('mutants', 1.7), ('superheroes', 1.6), ('marvel', 1.6), ('powers', 1.5), ('team', 1.4), ('comic', 1.4), ('school', 1.2)],
    'gotham': [('city', 1.6), ('batman', 1.7), ('dark', 1.5), ('gothic', 1.5), ('crime', 1.4), ('night', 1.3), ('comic', 1.3), ('vigilante', 1.4)],
    'kryptonite': [('superman', 1.8), ('green', 1.5), ('crystal', 1.5), ('weakness', 1.5), ('alien', 1.4), ('mineral', 1.4), ('glowing', 1.3), ('meteor', 1.3)],
    'batmobile': [('car', 1.6), ('batman', 1.7), ('black', 1.4), ('vehicle', 1.5), ('superhero', 1.5), ('fast', 1.3), ('gadgets', 1.4), ('gothic', 1.2)],
    'mjolnir': [('hammer', 1.8), ('thor', 1.7), ('lightning', 1.6), ('thunder', 1.6), ('norse', 1.5), ('myth', 1.4), ('weapon', 1.4), ('heavy', 1.2)],
    'asgard': [('norse', 1.7), ('mythology', 1.6), ('realm', 1.5), ('gods', 1.6), ('thor', 1.6), ('golden', 1.3), ('bridge', 1.3), ('kingdom', 1.4)],
    'lightsaber': [('jedi', 1.8), ('laser', 1.6), ('sword', 1.6), ('blade', 1.4), ('space', 1.3), ('galaxy', 1.2), ('glowing', 1.2), ('duel', 1.2), ('plasma', 1.1)],
    'sith': [('villain', 1.6), ('dark', 1.5), ('jedi', 1.6), ('space', 1.4), ('empire', 1.5), ('force', 1.5), ('laser', 1.3), ('red', 1.2)],
    'mandalorian': [('bounty', 1.6), ('hunter', 1.5), ('armor', 1.5), ('helmet', 1.5), ('space', 1.5), ('galaxy', 1.4), ('western', 1.3), ('alien', 1.3)],
    'deathstar': [('station', 1.6), ('space', 1.6), ('empire', 1.6), ('laser', 1.5), ('moon', 1.4), ('sphere', 1.4), ('galaxy', 1.4), ('weapon', 1.4)],
    'hogwarts': [('wizard', 1.8), ('magic', 1.7), ('castle', 1.5), ('school', 1.5), ('potter', 1.6), ('wand', 1.4), ('owl', 1.2), ('broomstick', 1.2), ('spells', 1.3)],
    'quidditch': [('broomstick', 1.7), ('flying', 1.5), ('wizard', 1.6), ('sport', 1.5), ('magic', 1.5), ('ball', 1.3), ('goal', 1.3), ('potter', 1.5)],
    'horcrux': [('dark', 1.6), ('magic', 1.6), ('soul', 1.6), ('wizard', 1.5), ('artifact', 1.5), ('cursed', 1.5), ('secret', 1.3), ('potter', 1.4)],
    'gandalf': [('wizard', 1.8), ('beard', 1.5), ('staff', 1.5), ('magic', 1.6), ('fantasy', 1.6), ('tolkien', 1.6), ('wise', 1.4), ('ring', 1.4)],
    'hobbit': [('fantasy', 1.6), ('small', 1.4), ('shire', 1.6), ('ring', 1.6), ('tolkien', 1.7), ('quest', 1.5), ('adventure', 1.4), ('hill', 1.2)],
    'tolkien': [('fantasy', 1.7), ('author', 1.6), ('elves', 1.5), ('ring', 1.6), ('epic', 1.5), ('novel', 1.5), ('wizards', 1.5), ('dwarves', 1.4)],
    'mockingjay': [('bird', 1.5), ('rebellion', 1.6), ('symbol', 1.5), ('dystopian', 1.5), ('archery', 1.5), ('arena', 1.4), ('pin', 1.3), ('heroine', 1.4)],
    'sandworms': [('giant', 1.6), ('desert', 1.7), ('worms', 1.6), ('sand', 1.6), ('scifi', 1.5), ('planet', 1.4), ('monster', 1.4), ('spice', 1.4)],
    'spongebob': [('sponge', 1.7), ('cartoon', 1.7), ('yellow', 1.5), ('ocean', 1.5), ('pineapple', 1.5), ('funny', 1.4), ('underwater', 1.5), ('nickelodeon', 1.5)],
    'shrek': [('ogre', 1.8), ('swamp', 1.7), ('green', 1.5), ('animated', 1.6), ('donkey', 1.5), ('fairy', 1.4), ('comedy', 1.4), ('princess', 1.3)],
    'pixar': [('animation', 1.7), ('animated', 1.7), ('disney', 1.6), ('movies', 1.6), ('studio', 1.5), ('family', 1.4), ('cinema', 1.4), ('toys', 1.2)],
    'dreamhouse': [('pink', 1.5), ('doll', 1.6), ('mansion', 1.5), ('house', 1.5), ('fashion', 1.4), ('toy', 1.4), ('glamour', 1.3)],
    'antihero': [('hero', 1.5), ('villain', 1.4), ('dark', 1.5), ('rebel', 1.5), ('mercenary', 1.4), ('comic', 1.4), ('flawed', 1.4), ('action', 1.3)],
    'superhero': [('hero', 1.7), ('powers', 1.6), ('cape', 1.6), ('comic', 1.6), ('mask', 1.5), ('marvel', 1.5), ('villain', 1.4), ('justice', 1.4)],
    'superheroes': [('heroes', 1.7), ('powers', 1.6), ('capes', 1.5), ('comics', 1.6), ('marvel', 1.5), ('team', 1.4), ('action', 1.3)],
    'scifi': [('science', 1.6), ('fiction', 1.6), ('space', 1.6), ('future', 1.6), ('aliens', 1.5), ('robots', 1.5), ('galaxy', 1.4), ('technology', 1.4)],
    'multiverse': [('dimensions', 1.7), ('parallel', 1.6), ('universe', 1.7), ('portal', 1.5), ('scifi', 1.5), ('comic', 1.4), ('alternate', 1.5), ('space', 1.3)],
    'anime': [('japanese', 1.7), ('animation', 1.7), ('cartoon', 1.5), ('series', 1.4), ('character', 1.3), ('japan', 1.5), ('drawing', 1.3), ('fantasy', 1.2)],
    'manga': [('japanese', 1.7), ('comic', 1.8), ('book', 1.5), ('drawing', 1.4), ('story', 1.3), ('panels', 1.3), ('japan', 1.5), ('illustration', 1.3)],
    'luffy': [('pirate', 1.8), ('straw', 1.4), ('hat', 1.3), ('rubber', 1.4), ('captain', 1.4), ('ocean', 1.2), ('treasure', 1.3), ('crew', 1.2), ('japanese', 1.3)],
    'gojo': [('sorcerer', 1.6), ('magic', 1.5), ('blindfold', 1.4), ('infinity', 1.4), ('white', 1.2), ('teacher', 1.2), ('curse', 1.4), ('strongest', 1.2), ('japanese', 1.3)],
    'tanjiro': [('demon', 1.6), ('slayer', 1.5), ('sword', 1.5), ('katana', 1.5), ('water', 1.2), ('fire', 1.2), ('sister', 1.2), ('samurai', 1.3), ('japanese', 1.3)],
    'naruto': [('ninja', 1.8), ('orange', 1.4), ('fox', 1.4), ('village', 1.3), ('martial', 1.3), ('japanese', 1.4), ('cartoon', 1.3), ('hero', 1.3)],
    'goku': [('martial', 1.6), ('warrior', 1.6), ('dragon', 1.5), ('fighting', 1.5), ('energy', 1.4), ('golden', 1.3), ('hero', 1.4), ('japanese', 1.4)],
    'saiyan': [('warrior', 1.6), ('alien', 1.5), ('fighting', 1.6), ('energy', 1.5), ('power', 1.5), ('golden', 1.4), ('martial', 1.5), ('japanese', 1.3)],
    'shinobi': [('ninja', 1.8), ('stealth', 1.6), ('shadow', 1.5), ('japan', 1.5), ('warrior', 1.5), ('katana', 1.4), ('martial', 1.4), ('clan', 1.3)],
    'hokage': [('leader', 1.6), ('ninja', 1.7), ('village', 1.5), ('chief', 1.5), ('japan', 1.4), ('warrior', 1.4), ('shadow', 1.3)],
    'kunai': [('dagger', 1.7), ('knife', 1.6), ('ninja', 1.7), ('blade', 1.5), ('throwing', 1.5), ('weapon', 1.5), ('japan', 1.4)],
    'jujutsu': [('curse', 1.6), ('sorcerer', 1.6), ('magic', 1.5), ('demons', 1.4), ('school', 1.2), ('tokyo', 1.3), ('battle', 1.3), ('martial', 1.2), ('japanese', 1.4)],
    'kaisen': [('battle', 1.5), ('curse', 1.5), ('sorcerer', 1.5), ('action', 1.3), ('japan', 1.3), ('magic', 1.3), ('fighting', 1.3), ('japanese', 1.4)],
    'shinigami': [('reaper', 1.7), ('death', 1.7), ('spirit', 1.6), ('god', 1.5), ('supernatural', 1.5), ('japan', 1.5), ('dark', 1.3), ('soul', 1.4)],
    'bankai': [('sword', 1.6), ('katana', 1.6), ('power', 1.6), ('spirit', 1.5), ('release', 1.4), ('battle', 1.4), ('japanese', 1.4), ('blade', 1.4)],
    'ghibli': [('animation', 1.7), ('japanese', 1.7), ('fantasy', 1.6), ('studio', 1.6), ('magic', 1.5), ('nature', 1.4), ('cinema', 1.4), ('spirits', 1.5)],
    'totoro': [('forest', 1.6), ('spirit', 1.6), ('giant', 1.4), ('cute', 1.5), ('japanese', 1.5), ('animation', 1.6), ('umbrella', 1.4), ('gentle', 1.4)],
    'evangelion': [('robot', 1.6), ('giant', 1.5), ('pilots', 1.5), ('scifi', 1.5), ('japanese', 1.5), ('animation', 1.5), ('tokyo', 1.3), ('angels', 1.3)],
    'mecha': [('robot', 1.8), ('giant', 1.6), ('armor', 1.5), ('pilot', 1.5), ('machine', 1.5), ('japanese', 1.4), ('scifi', 1.5), ('steel', 1.3)],
    'haikyuu': [('volleyball', 1.8), ('sports', 1.6), ('team', 1.5), ('jump', 1.5), ('school', 1.4), ('match', 1.4), ('japanese', 1.4), ('net', 1.3)],
    'shonen': [('action', 1.6), ('adventure', 1.5), ('youth', 1.5), ('japanese', 1.6), ('comic', 1.5), ('fighting', 1.5), ('hero', 1.4)],
    'isekai': [('fantasy', 1.7), ('portal', 1.6), ('world', 1.5), ('reborn', 1.5), ('magic', 1.5), ('adventure', 1.5), ('japanese', 1.5)],
    'otaku': [('fandom', 1.6), ('japanese', 1.6), ('comics', 1.6), ('collector', 1.5), ('enthusiast', 1.5), ('animation', 1.5), ('hobby', 1.4)],
    'weeb': [('fandom', 1.5), ('japanese', 1.6), ('animation', 1.6), ('comics', 1.5), ('internet', 1.4), ('fan', 1.5), ('culture', 1.3)],
    'senpai': [('mentor', 1.6), ('senior', 1.7), ('upperclassman', 1.6), ('school', 1.5), ('respect', 1.4), ('japan', 1.5), ('student', 1.4)],
    'kawaii': [('cute', 1.8), ('adorable', 1.7), ('charming', 1.5), ('sweet', 1.4), ('pastel', 1.4), ('japan', 1.5), ('pink', 1.3)],
    'katana': [('sword', 1.8), ('samurai', 1.8), ('blade', 1.6), ('japan', 1.6), ('steel', 1.5), ('sharp', 1.4), ('curved', 1.3)],
    'airbender': [('air', 1.6), ('wind', 1.6), ('monk', 1.6), ('elements', 1.6), ('martial', 1.5), ('cartoon', 1.5), ('fantasy', 1.5), ('magic', 1.4)],
    'bebop': [('jazz', 1.7), ('music', 1.5), ('space', 1.4), ('stylish', 1.4), ('cool', 1.4), ('retro', 1.4), ('noir', 1.4), ('bounty', 1.4)],
    'telepath': [('psychic', 1.8), ('mind', 1.7), ('thoughts', 1.6), ('mental', 1.5), ('reading', 1.4), ('supernatural', 1.5), ('power', 1.3)],
    'nichirin': [('sword', 1.6), ('blade', 1.6), ('sunlight', 1.5), ('demon', 1.5), ('samurai', 1.5), ('forged', 1.5), ('japan', 1.4)],
    'bts': [('korean', 1.7), ('pop', 1.6), ('boyband', 1.6), ('music', 1.5), ('seoul', 1.4), ('singing', 1.3), ('dancing', 1.3), ('concert', 1.2), ('fans', 1.2)],
    'blackpink': [('korean', 1.7), ('pop', 1.6), ('girl', 1.4), ('band', 1.5), ('music', 1.5), ('seoul', 1.4), ('pink', 1.3), ('dancing', 1.3), ('concert', 1.2)],
    'kpop': [('korean', 1.8), ('pop', 1.7), ('music', 1.5), ('seoul', 1.4), ('idol', 1.4), ('dancing', 1.3), ('band', 1.3), ('concert', 1.2)],
    'ppop': [('filipino', 1.8), ('pop', 1.7), ('music', 1.6), ('manila', 1.5), ('philippines', 1.6), ('dancing', 1.4), ('band', 1.4), ('concert', 1.3)],
    'rodrigo': [('pop', 1.6), ('rock', 1.5), ('singer', 1.7), ('songwriter', 1.6), ('ballad', 1.5), ('guitar', 1.4), ('grammy', 1.5), ('music', 1.5)],
    'bini': [('filipino', 1.8), ('pop', 1.7), ('girl', 1.5), ('band', 1.5), ('manila', 1.5), ('philippines', 1.6), ('dancing', 1.4), ('concert', 1.3)],
    'beyonce': [('pop', 1.6), ('singer', 1.7), ('vocal', 1.6), ('dance', 1.5), ('concert', 1.4), ('queen', 1.4), ('grammy', 1.5), ('music', 1.5)],
    'rihanna': [('pop', 1.6), ('singer', 1.7), ('fashion', 1.5), ('music', 1.6), ('concert', 1.4), ('barbados', 1.5), ('diamonds', 1.3), ('icon', 1.4)],
    'eminem': [('rap', 1.8), ('rapper', 1.8), ('detroit', 1.6), ('lyrics', 1.5), ('music', 1.5), ('rhyme', 1.5), ('hip', 1.3), ('hop', 1.3)],
    'billie': [('pop', 1.5), ('singer', 1.6), ('alternative', 1.5), ('music', 1.5), ('grammy', 1.5), ('whisper', 1.4), ('modern', 1.3)],
    'eilish': [('pop', 1.6), ('singer', 1.7), ('alternative', 1.6), ('grammy', 1.5), ('moody', 1.4), ('dark', 1.3), ('music', 1.5)],
    'sheeran': [('acoustic', 1.6), ('guitar', 1.7), ('british', 1.5), ('pop', 1.6), ('singer', 1.7), ('songwriter', 1.6), ('ballad', 1.4)],
    'weeknd': [('synth', 1.6), ('pop', 1.6), ('singer', 1.7), ('canadian', 1.5), ('neon', 1.4), ('falsetto', 1.5), ('music', 1.5)],
    'ariana': [('pop', 1.6), ('singer', 1.7), ('vocals', 1.6), ('concert', 1.4), ('music', 1.5), ('broadway', 1.3), ('glamour', 1.3)],
    'adele': [('soul', 1.7), ('ballad', 1.7), ('london', 1.5), ('singer', 1.7), ('piano', 1.5), ('grammy', 1.5), ('british', 1.5), ('voice', 1.5)],
    'coldplay': [('british', 1.6), ('rock', 1.6), ('band', 1.7), ('piano', 1.5), ('stadium', 1.5), ('concert', 1.5), ('pop', 1.4), ('music', 1.5)],
    'linkin': [('rock', 1.7), ('band', 1.6), ('guitar', 1.6), ('metal', 1.5), ('alternative', 1.5), ('rap', 1.4), ('loud', 1.4), ('drums', 1.3)],
    'boyband': [('pop', 1.7), ('group', 1.6), ('singers', 1.6), ('band', 1.6), ('dancing', 1.5), ('concert', 1.5), ('fans', 1.4), ('music', 1.5)],
    'rnb': [('soul', 1.7), ('rhythm', 1.6), ('blues', 1.6), ('pop', 1.5), ('vocals', 1.6), ('music', 1.6), ('smooth', 1.4), ('groove', 1.4)],
    'hiphop': [('rap', 1.8), ('beats', 1.6), ('music', 1.6), ('rhythm', 1.5), ('urban', 1.5), ('lyrics', 1.5), ('culture', 1.4), ('dance', 1.3)],
    'numetal': [('rock', 1.7), ('metal', 1.7), ('heavy', 1.6), ('guitar', 1.6), ('rap', 1.5), ('loud', 1.5), ('band', 1.5), ('alternative', 1.4)],
    'lightstick': [('concert', 1.7), ('glowing', 1.6), ('fans', 1.6), ('korean', 1.5), ('pop', 1.5), ('stage', 1.4), ('light', 1.5), ('arena', 1.4)],
    'stan': [('devoted', 1.6), ('superfan', 1.5), ('fan', 1.7), ('fandom', 1.6), ('music', 1.4), ('loyal', 1.5), ('internet', 1.3), ('idol', 1.4)],
    'fandom': [('fans', 1.8), ('community', 1.6), ('enthusiasts', 1.5), ('culture', 1.5), ('online', 1.4), ('loyal', 1.4), ('series', 1.3), ('music', 1.3)],
    'grammy': [('music', 1.7), ('award', 1.8), ('trophy', 1.6), ('singer', 1.5), ('album', 1.5), ('concert', 1.3), ('best', 1.3), ('gala', 1.3)],
    'tiktok': [('video', 1.7), ('social', 1.6), ('viral', 1.5), ('app', 1.5), ('dance', 1.4), ('short', 1.3), ('phone', 1.3), ('music', 1.2), ('trends', 1.2)],
    'netflix': [('streaming', 1.7), ('movies', 1.6), ('television', 1.6), ('series', 1.5), ('watch', 1.4), ('cinema', 1.3), ('online', 1.2), ('shows', 1.4)],
    'spotify': [('music', 1.8), ('streaming', 1.7), ('songs', 1.5), ('playlist', 1.5), ('audio', 1.4), ('podcast', 1.3), ('app', 1.3), ('album', 1.2)],
    'youtube': [('video', 1.8), ('online', 1.6), ('channel', 1.6), ('streaming', 1.5), ('watch', 1.5), ('internet', 1.5), ('creator', 1.4), ('media', 1.3)],
    'youtuber': [('video', 1.7), ('online', 1.5), ('channel', 1.6), ('creator', 1.5), ('streaming', 1.4), ('camera', 1.2), ('subscribers', 1.4), ('internet', 1.3)],
    'discord': [('chat', 1.7), ('voice', 1.6), ('server', 1.6), ('gaming', 1.6), ('online', 1.5), ('community', 1.5), ('friends', 1.4), ('app', 1.4)],
    'twitch': [('live', 1.7), ('streaming', 1.7), ('gaming', 1.7), ('broadcast', 1.6), ('chat', 1.5), ('video', 1.4), ('purple', 1.3), ('online', 1.4)],
    'instagram': [('photos', 1.7), ('social', 1.7), ('app', 1.6), ('camera', 1.5), ('pictures', 1.5), ('followers', 1.5), ('online', 1.4), ('sharing', 1.4)],
    'streamer': [('live', 1.6), ('gaming', 1.6), ('broadcast', 1.5), ('video', 1.4), ('online', 1.4), ('chat', 1.3), ('camera', 1.2), ('microphone', 1.2)],
    'livestream': [('live', 1.7), ('broadcast', 1.7), ('video', 1.6), ('online', 1.6), ('streaming', 1.6), ('camera', 1.4), ('audience', 1.4), ('chat', 1.3)],
    'vtuber': [('virtual', 1.7), ('avatar', 1.7), ('live', 1.5), ('streaming', 1.6), ('video', 1.5), ('character', 1.5), ('japanese', 1.4), ('online', 1.4)],
    'podcast': [('audio', 1.7), ('radio', 1.5), ('talk', 1.5), ('microphone', 1.4), ('episodes', 1.4), ('interview', 1.3), ('listen', 1.4), ('broadcast', 1.3)],
    'meme': [('viral', 1.7), ('internet', 1.6), ('funny', 1.6), ('joke', 1.5), ('image', 1.4), ('caption', 1.4), ('humor', 1.4), ('social', 1.2)],
    'cosplay': [('costume', 1.8), ('character', 1.6), ('convention', 1.6), ('dress', 1.4), ('makeup', 1.3), ('wig', 1.4), ('craft', 1.3), ('hobby', 1.3)],
    'influencer': [('social', 1.7), ('media', 1.6), ('celebrity', 1.6), ('online', 1.5), ('followers', 1.6), ('viral', 1.5), ('creator', 1.5), ('brand', 1.3)],
    'vlog': [('video', 1.7), ('blog', 1.7), ('diary', 1.5), ('camera', 1.5), ('online', 1.5), ('daily', 1.4), ('creator', 1.4), ('travel', 1.2)],
    'emoji': [('icon', 1.6), ('smiley', 1.7), ('face', 1.5), ('text', 1.5), ('chat', 1.5), ('symbol', 1.5), ('phone', 1.4), ('emotion', 1.4)],
    'emotes': [('icons', 1.6), ('chat', 1.6), ('reaction', 1.6), ('online', 1.5), ('gaming', 1.4), ('faces', 1.4), ('symbols', 1.4)],
    'hashtag': [('tag', 1.7), ('social', 1.6), ('trend', 1.6), ('topic', 1.5), ('symbol', 1.5), ('internet', 1.5), ('post', 1.4), ('search', 1.3)],
    'selfie': [('photo', 1.7), ('camera', 1.6), ('portrait', 1.7), ('phone', 1.6), ('face', 1.5), ('smile', 1.4), ('social', 1.4)],
    'clickbait': [('headline', 1.6), ('trap', 1.5), ('viral', 1.5), ('internet', 1.6), ('deceptive', 1.5), ('views', 1.5), ('video', 1.4), ('link', 1.4)],
    'spoiler': [('secret', 1.6), ('ending', 1.7), ('plot', 1.7), ('twist', 1.6), ('reveal', 1.6), ('movie', 1.5), ('series', 1.4), ('ruin', 1.4)],
    'binge': [('watch', 1.6), ('marathon', 1.6), ('episodes', 1.6), ('series', 1.6), ('television', 1.5), ('couch', 1.4), ('nonstop', 1.5)],
    'sitcom': [('comedy', 1.8), ('television', 1.7), ('series', 1.6), ('funny', 1.6), ('laugh', 1.5), ('episodes', 1.5), ('show', 1.5)],
    'blockbuster': [('movie', 1.7), ('cinema', 1.7), ('hit', 1.6), ('action', 1.5), ('epic', 1.5), ('theater', 1.5), ('popular', 1.4), ('summer', 1.3)],
    'cliffhanger': [('suspense', 1.7), ('ending', 1.7), ('tension', 1.6), ('drama', 1.5), ('episode', 1.5), ('twist', 1.6), ('mystery', 1.4)],
    'prequel': [('origin', 1.7), ('earlier', 1.6), ('story', 1.6), ('movie', 1.6), ('before', 1.5), ('series', 1.5), ('trilogy', 1.4)],
    'playlist': [('songs', 1.7), ('music', 1.7), ('tracks', 1.6), ('list', 1.5), ('album', 1.5), ('audio', 1.5), ('shuffle', 1.4), ('listen', 1.4)],
    'twothousands': [('modern', 1.5), ('decade', 1.6), ('millennium', 1.6), ('retro', 1.4), ('music', 1.3), ('culture', 1.3), ('years', 1.4)],
    'bikinibottom': [('underwater', 1.6), ('ocean', 1.6), ('cartoon', 1.6), ('town', 1.5), ('coral', 1.4), ('sea', 1.5), ('sponge', 1.5)],
    'mockumentary': [('comedy', 1.7), ('documentary', 1.7), ('satire', 1.6), ('television', 1.5), ('parody', 1.6), ('camera', 1.4), ('funny', 1.5)],
    'fullmetal': [('alchemy', 1.7), ('metal', 1.6), ('armor', 1.6), ('brothers', 1.4), ('magic', 1.5), ('japanese', 1.5), ('fantasy', 1.4), ('adventure', 1.4)],
    'morty': [('cartoon', 1.7), ('scifi', 1.6), ('portal', 1.6), ('scientist', 1.5), ('comedy', 1.5), ('dimensions', 1.5), ('space', 1.4), ('aliens', 1.4)],
    'peaky': [('gangster', 1.7), ('british', 1.6), ('crime', 1.6), ('birmingham', 1.6), ('caps', 1.4), ('suits', 1.4), ('drama', 1.5), ('twenties', 1.4)],
    'blinders': [('gangster', 1.7), ('british', 1.6), ('crime', 1.6), ('birmingham', 1.5), ('caps', 1.5), ('drama', 1.5), ('family', 1.3), ('series', 1.4)],
    'darth': [('vader', 1.6), ('sith', 1.7), ('empire', 1.6), ('jedi', 1.6), ('galaxy', 1.5), ('space', 1.5), ('villain', 1.6), ('helmet', 1.4)],
    'vader': [('empire', 1.6), ('villain', 1.7), ('jedi', 1.6), ('space', 1.5), ('galaxy', 1.5), ('helmet', 1.5), ('black', 1.3), ('cape', 1.4)],
    'nemo': [('clownfish', 1.7), ('fish', 1.7), ('ocean', 1.6), ('reef', 1.5), ('animated', 1.6), ('rescue', 1.4), ('coral', 1.4), ('disney', 1.5)],
    'gaga': [('pop', 1.7), ('singer', 1.7), ('fashion', 1.6), ('theatrical', 1.6), ('dance', 1.5), ('piano', 1.4), ('music', 1.5), ('stage', 1.4)],
    'sherlock': [('detective', 1.8), ('london', 1.6), ('mystery', 1.7), ('deduction', 1.7), ('clues', 1.6), ('crime', 1.5), ('genius', 1.5), ('novel', 1.4)],
    'jurassic': [('dinosaurs', 1.8), ('prehistoric', 1.7), ('fossil', 1.6), ('park', 1.4), ('island', 1.4), ('ancient', 1.5), ('reptile', 1.5), ('monster', 1.3)],
    'chainsaw': [('saw', 1.8), ('blade', 1.7), ('motor', 1.6), ('cutting', 1.6), ('wood', 1.5), ('tool', 1.5), ('loud', 1.4), ('sharp', 1.4)],
    'slayer': [('hunter', 1.7), ('warrior', 1.6), ('sword', 1.6), ('demon', 1.6), ('fighter', 1.5), ('blade', 1.5), ('action', 1.4), ('fantasy', 1.4)],
}


# ===========================================================================
# 5B. MAINSTREAM vs. CHALLENGE WORD TIER AUDIT
# ===========================================================================
# Everyday & widely recognized words (including beloved Pinoy staples) stay in
# the default "mainstream" rotation. Non-mainstream / niche names (deep-cut
# athletes, stadiums, retro consoles, lore-heavy pop culture, obscure peaks,
# niche culinary/science/literary terms) are gated into "challenge" rotation:
#   - High streaks in Unlimited Mode (respecting Unlimited difficulty)
#   - Occasional (~1 in 3 runs) in Quickplay; exactly 1 per 7-round Daily
#   - Multiplayer lobbies explicitly set to Word Difficulty = HARD
CHALLENGE_TARGETS = {
    # Core word_expansion.py niche / deep-cut terms
    "fjord", "halberd", "fresco", "barometer",
    "tenacious", "arid", "cartographer", "gramophone", "metronome",
    "peaky blinders", "the mandalorian", "black mirror",
    "gojo", "tanjiro",
    "elden ring", "animal crossing", "stardew valley", "god of war", "cyberpunk",
    "twice", "linkin park", "nirvana",
    "chainsaw man", "fullmetal alchemist", "spy family", "solo leveling",
    "evangelion", "cowboy bebop", "haikyuu", "your name",
    "middle earth", "hyrule", "one ring", "master sword", "mjolnir", "death star",

    # word_packs/world.py
    "santorini", "sicily", "tasmania", "galapagos", "corsica", "yucatan", "ibiza",
    "matterhorn", "krakatoa", "aconcagua", "denali", "etna", "rainier", "annapurna", "mauna loa",
    "kalahari", "atacama", "mojave", "black forest", "serengeti", "patagonia", "taiga", "namib",
    "abbey road", "champs elysees", "bourbon street", "red square", "trafalgar square", "rialto bridge",
    "lisbon", "reykjavik", "vienna", "buenos aires", "nairobi",

    # word_packs/history.py
    "babylon", "carthage", "ottoman", "byzantine", "sumeria", "phoenicia",
    "papyrus", "phonograph", "cotton gin", "seismograph", "astrolabe", "aqueduct",
    "iliad", "don quixote", "monte cristo", "les miserables", "crime and punishment", "war and peace",
    "guernica", "venus de milo", "great wave", "girl with a pearl", "night watch", "birth of venus", "persistence of memory",
    "golden fleece", "rosetta stone", "dead sea scrolls", "terracotta army", "ark of covenant", "aegis", "caduceus",

    # word_packs/science.py
    "cobalt", "tungsten",
    "hemoglobin", "enzyme", "synapse", "platelet", "cerebellum",
    "titan", "europa", "voyager", "sputnik", "cassini", "james webb",
    "neural network", "quantum computing", "open source", "ransomware", "compiler", "api",
    "entropy", "photon", "doppler effect", "buoyancy", "refraction", "resonance", "thermodynamics",

    # word_packs/language.py
    "stoic", "eccentric", "pragmatic", "maverick", "prodigy", "altruist", "nomad",
    "zesty", "pungent", "muffled", "gritty", "shrill", "briny",
    "delegate", "mediate", "strategize", "empathize", "reconcile", "pioneer",
    "melancholy", "ethereal", "rustic", "solemn", "bohemian", "noir",
    "hit the sack", "burn bridges", "elephant in the room", "wild goose chase",

    # word_packs/nature.py
    "brachiosaurus", "ankylosaurus", "spinosaurus", "trilobite", "plesiosaur",
    "dachshund", "maine coon", "sphynx",
    "saffron", "truffle", "shiitake",
    "pangolin", "anglerfish", "mantis shrimp", "nautilus", "quokka",

    # word_packs/craft.py
    "catan", "clue", "risk", "go",
    "recliner", "tapestry", "futon",
    "embroidery", "easel", "scrapbooking", "birdwatching",
    "monocle", "cufflinks", "beret", "locket", "fedora",

    # word_packs/pop.py
    "ganondorf", "sephiroth", "magneto", "samwise",
    "atari", "sega genesis", "dreamcast", "space invaders", "contra", "mega man",
    "hamilton", "phantom of the opera", "wicked", "smells like teen spirit", "abbey road album", "purple rain",

    # word_packs/sports.py
    "jiu jitsu", "capoeira", "kendo", "aikido",
    "pole vault", "bobsled", "curling", "rowing",
    "hat trick", "photo finish", "triple double", "alley oop", "grand slam",
    "serena williams", "michael phelps", "simone biles", "roger federer", "pele",
    "wimbledon", "tour de france", "madison square garden", "wembley", "fenway park", "monaco grand prix", "boston marathon", "camp nou", "x games",
    "puck", "cleats", "kettlebell", "mouthguard", "batting helmet",

    # word_packs/cuisine.py
    "falafel", "samosa", "banh mi", "arancini", "elote", "gyros",
    "tteokbokki", "okonomiyaki",
    "risotto", "gnocchi", "enchilada", "goulash", "schnitzel", "moussaka", "ratatouille dish", "focaccia",
    "turmeric", "cardamom", "tahini", "nutmeg",
    "baklava", "creme brulee", "cannoli", "pavlova", "eclair",
    "earl grey", "oolong", "french press", "affogato",

    # word_packs/pinoy.py (Pinoy household icons stay mainstream; deeper festivals/folklore/Asian crafts are challenge)
    "ati atihan", "panagbenga", "pahiyas",
    "bakunawa", "sarimanok", "mariang makiling", "bernardo carpio", "tik tik",
    "rivermaya",
    "holi", "songkran", "hanami", "kintsugi", "batik", "shadow puppet", "ikebana", "chuseok",
    "angkor wat", "petra", "borobudur", "ha long bay", "fushimi inari", "potala palace", "shibuya sky",
}


# Canonicalized lookup so entries with leading articles ("the mandalorian") or
# British/US spelling variants ("earl grey" -> "earl gray") match canonical_phrase() reliably.
_CHALLENGE_TARGETS_CANON = {
    canonical_phrase(x) for x in CHALLENGE_TARGETS if canonical_phrase(x)
}


def is_challenge_target(target: str) -> bool:
    """Return True if an expanded target word is classified as non-mainstream / challenge tier."""
    ct = canonical_phrase(target)
    return bool(ct) and ct in _CHALLENGE_TARGETS_CANON


def target_tier(target: str) -> str:
    return "challenge" if is_challenge_target(target) else "mainstream"


def _tag_clue_tiers() -> None:
    """Ensure every target entry in EXTRA_CLUES carries an explicit 'tier' tag ('mainstream' or 'challenge')."""
    for blk in EXTRA_CLUES:
        t_map = blk.get("targets") or {}
        for tgt, info in t_map.items():
            if isinstance(info, dict) and not info.get("tier"):
                info["tier"] = target_tier(tgt)


# ===========================================================================
# 6. AUTO-MERGE MODULAR word_packs/*.py EXPANSIONS (Zero meta.json Rebuild!)
# ===========================================================================
EXTRA_PACK_CATEGORIES = {}
LOADED_PACK_MODULES = []


def _merge_modular_packs() -> None:
    try:
        import word_packs as _wp
    except Exception:
        return
    bundle = _wp.load_all_packs()
    LOADED_PACK_MODULES.clear()
    LOADED_PACK_MODULES.extend(bundle.get("modules", []))

    # Map existing EXTRA_CLUES categories for clean in-place merging without duplicates
    cat_map = {blk["category"]: blk for blk in EXTRA_CLUES if isinstance(blk, dict) and "category" in blk}
    for blk in bundle.get("clues", []):
        cat = blk["category"]
        t_dict = blk.get("targets") or {}
        if cat in cat_map:
            dst_targets = cat_map[cat]["targets"]
            existing_norm = {canonical_phrase(k) for k in dst_targets}
            for tgt, info in t_dict.items():
                ct = canonical_phrase(tgt)
                if ct and ct not in existing_norm:
                    dst_targets[tgt] = info
                    existing_norm.add(ct)
        else:
            new_blk = {
                "category": cat,
                "level": int(blk.get("level", 1)),
                "targets": dict(t_dict),
            }
            EXTRA_CLUES.append(new_blk)
            cat_map[cat] = new_blk

    for k, v in bundle.get("riddles", {}).items():
        if k not in EXTRA_RIDDLES and v:
            EXTRA_RIDDLES[k] = v

    for k, v in bundle.get("synthetic_vocab", {}).items():
        if k not in SYNTHETIC_VOCAB and v:
            SYNTHETIC_VOCAB[k] = v

    new_syns = bundle.get("synonym_groups", [])
    if new_syns:
        ANSWER_SYNONYM_GROUPS.extend(new_syns)
        _init_synonym_index()

    for pid, cats in bundle.get("pack_categories", {}).items():
        EXTRA_PACK_CATEGORIES.setdefault(pid, set()).update(cats)


def expansion_summary() -> dict:
    """Return quick counts of expanded categories, targets, riddles, and synthetic vectors."""
    all_t = [t for b in EXTRA_CLUES for t in b["targets"]]
    ch_n = sum(1 for b in EXTRA_CLUES for t, info in b["targets"].items() if (isinstance(info, dict) and info.get("tier") == "challenge") or is_challenge_target(t))
    return {
        "modules": list(LOADED_PACK_MODULES),
        "categories": len(EXTRA_CLUES),
        "targets": len(all_t),
        "mainstream_targets": len(all_t) - ch_n,
        "challenge_targets": ch_n,
        "riddles": len(EXTRA_RIDDLES),
        "synthetic_vocab": len(SYNTHETIC_VOCAB),
        "synonym_groups": len(ANSWER_SYNONYM_GROUPS),
    }


_merge_modular_packs()
_tag_clue_tiers()
