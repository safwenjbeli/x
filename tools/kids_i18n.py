"""Kids picture words in French and English: picture|MOT|indice|WORD|clue (same pictures as the Arabic kids bank)."""
import re, unicodedata

ROWS = """🐱|CHAT|Il fait miaou|CAT|It says meow
🐶|CHIEN|Il fait ouaf ouaf|DOG|It says woof woof
🦁|LION|Le roi de la jungle|LION|King of the jungle
🐘|ÉLÉPHANT|Il a une longue trompe|ELEPHANT|It has a long trunk
🦆|CANARD|Il nage dans la mare|DUCK|It swims in the pond
🐟|POISSON|Il nage dans l'eau|FISH|It swims in the water
🐄|VACHE|Elle nous donne du lait|COW|It gives us milk
🐴|CHEVAL|On monte sur son dos|HORSE|We ride on its back
🐪|CHAMEAU|Le bateau du désert|CAMEL|Ship of the desert
🐰|LAPIN|Il a de longues oreilles|RABBIT|It has long ears
🐒|SINGE|Il adore les bananes|MONKEY|It loves bananas
🐻|OURS|Il aime le miel|BEAR|It loves honey
🐯|TIGRE|Un grand chat rayé|TIGER|A big striped cat
🐭|SOURIS|Elle aime le fromage|MOUSE|It loves cheese
🐓|COQ|Il chante le matin|ROOSTER|It crows in the morning
🐝|ABEILLE|Elle fait du miel|BEE|It makes honey
🐜|FOURMI|Petit insecte qui travaille|ANT|A tiny busy insect
🦋|PAPILLON|Ses ailes sont colorées|BUTTERFLY|Its wings are colourful
🐳|BALEINE|Le plus gros animal de la mer|WHALE|The biggest animal in the sea
🦒|GIRAFE|Son cou est très long|GIRAFFE|Its neck is very long
🐑|MOUTON|Il a de la laine blanche|SHEEP|It has white wool
🐸|GRENOUILLE|Elle est verte et saute|FROG|It is green and jumps
🦉|HIBOU|Il veille la nuit|OWL|It stays up at night
🐢|TORTUE|Elle marche lentement|TURTLE|It walks slowly
🐍|SERPENT|Il n'a pas de pattes|SNAKE|It has no legs
🐌|ESCARGOT|Il porte sa maison|SNAIL|It carries its house
🐦|OISEAU|Il chante dans l'arbre|BIRD|It sings in the tree
🐔|POULE|Elle pond des œufs|HEN|It lays eggs
🐧|PINGOUIN|Il vit dans la glace|PENGUIN|It lives on the ice
🐬|DAUPHIN|Un animal marin malin|DOLPHIN|A clever sea animal
🐙|PIEUVRE|Elle a huit bras|OCTOPUS|It has eight arms
🦔|HÉRISSON|Il a des piquants|HEDGEHOG|It has spikes
🍎|POMME|Un fruit rouge|APPLE|A red fruit
🍌|BANANE|Un fruit jaune et long|BANANA|A long yellow fruit
🍇|RAISIN|Des fruits en grappe|GRAPES|Fruit in a bunch
🍋|CITRON|Jaune et acide|LEMON|Yellow and sour
🍉|PASTÈQUE|Rouge à l'intérieur|WATERMELON|Red on the inside
🍓|FRAISE|Petit fruit rouge|STRAWBERRY|A small red fruit
🍒|CERISE|Petit fruit rouge à noyau|CHERRY|A small red fruit with a stone
🥕|CAROTTE|Un légume orange|CARROT|An orange vegetable
🌽|MAÏS|Des grains jaunes|CORN|Yellow kernels
🍞|PAIN|On en mange chaque jour|BREAD|We eat it every day
🧀|FROMAGE|La souris l'adore|CHEESE|Mice love it
🥚|ŒUF|La poule le pond|EGG|The hen lays it
🥛|LAIT|Une boisson blanche|MILK|A white drink
🍯|MIEL|Sucré, fait par l'abeille|HONEY|Sweet, made by bees
🎂|GÂTEAU|Pour l'anniversaire|CAKE|For a birthday
☀️|SOLEIL|Il brille le jour|SUN|It shines in the day
🌙|LUNE|Elle brille la nuit|MOON|It shines at night
⭐|ÉTOILE|Elle brille dans le ciel|STAR|It twinkles in the sky
🌧️|PLUIE|L'eau qui tombe du nuage|RAIN|Water falling from clouds
❄️|NEIGE|Blanche et froide|SNOW|White and cold
☁️|NUAGE|Blanc dans le ciel|CLOUD|White in the sky
🌳|ARBRE|Il a des feuilles vertes|TREE|It has green leaves
🌹|ROSE|Une belle fleur|ROSE|A pretty flower
🌼|FLEUR|Elle pousse au jardin|FLOWER|It grows in the garden
🌴|PALMIER|L'arbre des dattes|PALM|The date tree
🍄|CHAMPIGNON|Il pousse après la pluie|MUSHROOM|It grows after the rain
🌊|MER|Beaucoup d'eau bleue|SEA|Lots of blue water
⛰️|MONTAGNE|Elle est très haute|MOUNTAIN|It is very high
🔥|FEU|Chaud, on ne le touche pas|FIRE|Hot, don't touch it
🏠|MAISON|On y habite|HOUSE|We live in it
🚪|PORTE|On l'ouvre pour entrer|DOOR|We open it to go in
🛏️|LIT|On dort dedans|BED|We sleep in it
🪑|CHAISE|On s'assoit dessus|CHAIR|We sit on it
⏰|RÉVEIL|Il sonne le matin|CLOCK|It tells the time
📱|TÉLÉPHONE|Pour parler à papi|PHONE|To talk to grandpa
📖|LIVRE|On le lit|BOOK|We read it
✏️|CRAYON|On écrit avec|PENCIL|We write with it
⚽|BALLON|On joue au foot avec|BALL|We play football with it
🧸|NOUNOURS|Un ours en peluche|TEDDY|A soft toy bear
🎈|BALLON|On le gonfle à la fête|BALLOON|We blow it up at parties
🎁|CADEAU|On l'offre pour la fête|GIFT|A present for a party
🚗|VOITURE|Elle a quatre roues|CAR|It has four wheels
🚌|BUS|Il nous emmène à l'école|BUS|It takes us to school
🚆|TRAIN|Il roule sur des rails|TRAIN|It runs on rails
✈️|AVION|Il vole dans le ciel|PLANE|It flies in the sky
🚢|BATEAU|Il navigue sur la mer|SHIP|It sails on the sea
🚲|VÉLO|Il a deux roues|BIKE|It has two wheels
🚀|FUSÉE|Elle va dans l'espace|ROCKET|It goes to space
🛶|BARQUE|Un petit bateau|BOAT|A small boat
👁️|ŒIL|On voit avec|EYE|We see with it
👂|OREILLE|On entend avec|EAR|We hear with it
👃|NEZ|On sent avec|NOSE|We smell with it
👄|BOUCHE|On mange avec|MOUTH|We eat with it
✋|MAIN|Elle a cinq doigts|HAND|It has five fingers
🦵|JAMBE|On marche avec|LEG|We walk with it
🧢|CASQUETTE|On la met sur la tête|CAP|We wear it on our head
👟|BASKET|Une chaussure de sport|SHOE|We wear it on our foot
👕|TSHIRT|On le porte chaque jour|SHIRT|We wear it every day
🔑|CLÉ|Elle ouvre la porte|KEY|It opens the door
☂️|PARAPLUIE|Il nous protège de la pluie|UMBRELLA|It keeps the rain off
👑|COURONNE|Le roi la porte|CROWN|The king wears it
❤️|CŒUR|Le signe de l'amour|HEART|The sign of love
🥄|CUILLÈRE|Pour manger la soupe|SPOON|For eating soup
🥁|TAMBOUR|On tape dessus|DRUM|We bang on it
🔔|CLOCHE|Elle fait ding dong|BELL|It goes ding dong
⛺|TENTE|Une maison en tissu|TENT|A house made of cloth
💡|AMPOULE|Elle éclaire la pièce|BULB|It lights up the room"""

def norm(w):
    w = w.upper().replace("Œ", "OE").replace("Æ", "AE")
    w = "".join(c for c in unicodedata.normalize("NFD", w) if unicodedata.category(c) != "Mn")
    return re.sub(r"[^A-Z]", "", w)

def words(lang):
    out, seen = [], set()
    if lang == "pt":
        from kids_pt import ROWS as PT
        for line in PT.strip().splitlines():
            pic, w, c = line.split("|")
            w = norm(w)
            if w not in seen:
                seen.add(w); out.append((w, c.strip(), pic.strip()))
        return out
    for line in ROWS.strip().splitlines():
        pic, fw, fc, ew, ec = line.split("|")
        w, c = (fw, fc) if lang == "fr" else (ew, ec)
        w = norm(w)
        if w in seen:          # e.g. BALLON appears twice in French: keep the first
            continue
        seen.add(w)
        out.append((w, c.strip(), pic.strip()))
    return out
