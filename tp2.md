# Survol
Ce TP vise à améliorer votre compréhension de la programmation ainsi que de l'organisation des ordinateurs en utilisant Python pour écrire un programme pour utilisation sur la ligne de commande. Les étapes de ce travail sont les suivantes:

- Parfaire sa connaissance de Python et des systèmes informatiques.
- Lire et comprendre cette donnée.
- Écrire le programme demandé.
- Le documenter convenablement, y compris une bonne couverture de tests.
- Ce travail est à faire en groupes de 2 étudiants. Aucun retard ne sera accepté. Indiquez clairement votre nom au début de chaque fichier.

# Travail en groupe
Le but du travail en groupe n'est pas de diviser la quantité de travail, mais de vous aidez à apprendre, mutuellement. Autant que possible suivez les principes de la programmation en binôme.

On ne saurait trop insister sur l'importance de ne pas vous diviser le travail:

- On s'attend à ce que vous ayez compris l'ensemble du travail. Si vous avez travaillé sur une partie mais que c'est une autre partie qui apparaît à l'examen, cela vous pénalise (c'est pas rare).
- Si votre coéquipier·e abandonne ou disparaît, ce qui arrive typiquement peu avant la remise, vous risquez moins de vous retrouver avec la moitié du travail manquant (c'est pas rare non plus).
- La nature du travail fait qu'il est généralement plus rapide et efficace de travailler à deux sur le même code que chacun de son côté sur des sections différentes.
- Même si une personne est beaucoup plus familière avec la programmation que l'autre, elle améliorera sa compréhension du problème en l'expliquant à l'autre personne (les profs apprennent beaucoup en enseignant).
- Ceux qui ne peuvent pas faire ce travail en groupe doivent d'abord en obtenir l'autorisation suite à une demande bien justifiée, et l'évaluation de leur travail n'en tiendra pas compte. Des groupes de 3 ou plus sont exclus.

# FQDO
Votre travail concise à implémenter le programme fqdo.py qui est une version simplifiée du programme Unix classique grep.

Comme son nom le suggère, fqdo.py sert à chercher les occurrences d'un motif dans des fichiers. Plus spécifiquement, il renvoie les lignes du fichier d'entrée dans lesquelles le motif est trouvé. Par exemple on peut chercher le motif grou dans le fichier tp2.md comme suit:

% python fqdo.py grou tp2.md
Ce travail est à faire en groupes de 2 étudiants. 
### Travail en groupe
Le but du travail en groupe n'est pas de diviser la quantité de travail,
[...]
%
Motifs
Les motifs utilisés par fqdo peuvent être constitués des éléments suivants:

- Des chaînes de caractères qui doivent être trouvées littéralement, comme grou dans l'exemple précédant.
- L'élément .. qui accepte une chaîne de caractères quelconque.
- L'élément ,, qui sépare deux motifs, où il suffit qu'un des deux soit trouvé.
- L'élément // qui accepte seulement la chaîne /.
- L'élément / qui accepte seulement la chaîne vide.
Ainsi le motif groupe ne sera trouvé que si le texte contient la sous-chaîne groupe, alors que le motif grou..pe sera trouvé sur n'importe quelle ligne où on peut trouver grou suivi plus loin de pe. Vu que la recherche se fait par ligne, le motif grou...pe ne sera trouvé que si le pe est sur la même ligne que le grou qui le précède.

De son côté, le motif titi,,grou..pe,,toto trouvera les lignes qui contiennent soit titi, soit toto, soit grou suivi plus loin de pe.

Finalement le / est utilisé comme caractère d'échappement: le motif grou/pe se comporte exactement comme groupe, mais par contre le motif grou./.pe ne sera trouvé que sur les lignes qui contiennent la chaîne de caractères grou..pe et non comme le motif grou..pe, et le motif grou//pe ne sera trouvé que sur les lignes qui contiennent la chaîne de caractères grou/pe.

# Arguments
En plus du motif cherché et du fichier dans lequel on veut le chercher, fqdo.py doit accepter les arguments optionnels suivants, qui ne peuvent venir qu'au début des arguments, avant le motif:

- -v: Affiche une brève description de la commande fqdo.py ainsi que son numéro de version.
- -n: Demande à fqdo.py de précéder chaque ligne en sortie avec son numéro (où la première ligne d'un fichier est la ligne 1).
- -h: Affiche un brève description des arguments acceptés par fqdo.py.
- Toute autre argument qui commence par - devrait causer un message d'erreur pour argument optionnel inconnu.
Ainsi:

% python fqdo.py -n grou tp2.md  
15:Ce travail est à faire en groupes de 2 étudiants.   
19:### Travail en groupe  
21:Le but du travail en groupe n'est pas de diviser la quantité de travail,  
[...]  
%  
Primitives à utiliser  
Mis à part readFile, qui est décrit dans les notes de cours, vous aurez besoin de sys.argv pour accéder aux arguments de la commande et en extraire le motif, le nom du fichier, ainsi que les options. Pour avoir accès à sys.argv, il faut ajouter import sys au début du fichier, suite à quoi sys.argv contient la liste des arguments, où sys.argv[0] est le nom de la commande (le "zéroième argument").

Aussi, assurez-vous de définir une fonction match_fqdo_glob_pattern.

# Évaluation
Honnêté, intégrité, fraude, et plagiat  
Nous présumons que vous avez écrit vous-même l'entièreté des documents que vous rendez. Si ce n'est pas le cas, où pas entièrement, il est donc de votre devoir, pour éviter d'être en situation de fraude, de clarifier quelles parties ont été prises d'un voisin, fournies par un générateur de texte, extraites d'un site web, etc...

# Critères
Du plus important au moins important:

Exactitude: Respect rigoureux des spécifications.  
Décomposition: Découpage fonctionnel judicieux.  
Tests: Bonne couverture de tests unitaires.  
Nommage: Identifiants clairs et explicites, dans un style cohérent (camelCase ou snake_case).  
Élégance et lisibilité: Code bien structuré, aéré avec des lignes vides appropriées.  
Documentation: Présence d'un en-tête de commentaire explicatif pour chaque fonction.  
Performance: Temps d'exécution raisonnable.  
