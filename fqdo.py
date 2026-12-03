#IFT-1015: TP2-FQDO
#Long Bui, matricule: 20269717
#Belloua Rayane, matricule: 20337456
#
#Ce programme cherche les occurences d'un motifs dans un fichier
#et renvoie les lignes du fichier où le motif est trouvé.

import sys

arguments = sys.argv

script_name = sys.argv[0]
commande = sys.argv[1]
string = sys.argv[2]
fichier = sys.argv[3]

print("Number of elements:", len(sys.argv)) 
print("Commande:", commande)

def execute(commande):
    if commande[1] == 'v':
        pass
    if commande[1] == 'n':
        pass
    if commande[1] == 'h':
        pass
    else:
        raise ValueError("Argument optionnel inconnu")
execute(commande)





# example input: python fqdo.py -n grou tp2.md

# -v: description de commande fqdo.py + no vers.
# -n: numeroter les lignes de sortie (1.,2.,3.,...)
# -h: breve description des arguments acceptes
# - : error arg inconnu

# abstraction: 
#  1. couper le texte en lignes
#  2. trouver une chaine dans le texte
#  3. trouver une chaine suivi par une chaine
#  4. trouver soit chaine 1 soit chaine 2, separes par ',,' 
#  5. trouver une chaine separe par / 
#  6. trouver toutes les lignes avec une chaine vide (/)
#  7. retourner la(les) ligne(s) avec la chaine cible
#  8. numeroter les lignes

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
        if texte[debut].isalpha(): #not isspace
            i = debut+1
            while i < len(texte) and texte[i].isalpha():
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
    assert Segmentation("En informatique, un fichier texte ou fichier texte brut \
est un fichier dont le contenu représente uniquement une suite de caractères; \
il utilise nécessairement une forme particulière de codage des caractères qui \
peut être une variante ou une extension du standard ASCII. Il n'existe aucune \
définition officielle, et les différentes interprétations de ce qu'est un\
fichier texte partagent des propriétés essentielles.")
#Je les vérifié avec codeboot, ça marche. 
#les ' \' c'est juste pour changer de lignes et l'espace c'est pour éviter que les mots 
#mots se collent.
#idéalement il faudrait l'essayer avec readFile avec un vrai fichier .text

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
    assert print(AnalyseMotif('aa..bb')) = [['aa', 'bb']]
    assert print(AnalyseMotif('aa./.bb')) = [['aa..bb']]
    assert print(AnalyseMotif('aa..//..bb')) = [['aa', '/', 'bb']]
    assert print(AnalyseMotif('')) = [['']]
    assert print(AnalyseMotif('Une chaîne de caractères quelconque')) = [['Une chaîne de caractères quelconque']]

#Utiliser un compteur + chercheur de lignes -> print('compteur -', ['Le contenu de la ligne']) == #ligne - ['Le contenu de la ligne']. 

#def LignesAlternative(segments, lignes):
    #Fonction qui cherche toutes les alternatives pour 
    #chaque types de motifs et leurs lignes
#resultats = []
#for i in range(len(lignes)):
    


#def AfficherLignes(numeros, lignes):
    #Fonction qui renvoie toutes les lignes où le motif apparaît


#def erreur() :
    #Fonction qui renvoie les erreurs dû au motif ou si non trouvé 
