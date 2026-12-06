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
# 3. EXPANDED CURATED WORD LIBRARY (189 NEW TARGETS ACROSS 31 CATEGORIES)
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
}
