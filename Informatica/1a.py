import numpy as np, sounddevice as sd
note={
#     DO     DO#    RE     RE#    MI     FA    FA#    SOL    SOL#    LA    SIb     SI      
    "q":0, "w":1, "e":2, "r":3, "t":4, "y":5, "u":6, "i":7, "o":8, "p":9, "a":10, "s":11,
    "d":12,"f":13,"g":14,"h":15,"j":16,"k":17,"l":18,"z":19,"x":20,"c":21,"v":22,"b":23,
    "n":24,"m":25,"Q":26,"W":27,"E":28,"R":29,"T":30,"Y":31,"U":32,"I":33,"O":34,"P":35,
    "A":36,"S":37,"D":38,"F":39,"G":40,"H":41,"J":42,"K":43,"L":44,"Z":45,"X":46,"C":47,
    "V":48,"B":49,"N":50,"M":51,"!":52,"£":53,"€":54,"$":55,"%":56,"&":57,"/":58,"=":59,
    "?":60,"^":61,"|":62,"+":63,"*":64,"<":65,">":66,"@":67,"#":68,"à":69,"è":70,"ì":71,
    "ò":72,"ù":73,"ä":74,"ë":75,"ï":76,"ö":77,"ü":78,"Ä":79,"Ë":80,"Ï":81,"Ö":82,"Ü":83,"°":84,
    "-":101,",":102,".":103,":":104,"(":105,")":106,"[":107,"]":108
}
k=[]
esci=False
while not esci:
    try:
        bpm=int(input("Scegli i BPM: "))
        if bpm>0: esci=True
        else: print("Non devono essere minori o uguali a 0!")
    except: print("Valore non valido!")
esci=False
while not esci:
    continua=True
    col=input("Inserisci la notazione di Col: ")
    for i in col:
        if i not in note.keys():
            print(f"{i} non fa parte del dizionario!")
            continua=False
    esci=True
if continua:
    for i in col: k.append(i)
    for j in range(len(k)):
        if note[k[0]]>100 or note[k[-1]]>100: print("Il primo o l'ultimo valore non possono contenere un simbolo di pulsazione!")
        else:
            durata=60/bpm; camp=44100
            if j in note.keys():
                fr=32.703*2**int(note[k[j]])/12
                if k[j]=="-" and k[j+1].isdigit() and k[j-1] in note.keys():
                    t=np.linspace(0,durata/k[j+1],int(camp*durata))
                onda=np.sin(2*np.pi*fr*t)