#IFT-1015: TP2-FQDO
#Long Bui, matricule: 20269717
#Belloua Rayane, matricule: 20337456
#
#Ce programme cherche les occurences d'un motifs dans un fichier
#et renvoie les lignes du fichier où le motif est trouvé.

import sys

arguments = sys.argv

description = 'description de commande fqdo.py + no vers.'
liste_arguments_acceptes = "Un example de input: python fqdo.py -n grou tp2.txt\n- Les arguments optionels: -v, -h, -n (inserer -v pour voir la liste des commande)\n- Un motif de mot à rechercher\n- Le path de fichier texte\n\nLes motifs utilisés par fqdo peuvent être constitués des éléments suivants:\n- Des chaînes de caractères qui doivent être trouvées littéralement, comme grou dans l'exemple précédant.\n- L'élément .. qui accepte une chaîne de caractères quelconque.\n- L'élément ,, qui sépare deux motifs, où il suffit qu'un des deux soit trouvé.\n- L'élément // qui accepte seulement la chaîne /.\n- L'élément / qui accepte seulement la chaîne vide."

def execute(arguments):
    
    if arguments[1] == '-v': #imprimer la description de fqdo.py
        print(description)

    elif arguments[1] == '-h': #imprimer les arguments acceptes
        print(liste_arguments_acceptes)

    elif arguments[1] == '-n': #renvoyer les lignes numerotees
        texte = ReadFile(str(arguments[3]))
        lignes = decoupeLignes(texte)
        motif = AnalyseMotif(arguments[2])
        AfficherLignes(lignes, motif, 1)

    elif (not arguments[1].isspace()) and arguments[1] != '-': #motif, fichier
        texte = ReadFile(str(arguments[2]))
        lignes = decoupeLignes(texte)
        motif = AnalyseMotif(arguments[1])
        print(motif)
        AfficherLignes(lignes, motif, 0)
    else:
        raise ValueError("Argument optionnel inconnu")

# example input: python fqdo.py -n grou tp2.md

# -v: description de commande fqdo.py + no vers.
# -n: numeroter les lignes de sortie (1.,2.,3.,...)
# -h: breve description des arguments acceptes
# - : error arg inconnu

#1-Fonction qui segmente le contenu du fichier en tableau

def ReadFile(path):
    return open(path, 'rb').read().decode('utf-8')
#Voir p.48 10- Fichier

def decoupeLignes(texte):
#Fait une découpe pour chaques lignes du fichier 
    return texte.splitlines()

def segmentation(texte):
#Sépare les mots du texte 
    resultat = []
    debut = 0

    while debut < len(texte):
        if not texte[debut].isspace(): 
            i = debut+1
            while i < len(texte) and not texte[i].isspace():
                i += 1
            resultat.append(texte[debut:i])
            debut = i+1
        else:
            debut += 1

    return resultat
#Voir p.59 9-Traitement de texte
#On pourrait faire en sorte d'ajouter les ponctuations (virgules, points, etc.) 
#et les chiffres si c'est nécessaire On aurrait donc dans notre tableau des [1] et [,] 

def segmentationLignes(texte):
#Fait une liste de mots par lignes
    resultat = []
    for ligne in decoupeLignes(texte):
        resultat.append(segmentation(ligne))
    return resultat

def test_Segmentation():
    assert segmentation("En informatique, un fichier texte ou fichier texte brut \
est un fichier dont le contenu représente uniquement une suite de caractères; \
il utilise nécessairement une forme particulière de codage des caractères qui \
peut être une variante ou une extension du standard ASCII. Il n'existe aucune \
définition officielle, et les différentes interprétations de ce qu'est un\
fichier texte partagent des propriétés essentielles.")
#Je les vérifié avec codeboot, ça marche. 
#les ' \' c'est juste pour changer de lignes et l'espace c'est pour éviter que les mots 
#mots se collent.
#idéalement il faudrait l'essayer avec readFile avec un vrai fichier .text

def MotifEchappement(texte):
    lignes = segmentationLignes(texte)

    for ligne in lignes: #on cherche dans chaque ligne
        for mot in ligne: #on cherche dans chaque mot du ligne 
            x = mot.find('/') #x est l'index de l'element '/' dans le mot
            if x == -1: #'/' n'est pas la
                continue
            elif x <= len(mot): #on a trouvé '/' dans un mot, ou l'element '/'
                print(ligne) #imprimer cette ligne

def AnalyseMotif(motif):
    #Fonction qui analyse le motif en donnant une liste 
    #d'alternatives qui match les types de motif
    #On a que (..) = chaîne de caractères quelconque ex : grou..pe 
    #qui reviens à chercher grou suivi de pe sur la même ligne
    #on a que (,,) = séparation d'un ou plusieurs motifs ex: aa,,bb
    #qui reviens à chercher le premier des deux qui apparait lors de la recherche
    #on a que (//) = le caractère '/' lui-même, donc on cherche la ou les lignes
    #qui contiennent ce caractère. 
    #on a que (/) = chaîne vide soit toutes les lignes si on cherche uniquement /
    #ex: aa./.bb reviens à chercher aa et bb sur la même ligne

    alternatives = [] #liste qui contient toutes les alternatives 
    segments = [] #ex: pour motif = grou..pe, segments = ["grou", "pe"]
    m = '' #les lettres de gauche à droite du motif
    i = 0 
    
    while i < len(motif): #Une chaîne de caractères quelconque
        n = motif[i:i+2]
        if n == "..":
            segments.append(m) #donne ["grou"] dans segments si on suit l'ex prècedent
            m = "" #on remet à vide
            i += 2 #on recommence mais avec le reste du motif après les (..)
                   #on aura au final ["grou", "pe"] sans les (..)
        elif n == ",,": #Séparation de deux motifs 
            segments.append(m)
            alternatives.append(segments)
            segments = []
            m = ""
            i += 2
        elif n == "//":               # la chaîne "/"
            m += "/"
            i += 2
        elif motif[i] == "/":         # la chaîne vide : on n'ajoute rien
            i += 1
        else:                         # caractère littéral
            m += motif[i]
            i += 1
   
    segments.append(m)
   
    alternatives.append(segments)
   
    return alternatives

def test_AnalyseMotif():
    assert AnalyseMotif('aa..bb') == [['aa','bb']]
    assert AnalyseMotif('aa./.bb') == [['aa..bb']]
    assert AnalyseMotif('aa..//..bb') == [['aa', '/', 'bb']]
    assert AnalyseMotif('') == [['']]
    assert AnalyseMotif('Une chaîne de caractères quelconque') == [['Une chaîne de caractères quelconque']]


#Utiliser un compteur + chercheur de lignes -> print('compteur -', ['Le contenu de la ligne']) == #ligne - ['Le contenu de la ligne']. 
            

def AfficherLignes(lignes, motif, numeroter):
    #numeroter: 0 - sans nombre, 1 - avec nombre
    compte = 0   #comptage de ligne
    existe = False   #si un motif existe, on ignore les autres 
    resultat = []    #tableau des lignes cherchees
    

    for m in motif: #[['gro'], ['pe']]
        
        for ligne in lignes:
            compte += 1
            
            if len(m) == 1: #un seule mot
                x = ligne.find(m[0])
                y = x
                    
            elif len(m) == 2: #deux mots
                x = ligne.find(m[0]) #'grou'
                y = ligne.rfind(m[1]) #'pe'
                
            if x == -1 or y == -1 or y < x: #'pe..grou' -> continue
                continue
            else:
                existe = True
                if numeroter == 1:
                    ligne = str(compte)+'. '+ligne
                resultat.append(ligne)
                            
        if existe == True:
            break
           
    for r in resultat:
        print(r)

execute(arguments)