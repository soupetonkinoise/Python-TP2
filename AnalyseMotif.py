def Separer(motif, sep): #sep = '.' ou ',' ou '/'
    
    segments =[]
    debut = 0
    compte = 0
    
    x = motif.find(sep)
    
    while x < len(motif):
        
        debut = x  #new starting point is x
            
        while x < len(motif) and motif[x] == sep: #compter tous les sep. consecutifs
            x += 1; compte += 1    
        if compte == 1:
            x += 1; compte = 0; continue #reset compte
        elif compte == 0:
            x += 1; continue #continuer au prochain caractere
        elif compte >= 2:
            if debut==0:
                motif = motif[x:]
                compte = 0
                x = 0
                continue
            else:
                segments.append(motif[:debut])
                motif = motif[x:]
                if len(motif) == 0:
                    break
            compte = 0
            x = 0
            continue
                
    if x >= len(motif):
        if compte == 0 or compte == 1:
            segments.append(motif)
            return segments
        elif len(motif)==0:
            return segments

def AnalyseMotif(motif):

    alternatives = [] #liste qui contient toutes les alternatives 
    segments = struct(virgule=[],points=[])#ex: pour motif = grou..pe, segments = ["grou", "pe"]
    # m = '' #les lettres de gauche à droite du motif
    debut = 0
    compte = 0
    
    x = motif.find('.')
    y = motif.find(',')
    z = motif.find('/')
    
    if y != -1:
        segments.virgule = Separer(motif, ',')
            
        for v in segments.virgule:
            if v.find('.')!=-1:
                sleep(2)
                segments.points=AnalyseMotif(v).points
                segments.virgule.remove(v)
        return segments
                
                
        
    #elif x == -1: # -1: pas de '.', 1: on garde le '.'
    #    segments.points.append(motif)
    #    return segments
          
    elif x != -1:
        segments.points = Separer(motif, '.')
        return segments
        
            

    
    
#print(Separer('titi..toto', '.'))                  
print(AnalyseMotif('.......titi,,to...to'))

