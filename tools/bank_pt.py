"""Brazilian Portuguese word bank: PALAVRA|dica, in 5 tiers. Answers are stored without accents or cedilla (A-Z)."""
import re, unicodedata

T1 = """GATO|Animal que mia
CACHORRO|Animal que late
SOL|Brilha durante o dia
LUA|Brilha à noite
ESTRELA|Brilha no céu
MAR|Água salgada sem fim
ÁRVORE|Tem tronco e galhos
LIVRO|A gente lê
PEIXE|Nada na água
PÁSSARO|Voa com suas asas
CHUVA|Água que cai das nuvens
NEVE|Flocos brancos e frios
BOLO|Doce de aniversário
LEITE|Bebida branca da vaca
OVO|A galinha bota
CAMA|Lugar para dormir
CHAPÉU|Vai na cabeça
PORTA|Abrimos para entrar
LÂMPADA|Ilumina a sala
MAÇÃ|Fruta vermelha ou verde
PÃO|O padeiro faz
CADEIRA|Sentamos nela
MESA|Comemos nela
CASA|Lugar onde moramos
ÁGUA|A gente bebe todo dia
VERMELHO|Cor do morango
AZUL|Cor do céu
VERDE|Cor da grama
ROSA|Flor ou cor
BOLA|Brinquedo redondo
TREM|Anda sobre trilhos
BARCO|Flutua na água
AVIÃO|Voa no céu
BICICLETA|Tem duas rodas e pedais
MÃO|Tem cinco dedos
PÉ|Usamos para andar
NARIZ|Usamos para cheirar
OLHO|Usamos para ver
BOCA|Usamos para comer
BRAÇO|Tem cotovelo
PERNA|Tem joelho
XÍCARA|Para tomar café
COLHER|Para tomar sopa
GARFO|Talher com dentes
CANETA|Escreve com tinta
RELÓGIO|Mostra as horas
ABELHA|Faz mel
FORMIGA|Inseto pequeno e trabalhador
VACA|Faz muuu
PORCO|Animal rosa da fazenda
GALINHA|Bota ovos
PATO|Faz quá-quá
SAPO|Pula e coaxa
LEÃO|Rei da selva
URSO|Grande e peludo
AREIA|Tem na praia
FOLHA|Parte verde da árvore
NINHO|Casa do passarinho
MEL|Feito pelas abelhas
SORRISO|Rosto feliz
QUENTE|Contrário de frio
FRIO|Contrário de quente
GRANDE|Contrário de pequeno
PEQUENO|Contrário de grande
PRESENTE|Damos no aniversário
MÚSICA|Som com melodia
DANÇA|Mexer o corpo com música
NADAR|Mover-se na água
BRINCAR|Divertir-se
LER|Olhar as palavras de um livro
NOME|Como você se chama
MAPA|Mostra os lugares
CAIXA|Recipiente de papelão
BONECA|Brinquedo em forma de bebê
ARROZ|Grão branco do almoço
FEIJÃO|Grão que acompanha o arroz
SOPA|Prato quente na tigela
LIMÃO|Fruta verde e azeda
UVA|Fruta em cacho
PERA|Fruta em forma de sino
NOITE|Hora em que fica escuro
DIA|Vinte e quatro horas
SEMANA|Sete dias
ANO|Doze meses
FAZENDA|Lugar de vacas e galinhas
PARQUE|Lugar com grama e balanços
BARRACA|Abrigo de acampamento
CHAVE|Abre a fechadura
BOLSA|Guardamos coisas nela
VESTIDO|Roupa de festa
BANANA|Fruta amarela e comprida
MORANGO|Frutinha vermelha
LARANJA|Fruta e cor
SAL|Tempero branco
AÇÚCAR|Deixa tudo doce
CAFÉ|Bebida preta da manhã
ESCOLA|Lugar onde aprendemos
AMIGO|Companheiro
PAI|O papai
MÃE|A mamãe
BEBÊ|Criança bem pequena
FLOR|Nasce no jardim
LOBO|Uiva para a lua
OVELHA|Dá lã
BURRO|Animal de carga
CARRO|Tem quatro rodas"""

T2 = """PLANETA|A Terra ou Marte
OCEANO|Atlântico ou Pacífico
RIO|Água doce que corre
ILHA|Terra cercada de água
DESERTO|Região seca e cheia de areia
FLORESTA|Muitas árvores juntas
VALE|Terra baixa entre montanhas
CASTELO|Casa do rei
PONTE|Passa sobre o rio
JARDIM|Onde plantamos flores
JANELA|Abertura de vidro na parede
ESPELHO|Mostra o nosso reflexo
TRAVESSEIRO|Apoio da cabeça na cama
COBERTOR|Cobre a cama
VELA|Ilumina com uma chama
CESTA|Levamos frutas nela
LÁPIS|Escreve com grafite
BORRACHA|Apaga o lápis
CADERNO|Fazemos a lição nele
MOCHILA|Bolsa de escola
PROFESSOR|Ensina na escola
MÉDICO|Cuida dos doentes
FAZENDEIRO|Trabalha na fazenda
PADEIRO|Faz o pão
PILOTO|Dirige o avião
PINTOR|Faz quadros
VIOLÃO|Instrumento de seis cordas
PIANO|Teclas pretas e brancas
TAMBOR|Tocamos batendo
VIOLINO|Tocado com arco
TIGRE|Gatão listrado
ZEBRA|Cavalo listrado
MACACO|Adora banana
COELHO|Tem orelhas compridas
TARTARUGA|Anda devagar
ÁGUIA|Ave de rapina
PAPAGAIO|Ave que fala
TUBARÃO|Peixe de dentes afiados
BALEIA|Maior animal do mar
ARANHA|Tece a teia
CAMELO|Animal com corcovas
CEREJA|Frutinha vermelha com caroço
CENOURA|Legume laranja
TOMATE|Vermelho da salada
CEBOLA|Faz a gente chorar
QUEIJO|Feito de leite
MANTEIGA|Passamos no pão
BISCOITO|Docinho crocante
INVERNO|Estação fria
VERÃO|Estação quente
PRIMAVERA|Estação das flores
OUTONO|Estação das folhas caindo
DOMINGO|Dia de descanso
TROVÃO|Barulho da tempestade
NUVEM|Flutua no céu
TEMPESTADE|Chuva forte com vento
OURO|Metal da medalha de campeão
PRATA|Metal do segundo lugar
FERRO|Metal forte
PEDRA|Pedaço de rocha
BALA|Docinho embrulhado
JOGO|Brincadeira com regras
INGRESSO|Bilhete do show
FEIRA|Lugar para comprar frutas
VIAGEM|Ir para longe nas férias
CARTA|Mensagem no envelope
SELO|Colamos no envelope
ROBÔ|Máquina que ajuda
FOGUETE|Vai para o espaço
MOTOR|Faz o carro andar
RODA|Parte redonda da bicicleta
CAPACETE|Protege a cabeça
CASACO|Roupa para o frio
LUVA|Esquenta a mão
CACHECOL|Esquenta o pescoço
BOLSO|Fica na calça
GARRAFA|Recipiente para água
FORNO|Assa o bolo
GELADEIRA|Deixa a comida fria
TAPETE|Cobre o chão
ESCADA|Subimos nela
MARTELO|Ferramenta para pregos
CÍRCULO|Forma redonda
QUADRADO|Quatro lados iguais
TRIÂNGULO|Três lados
NÚMERO|Um, dois ou três
FAMÍLIA|Pais e filhos
IRMÃO|Menino da mesma família
IRMÃ|Menina da mesma família
TIO|Irmão do pai ou da mãe
TIA|Irmã do pai ou da mãe
PRIMO|Filho do seu tio
CIDADE|Lugar com muitas casas
VILA|Cidade bem pequena
CAMINHÃO|Leva cargas pesadas
ÔNIBUS|Leva muitos passageiros
PRAIA|Areia e mar
SORVETE|Doce gelado
PIPOCA|Milho que estoura
CHOCOLATE|Doce feito de cacau
SUCO|Bebida de fruta"""

T3 = """VULCÃO|Montanha que solta lava
GELEIRA|Rio de gelo
CÂNION|Vale muito profundo
TORNADO|Redemoinho de vento
PORTO|Abrigo dos navios
BIBLIOTECA|Lugar para pegar livros
MUSEU|Lugar das obras de arte
TEATRO|Lugar das peças
ESTÁDIO|Campo grande de esporte
AEROPORTO|Os aviões decolam lá
BÚSSOLA|Aponta o norte
TELESCÓPIO|Para ver as estrelas
ÍMÃ|Atrai o ferro
PILHA|Energia do controle remoto
OXIGÊNIO|Gás que respiramos
GRAVIDADE|Força que nos prende ao chão
ENERGIA|Faz as máquinas funcionarem
ESQUELETO|Conjunto dos ossos
MÚSCULO|Ajuda a gente a se mexer
CORAÇÃO|Bombeia o sangue
CÉREBRO|Usamos para pensar
PULMÃO|Órgão da respiração
GOLFINHO|Mamífero marinho esperto
PINGUIM|Ave que não voa e vive no gelo
GIRAFA|Tem o pescoço comprido
CANGURU|Pula e tem bolsa
POLVO|Tem oito braços
LEOPARDO|Felino pintado
GORILA|O maior macaco
BORBOLETA|Nasce da lagarta
JACARÉ|Réptil dos rios do Brasil
PIRÂMIDE|Túmulo dos faraós
CAVALEIRO|Guerreiro de armadura
IMPÉRIO|Reino de um imperador
PIRATA|Ladrão dos mares
TESOURO|Riqueza escondida
LENDA|História antiga e mágica
MISTÉRIO|Enigma para resolver
AVENTURA|Viagem cheia de surpresas
CORAGEM|Bravura
PACIÊNCIA|Saber esperar com calma
LIBERDADE|Contrário de prisão
HARMONIA|Acordo tranquilo
SILÊNCIO|Nenhum barulho
EQUILÍBRIO|Estabilidade
CAPITÃO|Chefe do navio
DETETIVE|Desvenda mistérios
CIENTISTA|Pesquisa no laboratório
ENGENHEIRO|Projeta máquinas e pontes
DENTISTA|Médico dos dentes
ADVOGADO|Defende no tribunal
COZINHEIRO|Prepara a comida
JORNALISTA|Escreve as notícias
ORQUESTRA|Grande grupo de músicos
TROMPETE|Instrumento de metal
FLAUTA|Instrumento de sopro
TELA|Onde o pintor pinta
ESCULTURA|Estátua de pedra ou madeira
POESIA|Arte dos versos
ROMANCE|História longa
CAPÍTULO|Parte de um livro
ALFABETO|De A a Z
IDIOMA|O português é um
DICIONÁRIO|Livro das definições
JÚPITER|O maior planeta
SATURNO|Planeta dos anéis
MERCÚRIO|Planeta mais perto do Sol
GALÁXIA|A Via Láctea é uma
COMETA|Astro com cauda brilhante
ECLIPSE|A Lua esconde o Sol
HORIZONTE|Onde o céu encontra a terra
AMANHECER|Começo do dia
CALENDÁRIO|Tabela dos dias e meses
FÉRIAS|Tempo sem escola
FESTA|Grande comemoração
ANIVERSÁRIO|Dia em que você nasceu
PIQUENIQUE|Refeição ao ar livre
AVALANCHE|Neve que desce a montanha
RELÂMPAGO|Luz da tempestade
FURACÃO|Ciclone tropical
PIMENTA|Tempero que arde
ALHO|Tempero de cheiro forte
CANELA|Tempero de casca de árvore
ABACATE|Fruta verde e cremosa
ABACAXI|Fruta tropical com coroa
COCO|Fruta da praia com água dentro
COGUMELO|Nasce depois da chuva
SANDUÍCHE|Pão recheado
MACARRÃO|Massa italiana
PANQUECA|Massa fina e redonda
BAUNILHA|Sabor de sorvete
TECLADO|Usamos para digitar
INTERNET|Rede mundial
SOMBRINHA|Protege da chuva
MALA|Bagagem de viagem
PASSAPORTE|Documento para viajar
LANTERNA|Luz portátil
ÂNCORA|Segura o navio
CARNAVAL|Grande festa do Brasil
FUTEBOL|Esporte da bola nos pés"""

T4 = """ARQUIPÉLAGO|Grupo de ilhas
PENÍNSULA|Terra quase cercada de água
EQUADOR|Linha no meio da Terra
LATITUDE|Distância ao norte ou ao sul
TUNDRA|Planície gelada sem árvores
SAVANA|Campo dos leões
ESTUÁRIO|Foz larga de um rio
PLANALTO|Terreno plano e alto
MONÇÃO|Vento das chuvas de verão
MOLÉCULA|Grupo de átomos
NÊUTRON|Partícula sem carga
ELÉTRON|Partícula negativa
ENZIMA|Catalisador dos seres vivos
NÚCLEO|Centro da célula
FÓSSIL|Resto de um ser antigo
ERUPÇÃO|Saída de lava
PARADOXO|Ideia que se contradiz
METÁFORA|Comparação sem o como
ANTÔNIMO|Palavra de sentido contrário
SINÔNIMO|Palavra de mesmo sentido
PALÍNDROMO|Ovo ou radar
ANAGRAMA|Amor vira Roma
SONETO|Poema de catorze versos
HAICAI|Poeminha japonês
PRÓLOGO|Começo da peça
EPÍLOGO|Fim do livro
SINFONIA|Grande obra de orquestra
MELODIA|Música para cantarolar
ÓPERA|Teatro cantado
BALÉ|Dança na ponta dos pés
DINASTIA|Família de reis
FARAÓ|Rei do Egito
GLADIADOR|Lutador da arena romana
SAMURAI|Guerreiro japonês
MONARCA|Rei ou rainha
REPÚBLICA|País sem rei
CRÔNICA|Texto sobre o dia a dia
MANUSCRITO|Texto escrito à mão
ALGORITMO|Passo a passo lógico
PROGRAMA|Software do computador
REDE|Computadores ligados
SATÉLITE|Gira em volta de um planeta
MICROSCÓPIO|Aumenta o que é minúsculo
TERMÔMETRO|Mede a temperatura
BARÔMETRO|Mede a pressão do ar
PÊNDULO|Peso que balança no relógio
PRISMA|Separa a luz em cores
ESPECTRO|Conjunto das cores
HEMISFÉRIO|Metade do globo
NEBULOSA|Nuvem de gás no espaço
ASTEROIDE|Rocha do espaço
METEORO|Estrela cadente
ÓRBITA|Caminho de um planeta
CAMALEÃO|Muda de cor
TATU|Tem uma carapaça
FLAMINGO|Ave cor-de-rosa
ONÇA|Felino pintado do Brasil
OURIÇO|Bicho cheio de espinhos
ESCORPIÃO|Pica com a cauda
MORSA|Mamífero com presas
PELICANO|Ave com bolsa no bico
TUCANO|Ave de bico enorme
ARARA|Papagaio grande e colorido
PREGUIÇA|Animal lento que vive nas árvores
CAPIVARA|Maior roedor do mundo
AMBIÇÃO|Vontade de vencer
CURIOSIDADE|Vontade de saber
SAUDADE|Falta que alguém faz
GRATIDÃO|Agradecimento
HONESTIDADE|Qualidade de quem não mente
DILEMA|Escolha difícil
ESTRATÉGIA|Plano de ação
HIPÓTESE|Suposição para testar
TEOREMA|Verdade demonstrada
FRAÇÃO|Um meio, por exemplo
DECIMAL|Número com vírgula
PERÍMETRO|Contorno de uma figura
DIÂMETRO|Passa pelo centro do círculo
PARALELO|Como os trilhos do trem
EQUAÇÃO|Conta com sinal de igual
ARQUITETO|Desenha prédios
ASTRONAUTA|Viajante do espaço
FERREIRO|Trabalha o ferro
CARPINTEIRO|Trabalha a madeira
ACROBATA|Artista do circo
EMBAIXADOR|Representa um país
GEOGRAFIA|Estudo da Terra
HISTÓRIA|Estudo do passado
QUÍMICA|Ciência das reações
FÍSICA|Ciência da energia
INVENÇÃO|Criação nova
VENTILADOR|Sopra ar fresco
LUSTRE|Luminária pendurada no teto
FAROL|Torre que guia os navios
GLOBO|Bola que representa a Terra
ATLAS|Livro de mapas
HARPA|Instrumento de muitas cordas
SANFONA|Instrumento de fole do forró
XILOFONE|Instrumento de placas de madeira
CONTINENTE|A América é um
CAPITAL|Cidade do governo
FRONTEIRA|Limite entre países"""

T5 = """ACASO|Coincidência
MIRAGEM|Ilusão do deserto
LABIRINTO|Caminhos que confundem
EUFORIA|Alegria enorme
BARULHO|Som alto
CUME|Ponto mais alto
BRISA|Vento leve
EQUINÓCIO|Dia do mesmo tamanho da noite
SOLSTÍCIO|Dia mais longo ou mais curto
AURORA|Luz antes do nascer do sol
TSUNAMI|Onda gigante
ISTMO|Faixa de terra entre dois mares
OÁSIS|Água no deserto
DUNA|Morro de areia
DELTA|Foz em leque
ESMERALDA|Pedra preciosa verde
RUBI|Pedra preciosa vermelha
PÉROLA|Joia da ostra
CORAL|Forma recifes
AÇAFRÃO|Tempero caro e amarelo
COMINHO|Semente de tempero
FIGO|Fruta doce cheia de sementinhas
OSTRA|Concha que guarda a pérola
GAIVOTA|Ave do mar
FALCÃO|Ave de rapina veloz
POMBA|Ave da paz
SABIÁ|Pássaro que canta bonito
ESPONJA|Absorve água
FÊNIX|Ave que renasce das cinzas
CICLOPE|Gigante de um olho só
ESFINGE|Faz enigmas
CENTAURO|Metade homem, metade cavalo
GÊNIO|Sai da lâmpada mágica
ANEL|Vai no dedo
COROA|Fica na cabeça do rei
ESCUDO|Protege o cavaleiro
PENA|Escrevia-se com ela antigamente
TINTA|Líquido da caneta
MOSAICO|Imagem feita de pedacinhos
AFRESCO|Pintura na parede
CERÂMICA|Objetos de barro
FONTE|A água jorra dela
CÚPULA|Teto redondo
SACADA|Varanda do alto
CORREDOR|Passagem dentro de casa
PALCO|Onde os atores se apresentam
RITMO|Batida da música
CORDA|Fio do violão
FÁBULA|História com moral
PROVÉRBIO|Frase de sabedoria popular
RIMA|Mesmo som no fim do verso
ESPERANÇA|Esperar o melhor
LEALDADE|Fidelidade
SONHO|Acontece enquanto dormimos
IMAGINAÇÃO|Criar na cabeça
SABEDORIA|Qualidade do sábio
CALMA|Tranquilidade
SURPRESA|O que não se esperava
TRIGO|Vira farinha
FARINHA|Pó para fazer pão
ÓLEO|Usado para fritar
VINAGRE|Líquido azedo da salada
HORTELÃ|Erva de cheiro fresco
JASMIM|Flor branca perfumada
GIRASSOL|Flor que segue o sol
LAVANDA|Flor roxa perfumada
CACTO|Planta espinhosa do deserto
PINHEIRO|Árvore de Natal
CARVALHO|Árvore grande e forte
RAIZ|Fica embaixo da terra
SEMENTE|Dela nasce a planta
GALHO|Braço da árvore
NASCENTE|Onde o rio começa
POÇO|Buraco fundo com água
REPRESA|Segura a água do rio
LAGO|Água doce parada
CAVERNA|Gruta
COLINA|Morro pequeno
COSTA|Beira do mar
ONDA|Quebra na praia
NEBLINA|Nuvem rente ao chão
ORVALHO|Gotas da manhã
GEADA|Gelo fino de madrugada
COBRE|Metal avermelhado
DIAMANTE|Pedra mais dura
CARVÃO|Combustível preto
VAPOR|Água que virou gás
GELO|Água congelada
MÁQUINA|Aparelho que trabalha
PREGO|Batemos com martelo
PARAFUSO|Prego em espiral
SERROTE|Corta madeira
TESOURA|Corta papel
AGULHA|Usada para costurar
LINHA|Passa pela agulha
TECIDO|Pano das roupas
LÃ|Vem da ovelha
ALGODÃO|Fibra branca das roupas
SEDA|Tecido macio do bicho-da-seda
PERFUME|Cheiro gostoso
SABONETE|Para lavar as mãos
TOALHA|Para se enxugar
PENTE|Para pentear
ESCOVA|Para os dentes ou o cabelo
ÓCULOS|Ajuda a enxergar
PULSEIRA|Joia do pulso
COLAR|Joia do pescoço
CINTO|Segura a calça
BOTÃO|Fecha a camisa
MEIA|Vai antes do sapato
CUSCUZ|Prato de milho ou sêmola
TAPIOCA|Panqueca de mandioca
MANDIOCA|Raiz muito usada no Brasil
GOIABA|Fruta de polpa rosada
CAJU|Fruta da castanha
AÇAÍ|Fruto roxo da Amazônia
MARACUJÁ|Fruta azedinha do suco
TÂMARA|Fruta da palmeira
AZEITONA|Fruta pequena verde ou preta
ROMÃ|Fruta de grãos vermelhos
VAGALUME|Inseto que brilha à noite
LIBÉLULA|Inseto de asas transparentes
JOANINHA|Besourinho vermelho de pintas pretas
CIGARRA|Canta no verão
PINTINHO|Filhote da galinha
GATINHO|Filhote do gato
FILHOTE|Bebê de animal
CORDEIRO|Filhote da ovelha
POTRO|Filhote do cavalo
BEZERRO|Filhote da vaca
GIRINO|Filhote do sapo
BUQUÊ|Várias flores juntas
PÉTALA|Parte colorida da flor
CASCA|Pele da árvore ou da fruta
CASTANHA|Fruto seco do caju
ESQUILO|Sobe nas árvores
VEADO|Animal de chifres galhados
RIACHO|Rio pequeno
MARÉ|O mar sobe e desce
CACHOEIRA|Queda de água do rio
SAMBA|Ritmo do carnaval
FORRÓ|Dança do Nordeste
FREVO|Dança de Pernambuco
BRIGADEIRO|Docinho de chocolate de festa
PAÇOCA|Doce de amendoim
PASTEL|Salgado frito da feira
COXINHA|Salgado em forma de gota
GUARANÁ|Fruta do refrigerante
JABUTICABA|Fruta preta que nasce no tronco
PITANGA|Frutinha vermelha do Brasil"""

def norm(w):
    w = "".join(c for c in unicodedata.normalize("NFD", w.upper()) if unicodedata.category(c) != "Mn")
    return re.sub(r"[^A-Z]", "", w)

def parse(s):
    return [(norm(a), b.strip()) for a, b in (l.split("|", 1) for l in s.strip().splitlines())]

TIERS = [parse(t) for t in (T1, T2, T3, T4, T5)]
seen = set()
for t in TIERS:
    t[:] = [x for x in t if not (x[0] in seen or seen.add(x[0])) and len(x[0]) >= 2]
