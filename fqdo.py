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

#Cas d'une chaîne de caractères avec et sans espacements

