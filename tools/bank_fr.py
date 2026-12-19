"""French word bank: MOT|indice, in 5 tiers. Answers are stored without accents (A-Z), as in French crosswords."""
import re, unicodedata

T1 = """CHAT|Animal qui miaule
CHIEN|Animal qui aboie
SOLEIL|Il brille le jour
LUNE|Elle brille la nuit
ÉTOILE|Elle scintille dans le ciel
MER|Grande étendue d'eau salée
ARBRE|Il a un tronc et des branches
LIVRE|On le lit
POISSON|Il nage dans l'eau
OISEAU|Il vole avec ses ailes
PLUIE|Eau qui tombe des nuages
NEIGE|Flocons blancs de l'hiver
GÂTEAU|Dessert d'anniversaire
LAIT|Boisson blanche de la vache
LIT|On y dort
CHAPEAU|Il se porte sur la tête
PORTE|On l'ouvre pour entrer
LAMPE|Elle éclaire la pièce
POMME|Fruit rouge ou vert
PAIN|Le boulanger le fabrique
CHAISE|On s'assoit dessus
TABLE|On y mange
MAISON|On y habite
EAU|On la boit
ROUGE|Couleur de la fraise
BLEU|Couleur du ciel
VERT|Couleur de l'herbe
ROSE|Fleur ou couleur
BALLE|Jouet rond
TRAIN|Il roule sur des rails
BATEAU|Il flotte sur l'eau
AVION|Il vole dans le ciel
VÉLO|Il a deux roues et des pédales
MAIN|Elle a cinq doigts
PIED|On marche avec
NEZ|On sent avec
BOUCHE|On mange avec
BRAS|Membre avec un coude
TASSE|On y boit le thé
CUILLÈRE|Pour manger la soupe
STYLO|Pour écrire à l'encre
HORLOGE|Elle donne l'heure
ABEILLE|Elle fait du miel
FOURMI|Petit insecte travailleur
VACHE|Elle fait meuh
COCHON|Animal rose de la ferme
POULE|Elle pond des œufs
CANARD|Il fait coin-coin
LION|Roi de la jungle
OURS|Gros animal qui hiberne
SABLE|On le trouve à la plage
FEUILLE|Partie verte de l'arbre
NID|Maison de l'oiseau
MIEL|Fait par les abeilles
SOURIRE|Visage heureux
CHAUD|Contraire de froid
FROID|Contraire de chaud
GRAND|Contraire de petit
PETIT|Contraire de grand
CADEAU|On l'offre à un anniversaire
CHANSON|Musique avec des paroles
DANSE|On bouge en musique
NAGER|Se déplacer dans l'eau
JOUER|S'amuser
LIRE|Regarder les mots d'un livre
NOM|Comment on t'appelle
CARTE|Elle montre les lieux
BOÎTE|Récipient en carton
JOUET|Objet pour jouer
RIZ|Céréale blanche
SOUPE|Plat chaud dans un bol
CITRON|Fruit jaune et acide
RAISIN|Fruit en grappe
POIRE|Fruit en forme de cloche
NUIT|Moment où il fait noir
JOUR|Vingt-quatre heures
SEMAINE|Sept jours
ANNÉE|Douze mois
FERME|Lieu des vaches et des poules
PARC|Jardin public avec des jeux
ZOO|On y voit des animaux sauvages
TENTE|Abri de camping
CLÉ|Elle ouvre la serrure
SAC|On y met ses affaires
ROBE|Vêtement de fête
PULL|Vêtement chaud en laine
BANANE|Fruit jaune et long
FRAISE|Petit fruit rouge
ORANGE|Fruit et couleur
SEL|On le met dans les plats
SUCRE|Il rend les choses sucrées
THÉ|Boisson chaude en feuilles
CAFÉ|Boisson noire du matin
ÉCOLE|On y apprend
AMI|Copain
PAPA|Le père
MAMAN|La mère
BÉBÉ|Tout petit enfant
FLEUR|Elle pousse au jardin
MOTO|Deux roues à moteur
LOUP|Il hurle à la lune
MOUTON|Il donne de la laine
ÂNE|Il fait hi-han"""

T2 = """PLANÈTE|La Terre ou Mars
OCÉAN|Atlantique ou Pacifique
RIVIÈRE|Cours d'eau
ÎLE|Terre entourée d'eau
DÉSERT|Région sèche et sableuse
FORÊT|Beaucoup d'arbres ensemble
VALLÉE|Creux entre deux montagnes
CHÂTEAU|Maison du roi
PONT|Il passe au-dessus de la rivière
JARDIN|On y plante des fleurs
FENÊTRE|Ouverture vitrée dans le mur
MIROIR|On s'y regarde
OREILLER|On pose la tête dessus
COUVERTURE|Elle couvre le lit
BOUGIE|Elle éclaire avec une flamme
PANIER|On y met les courses
CRAYON|Il écrit à la mine
GOMME|Elle efface le crayon
CAHIER|On y fait ses devoirs
CARTABLE|Sac d'écolier
MAÎTRE|Il enseigne à l'école
MÉDECIN|Il soigne les malades
FERMIER|Il travaille à la ferme
BOULANGER|Il fait le pain
PILOTE|Il conduit l'avion
PEINTRE|Il fait des tableaux
GUITARE|Instrument à six cordes
PIANO|Touches noires et blanches
TAMBOUR|On le frappe en rythme
VIOLON|Instrument joué avec un archet
TIGRE|Grand chat rayé
ZÈBRE|Cheval rayé
SINGE|Il adore les bananes
LAPIN|Il a de longues oreilles
TORTUE|Elle avance lentement
AIGLE|Oiseau de proie
PERROQUET|Oiseau qui parle
REQUIN|Poisson aux dents pointues
BALEINE|Le plus grand animal marin
ARAIGNÉE|Elle tisse sa toile
CHAMEAU|Animal à bosses du désert
CERISE|Petit fruit rouge à noyau
CAROTTE|Légume orange
TOMATE|Fruit rouge des salades
OIGNON|Il fait pleurer
FROMAGE|Fait avec du lait
BEURRE|On le tartine sur le pain
BISCUIT|Petit gâteau sec
HIVER|Saison froide
ÉTÉ|Saison chaude
PRINTEMPS|Saison des fleurs
AUTOMNE|Saison des feuilles mortes
LUNDI|Premier jour de la semaine
DIMANCHE|Dernier jour de la semaine
TONNERRE|Bruit de l'orage
NUAGE|Il flotte dans le ciel
ORAGE|Pluie avec des éclairs
OR|Métal précieux jaune
ARGENT|Métal de la deuxième place
FER|Métal solide
PIERRE|Morceau de roche
BONBON|Petite friandise
JEU|Activité pour s'amuser
BILLET|Ticket de spectacle
MARCHÉ|On y achète des fruits
VOYAGE|Partir loin en vacances
LETTRE|Message dans une enveloppe
TIMBRE|On le colle sur l'enveloppe
ROBOT|Machine qui aide
FUSÉE|Elle part dans l'espace
MOTEUR|Il fait avancer la voiture
ROUE|Partie ronde du vélo
CASQUE|Il protège la tête
VESTE|Manteau léger
GANTS|Ils réchauffent les mains
ÉCHARPE|Elle réchauffe le cou
POCHE|On y glisse les mains
BOUTEILLE|Récipient pour l'eau
FOUR|On y cuit le gâteau
FRIGO|Il garde les aliments au froid
TAPIS|Il couvre le sol
ÉCHELLE|On grimpe dessus
MARTEAU|Outil pour les clous
CERCLE|Forme ronde
CARRÉ|Quatre côtés égaux
TRIANGLE|Forme à trois côtés
NOMBRE|Un, deux ou trois
FAMILLE|Parents et enfants
FRÈRE|Garçon de la même famille
SŒUR|Fille de la même famille
ONCLE|Frère du père ou de la mère
TANTE|Sœur du père ou de la mère
COUSIN|Fils de ton oncle
VILLE|Grande agglomération
VILLAGE|Petite commune à la campagne
VOITURE|Elle a quatre roues
CAMION|Il transporte les marchandises"""

T3 = """VOLCAN|Montagne qui crache de la lave
GLACIER|Rivière de glace
CANYON|Gorge très profonde
TORNADE|Tourbillon de vent
PORT|Abri des bateaux
BIBLIOTHÈQUE|On y emprunte des livres
MUSÉE|On y voit des œuvres
THÉÂTRE|On y joue des pièces
STADE|Grand terrain de sport
AÉROPORT|Les avions y décollent
BOUSSOLE|Elle indique le nord
TÉLESCOPE|Pour observer les étoiles
AIMANT|Il attire le fer
PILE|Source d'énergie de la télécommande
OXYGÈNE|Gaz que l'on respire
GRAVITÉ|Force qui nous retient au sol
ÉNERGIE|Elle fait marcher les machines
SQUELETTE|Ensemble des os
MUSCLE|Il permet de bouger
CŒUR|Il pompe le sang
CERVEAU|On pense avec
POUMON|Organe de la respiration
DAUPHIN|Mammifère marin intelligent
PINGOUIN|Oiseau noir et blanc des mers froides
GIRAFE|Animal au long cou
KANGOUROU|Il saute et a une poche
PIEUVRE|Elle a huit bras
LÉOPARD|Grand félin tacheté
GORILLE|Le plus grand singe
PAPILLON|Il sort de la chenille
CROCODILE|Gros reptile des rivières
PYRAMIDE|Tombeau des pharaons
CHEVALIER|Guerrier en armure
EMPIRE|Royaume d'un empereur
VIKING|Navigateur du Nord
PIRATE|Voleur des mers
TRÉSOR|Richesse cachée
LÉGENDE|Vieille histoire merveilleuse
MYSTÈRE|Énigme à résoudre
AVENTURE|Voyage plein de surprises
COURAGE|Bravoure
PATIENCE|Savoir attendre calmement
LIBERTÉ|Contraire d'esclavage
HARMONIE|Accord paisible
SILENCE|Absence de bruit
ÉQUILIBRE|Stabilité
CAPITAINE|Chef du navire
DÉTECTIVE|Il mène l'enquête
INGÉNIEUR|Il conçoit des machines
DENTISTE|Médecin des dents
AVOCAT|Il défend au tribunal
CUISINIER|Il prépare les repas
JOURNALISTE|Il écrit les nouvelles
ORCHESTRE|Grand groupe de musiciens
TROMPETTE|Instrument en cuivre
FLÛTE|Instrument à vent
TOILE|Support du peintre
SCULPTURE|Œuvre en pierre ou en bois
POÉSIE|Art des vers
ROMAN|Long récit
CHAPITRE|Partie d'un livre
ALPHABET|De A à Z
LANGUE|Le français en est une
DICTIONNAIRE|Livre des définitions
JUPITER|La plus grosse planète
SATURNE|Planète aux anneaux
MERCURE|Planète la plus proche du Soleil
GALAXIE|La Voie lactée en est une
COMÈTE|Astre à longue queue
ÉCLIPSE|La Lune cache le Soleil
HORIZON|Ligne entre ciel et terre
AUBE|Lever du jour
MINUIT|Douze heures la nuit
CALENDRIER|Tableau des jours et des mois
VACANCES|Temps sans école
FÊTE|Grande célébration
ANNIVERSAIRE|Fête de ta naissance
TEMPÊTE|Vent violent et pluie
AVALANCHE|Chute de neige en montagne
ÉCLAIR|Lumière de l'orage
OURAGAN|Cyclone tropical
POIVRE|Ami du sel
AIL|Bulbe au goût fort
CANNELLE|Épice tirée d'une écorce
ANANAS|Fruit tropical piquant
CHAMPIGNON|Il pousse après la pluie
SANDWICH|Pain garni
NOUILLE|Pâte longue des ramens
CRÊPE|Galette fine et sucrée
VANILLE|Parfum de glace
CLAVIER|On tape dessus
ÉCRAN|On le regarde
INTERNET|Réseau mondial
PARAPLUIE|Il protège de la pluie
VALISE|Bagage de voyage
PASSEPORT|Papier pour voyager
LANTERNE|Lampe portative
ANCRE|Elle retient le bateau"""

T4 = """ARCHIPEL|Groupe d'îles
PÉNINSULE|Terre presque entourée d'eau
ÉQUATEUR|Ligne au milieu de la Terre
LATITUDE|Distance au nord ou au sud
TOUNDRA|Plaine glacée sans arbres
SAVANE|Prairie des lions
ESTUAIRE|Embouchure large d'un fleuve
PLATEAU|Terrain plat en hauteur
MOUSSON|Vent des pluies d'été
MOLÉCULE|Groupe d'atomes
NEUTRON|Particule sans charge
ÉLECTRON|Particule négative
ENZYME|Catalyseur du vivant
NOYAU|Centre de la cellule
FOSSILE|Trace d'un être ancien
ÉRUPTION|Sortie de lave
PARADOXE|Idée qui se contredit
MÉTAPHORE|Image sans le mot comme
ANTONYME|Mot de sens contraire
SYNONYME|Mot de même sens
PALINDROME|Kayak ou radar
ANAGRAMME|Chien pour niche
SONNET|Poème de quatorze vers
HAÏKU|Petit poème japonais
PROLOGUE|Début d'une pièce
ÉPILOGUE|Fin d'un livre
SYMPHONIE|Grande œuvre d'orchestre
TEMPO|Vitesse de la musique
MÉLODIE|Air de musique
OPÉRA|Théâtre chanté
BALLET|Danse sur pointes
DYNASTIE|Suite de rois d'une même famille
PHARAON|Roi d'Égypte
GLADIATEUR|Combattant de l'arène romaine
SAMOURAÏ|Guerrier japonais
MONARQUE|Roi ou reine
CHRONIQUE|Récit historique
MANUSCRIT|Texte écrit à la main
ALGORITHME|Suite d'étapes logiques
LOGICIEL|Programme d'ordinateur
RÉSEAU|Ordinateurs reliés
SATELLITE|Il tourne autour d'une planète
MICROSCOPE|Il grossit l'invisible
THERMOMÈTRE|Il mesure la température
BAROMÈTRE|Il mesure la pression de l'air
PENDULE|Horloge à balancier
PRISME|Il décompose la lumière
SPECTRE|Ensemble des couleurs
HÉMISPHÈRE|Moitié du globe
NÉBULEUSE|Nuage de gaz dans l'espace
ASTÉROÏDE|Rocher de l'espace
MÉTÉORE|Étoile filante
ORBITE|Trajet d'une planète
CAMÉLÉON|Il change de couleur
TATOU|Mammifère à carapace
FLAMANT|Oiseau rose
JAGUAR|Félin d'Amérique
HÉRISSON|Petit animal à piquants
SCORPION|Il pique avec sa queue
MORSE|Mammifère à défenses ou code
PÉLICAN|Oiseau à poche sous le bec
AMBITION|Désir de réussir
CURIOSITÉ|Envie de savoir
NOSTALGIE|Regret du passé
GRATITUDE|Reconnaissance
INTÉGRITÉ|Honnêteté totale
DILEMME|Choix difficile
STRATÉGIE|Plan d'action
HYPOTHÈSE|Supposition à vérifier
THÉORÈME|Vérité démontrée
FRACTION|Un demi par exemple
DÉCIMAL|Nombre à virgule
PÉRIMÈTRE|Tour d'une figure
DIAMÈTRE|Il passe par le centre du cercle
PARALLÈLE|Comme des rails
ÉQUATION|Calcul avec un signe égal
ARCHITECTE|Il dessine les bâtiments
ASTRONAUTE|Voyageur de l'espace
FORGERON|Il travaille le fer
ACROBATE|Artiste de cirque
AMBASSADEUR|Représentant d'un pays
GÉOGRAPHIE|Étude de la Terre
HISTOIRE|Étude du passé
CHIMIE|Science des réactions
PHYSIQUE|Science de l'énergie
INVENTION|Création nouvelle
VENTILATEUR|Il souffle de l'air frais
LUSTRE|Lampe suspendue au plafond
SOUS|Pièces de monnaie
GALOP|Course du cheval
RENARD|Animal rusé
HIBOU|Oiseau de nuit
CASTOR|Il construit des barrages
PHARE|Tour qui guide les bateaux
RADAR|Il détecte les avions
GLOBE|Sphère qui représente la Terre
ATLAS|Livre de cartes
FUSAIN|Charbon pour dessiner
PALETTE|Planche du peintre
VIOLONCELLE|Grand violon joué assis
HARPE|Instrument à nombreuses cordes
ACCORDÉON|Instrument à soufflet
XYLOPHONE|Instrument à lames de bois
BOTANIQUE|Science des plantes
ZOOLOGIE|Science des animaux
VOLCANOLOGUE|Il étudie les volcans
PLANÉTARIUM|Salle pour voir le ciel étoilé
ROBOTIQUE|Science des robots
MÉTÉO|Prévision du temps
CLIMAT|Temps habituel d'une région
CONTINENT|L'Afrique en est un
CAPITALE|Ville où siège le gouvernement
FRONTIÈRE|Limite entre deux pays"""

T5 = """HASARD|Coïncidence
MIRAGE|Illusion du désert
LABYRINTHE|Dédale
EUPHORIE|Joie intense
VACARME|Grand bruit
SOMMET|Point le plus haut
BRISE|Vent léger
ÉQUINOXE|Jour aussi long que la nuit
SOLSTICE|Jour le plus long ou le plus court
AURORE|Lueur avant le lever du soleil
TSUNAMI|Vague géante
ISTHME|Bande de terre entre deux mers
OASIS|Eau dans le désert
DUNE|Colline de sable
DELTA|Embouchure en éventail
ÉMERAUDE|Pierre précieuse verte
RUBIS|Pierre précieuse rouge
PERLE|Bijou de l'huître
CORAIL|Il forme des récifs
SAFRAN|Épice la plus chère
CUMIN|Graine d'épice
FIGUE|Fruit sucré aux petits grains
HUÎTRE|Coquillage à perle
MOUETTE|Oiseau de mer
FAUCON|Rapace rapide
COLOMBE|Oiseau de la paix
ROSSIGNOL|Oiseau au beau chant
ÉPONGE|Elle absorbe l'eau
PHÉNIX|Oiseau qui renaît de ses cendres
CYCLOPE|Géant à un œil
SPHINX|Il pose des énigmes
CENTAURE|Mi-homme mi-cheval
GÉNIE|Il sort de la lampe
BAGUE|Anneau au doigt
COURONNE|Elle se pose sur la tête du roi
BOUCLIER|Il protège le chevalier
PLUME|On écrivait avec autrefois
ENCRE|Liquide du stylo
MOSAÏQUE|Image faite de petits carreaux
FRESQUE|Peinture sur un mur
POTERIE|Objets en argile
FONTAINE|L'eau y jaillit
COUPOLE|Dôme
BALCON|Terrasse en hauteur
COULOIR|Passage dans une maison
SCÈNE|Plateau du théâtre
RYTHME|Battement de la musique
CORDE|Fil d'un instrument
LUTH|Instrument à cordes ancien
FABLE|Histoire avec une morale
PROVERBE|Phrase de sagesse populaire
RIME|Même son en fin de vers
ESPOIR|Attendre le meilleur
FIDÉLITÉ|Loyauté
RÊVE|On le fait en dormant
IMAGINATION|Créer dans sa tête
SAGESSE|Qualité du sage
CALME|Tranquillité
SURPRISE|Ce qu'on n'attendait pas
BLÉ|On en fait la farine
FARINE|Poudre pour le pain
HUILE|On cuit avec
VINAIGRE|Liquide acide pour la salade
MENTHE|Plante du thé à la menthe
JASMIN|Fleur blanche parfumée
TULIPE|Fleur des Pays-Bas
LAVANDE|Fleur violette parfumée
CACTUS|Plante piquante du désert
SAPIN|Arbre de Noël
CHÊNE|Grand arbre aux glands
RACINE|Partie de la plante sous la terre
GRAINE|D'elle naît la plante
BRANCHE|Bras de l'arbre
SOURCE|L'eau sort de la terre
PUITS|Trou profond pour l'eau
BARRAGE|Il retient l'eau
LAC|Étendue d'eau douce
GROTTE|Caverne
COLLINE|Petite montagne
CRÊTE|Ligne du sommet
CÔTE|Bord de mer
VAGUE|Elle déferle sur la plage
BROUILLARD|Nuage au ras du sol
ROSÉE|Gouttes du matin
GIVRE|Glace fine sur les vitres
CROISSANT|Viennoiserie ou forme de lune
CUIVRE|Métal rouge
DIAMANT|Pierre la plus dure
CHARBON|Combustible noir
VAPEUR|Eau devenue gaz
GLACE|Eau gelée
MACHINE|Appareil qui travaille
CLOU|On le plante au marteau
VIS|Clou en spirale
SCIE|Outil pour couper le bois
CISEAUX|Pour couper le papier
AIGUILLE|Pour coudre
FIL|Il passe dans l'aiguille
TISSU|Matière des vêtements
LAINE|Elle vient du mouton
COTON|Fibre blanche des vêtements
SOIE|Tissu doux du ver à soie
PARFUM|Odeur agréable
SAVON|Pour se laver les mains
SERVIETTE|Pour s'essuyer
PEIGNE|Pour se coiffer
BROSSE|Pour les dents ou les cheveux
LUNETTES|Pour mieux voir
BRACELET|Bijou du poignet
COLLIER|Bijou du cou
CEINTURE|Elle tient le pantalon
BOUTON|Il ferme la chemise
CHAUSSETTE|On la met avant la chaussure
COUSCOUS|Plat de semoule du Maghreb
HARISSA|Pâte de piment rouge
TAJINE|Plat mijoté du Maghreb
DATTE|Fruit du palmier
OLIVE|Petit fruit vert ou noir
GRENADE|Fruit aux grains rouges
LUCIOLE|Insecte qui brille la nuit
LIBELLULE|Insecte aux ailes transparentes
COCCINELLE|Petite bête rouge à points noirs
CIGALE|Elle chante en été
GIRAFON|Petit de la girafe
POUSSIN|Petit de la poule
CHATON|Petit du chat
CHIOT|Petit du chien
AGNEAU|Petit du mouton
POULAIN|Petit du cheval
VEAU|Petit de la vache
OURSON|Petit de l'ours
LIONCEAU|Petit du lion
CANETON|Petit du canard
TÊTARD|Petit de la grenouille
BOUQUET|Plusieurs fleurs ensemble
PÉTALE|Partie colorée de la fleur
ÉCORCE|Peau de l'arbre
NOISETTE|Fruit sec de l'écureuil
ÉCUREUIL|Il grimpe aux arbres
CERF|Animal à grands bois
BICHE|Femelle du cerf
ÉTANG|Petit lac
RUISSEAU|Petite rivière
MARÉE|La mer monte et descend"""

def norm(w):
    w = w.upper().replace("Œ", "OE").replace("Æ", "AE")
    w = "".join(c for c in unicodedata.normalize("NFD", w) if unicodedata.category(c) != "Mn")
    return re.sub(r"[^A-Z]", "", w)

def parse(s):
    return [(norm(a), b.strip()) for a, b in (l.split("|", 1) for l in s.strip().splitlines())]

TIERS = [parse(t) for t in (T1, T2, T3, T4, T5)]
seen = set()
for t in TIERS:
    t[:] = [x for x in t if not (x[0] in seen or seen.add(x[0])) and len(x[0]) >= 2]
