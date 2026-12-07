#IFT-1015: TP2-FQDO
#Long Bui, matricule: 20269717
#Belloua Rayane, matricule: 20337456
#
#Ce programme cherche les occurences d'un motifs dans un fichier
#et renvoie les lignes du fichier où le motif est trouvé.

import sys

arguments = sys.argv
description = open('description.txt','rb').read().decode('utf-8')
liste_arguments_acceptes = open('liste_arguments_acceptes.txt','rb').read().decode('utf-8')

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

    elif (not arguments[1].isspace()) and arguments[1][0] != '-': #motif, fichier
        texte = ReadFile(str(arguments[2]))
        lignes = decoupeLignes(texte)
        motif = AnalyseMotif(arguments[1])
        AfficherLignes(lignes, motif, 0)
        
    else:
        raise ValueError("Argument optionnel inconnu")

# example input: python fqdo.py -n grou tp2.md

# -v: description de commande fqdo.py + no vers.
# -n: numeroter les lignes de sortie (1.,2.,3.,...)
# -h: breve description des arguments acceptes
# - : error arg inconnu

#Fonction qui lit le fichier demandé                   
def ReadFile(path):
    return open(path, 'rb').read().decode('utf-8') #Voir p.48 10- Fichier

#Fait une découpe pour chaques lignes du fichier 
def decoupeLignes(texte):
    return texte.splitlines()

#Fonction qui analyse le motif et crée une liste de possibilités qui match les types de motif
def AnalyseMotif(motif):
    #On analyse le motif et ses éléments par ordre de priorité
    #de possibilités qui match les types de motif
    #On a que (..) = chaîne de caractères quelconque ex : grou..pe 
    #qui reviens à chercher grou suivi de pe sur la même ligne
    #on a que (,,) = séparation d'un ou plusieurs motifs ex: aa,,bb
    #qui reviens à chercher la ligne qui affiche soit 'aa' soit 'bb' soit les deux 
    #segments dans la même ligne
    #on a que (//) = le caractère '/' lui-même, donc on cherche la ou les lignes
    #qui contiennent ce caractère. 
    #on a que (/) = chaîne vide soit toutes les lignes si on cherche uniquement /
    #ex: aa./.bb reviens à chercher le motif 'aa..bb' sans considerer l'élément (..)

    possibilités = [] #liste qui contient toutes les possibilités
    segments = [] #ex: pour motif = grou..pe, segments = ["grou", "pe"]
    m = '' #les lettres de gauche à droite du motif
    i = 0 
    
    while i < len(motif): #voir p.66 09-traitement de texte
        n = motif[i:i+2]  #comparaison de tranches à partir de i, on a deux caractères qui se suivent:
        if n == "..":     #("..", ",,", "//")
            segments.append(m) #donne ["grou"] dans segments si on suit l'ex. prècedent
            m = "" #on remet à vide
            i += 2 #on recommence mais avec le reste du motif après les (..)
                   #on aura au final ["grou", "pe"] sans les (..)
        elif n == ",,": #Séparation de deux motifs 
            segments.append(m)
            possibilités.append(segments)
            segments = []
            m = ""
            i += 2
        elif n == "//":               
            m += "/"
            i += 2
        elif motif[i] == "/":         
            i += 1
        else:                       
            m += motif[i]
            i += 1
   
    segments.append(m)
   
    possibilités.append(segments)
   
    return possibilités
            
#compte les lignes et affiche le numéro de la lignes avec sont contenu qui correspond à notre motif
def AfficherLignes(lignes, motif, numeroter):
    #numeroter: 0 - sans nombre, 1 - avec nombre
    x = 0
    existe = False   #si un motif existe, on ignore les autres 
    resultat = []    #tableau des lignes cherchees
    
    for m in motif:  #[['gro'], ['pe']]
        compte = 0   #comptage de ligne, reset après chaque motif
        
        for ligne in lignes:
            compte += 1
            
            if len(m) == 1: #un seule mot
                x = ligne.find(m[0])
                    
            elif len(m) >= 2: #deux mots et plus, ex ['grou','p','e']
                index = 0
                x = ligne.find(m[index]) #'grou'
                while x != -1 and index < len(m)-1:
                    index += 1
                    x = ligne.find(m[index], x)    
                
            if x == -1:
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
    return resultat  #pour les test unitaires

execute(arguments)

#Tests unitaires des fonctions:
def test_decoupeLignes():
    
    assert decoupeLignes("") == []
    assert decoupeLignes("a/nb") == ["a", "b"]
    assert decoupeLignes('\n\n\n') == ['','','']
    assert decoupeLignes('Ligne 1\nLigne 2\nLigne 3') == ['Ligne 1','Ligne 2','Ligne 3']
    assert decoupeLignes(('groupe\nLe groupe de travail\ngrou pe')) == ['groupe', 'Le groupe de travail', 'grou pe']

def test_AnalyseMotif():
    assert AnalyseMotif('aa..bb') == [['aa','bb']]
    assert AnalyseMotif('aa./.bb') == [['aa..bb']]
    assert AnalyseMotif('aa..//..bb') == [['aa', '/', 'bb']]
    assert AnalyseMotif('') == [['']]
    assert AnalyseMotif('Une chaîne de caractères quelconque') == [['Une chaîne de caractères quelconque']]

def test_AfficherLignes():
    texte ='grou pe\npe puis grou\ngrou..pe\ngrou/pe\ngrou//pe\ntiti\ntoto\ntiti et toto\nabc\nabcd\naa\naaaa'
    lignes = texte.splitlines()
    assert AfficherLignes(lignes,['titi'],0) == ['titi', 'titi et toto']
    assert AfficherLignes(lignes,[['titi'],['toto']],0) == ['titi', 'titi et toto']
    assert AfficherLignes(lignes,[['titi','toto']],0) == ['titi et toto']
    assert AfficherLignes(lignes,[['ti','ti'],['to','to']],0) == ['titi', 'titi et toto']
    assert AfficherLignes(lignes,[['/']],0) == ['grou/pe', 'grou//pe']
    assert AfficherLignes(lignes,[['']],0) == ['grou pe', 'pe puis grou', 'grou..pe', 'grou/pe', 'grou//pe', 'titi', 'toto', 'titi et toto', 'abc', 'abcd', 'aa', 'aaaa']
            
def test_unitaires():
    test_decoupeLignes()
    test_AnalyseMotif()
    test_AfficherLignes()

test_unitaires()

    
