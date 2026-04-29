#realizzare un programma dotato di menù in grado di fornire le seguenti funzionalità: menù di scelta dei comandi; gestisce (CRUD) le informazioni relative a una raccolta di videogiochi. Ogni videogioco dispone delle seguenti caratteristiche: titolo; piattaforma (PC, PSx, Xbox...); supporto (es. disco); PEGI; distributore; anno d'uscita; prezzo; genere; numero di giocatori; nuovo/usato; carica e salva; copertina dalle API
import json
from termcolor import cprint
def menu():
    print("Videogame collection!")
    print("1 - Add a game")
    print("2 - View your games")
    print("3 - Delete a game")
    print("Q - Save and quit")
    cor=False
    while not cor:
        sc=input("What do you choose? ").strip().upper()
        if sc not in ("1","2","3","Q"): cprint("Non-valid choice! :(","red")
        else: cor=True
    return sc
def save(g,f):
    file=open(f,"w",encoding="utf-8")
    file.write(json.dumps(g)) #dumps() trasforma in STRINGA travestita da JSON
    file.close()
def upload(f):
    file=open(f,"r",encoding="utf-8")
    righe=json.loads(file.read()) #loads() trasforma il JSON nel dizionario
    file.close()
    return righe
def add(g):
    info=[]
    print()
    tit=input("What's the game's title? ").strip().title()
    cor=False
    while not cor:
        plat=input("What platform do you play it on? (PC, PSx, Xbox, mobile...) ").strip().title()
        if plat not in ("Pc","Ps1","Ps2","Ps3","Ps4","Ps5","Xbox 360","Xbox One","Xbox X","Nintendo Switch","Nintendo Switch 2","Mobile","Steam Deck"): cprint("Non-valid platform! :(","red")
        else: cor=True
    info.append(plat) #piattaforma
    cor=False
    while not cor:
        sup=input("What kind of support? Disc or Digital? ").strip().title()
        if sup not in ("Disc","Digital"): cprint("Non-valid support! :(","red")
        elif sup=="Disc" and info[0]=="Mobile": cprint("A disc in a phone?!","red")
        else: cor=True
    info.append(sup) #supporto
    soft=input("What's its software house? ").strip().title()
    info.append(soft) #casa di sviluppo
    cor=False
    while not cor:
        try:
            pegi=int(input("What's the PEGI? (adviced age) ").strip())
            if pegi<=3: cprint("It's under the minimum age!","red")
            else: cor=True
        except: cprint("The PEGI must be a whole number :(","red")
    info.append(pegi) #limite PEGI
    cor=False
    while not cor:
        try:
            year=int(input("Which was the release year? ").strip())
            if year<=1945: cprint("Too early!","red")
            elif year>2026: cprint("We haven't even reached it!","red")
            else: cor=True
        except: cprint("Non-valid year! :(")
    info.append(year) #anno d'uscita
    cor=False
    while not cor:
        try:
            pr=float(input("What's the price? ").strip())
            if pr<0: cprint("Price can't be negative! :(","red")
            else: cor=True
        except: cprint("Non-valid price! :(")
    info.append(pr) #prezzo
    genre=input("What genre is it? ").strip().title()
    info.append(genre) #genere
    cor=False
    while not cor:
        onl=input("Is it an online game? (yes/no) ").strip().lower()
        if onl not in ("yes","no"): cprint("Non-valid choice! :(","red")
        else: cor=True
    info.append(onl) #single/multi player
    cor=False
    while not cor:
        try:
            pl=int(input("How many players can play? ").strip())
            if pl<=0: cprint("No games with 0 players exist...","red")
            else: cor=True
        except: cprint("Non-valid amount of players! :(","red")
    info.append(pl) #quanti giocatori
    cor=False
    while not cor:
        use=input("New or used? ").strip().title()
        if use not in ("New","Used"): cprint("Non-valid choice! :(","red")
        else: cor=True
    info.append(use) #nuovo/usato
    info.append(tit)
    g[tit]=info
    cprint("Game registered!","green")
    print()
    return g,tit
def view(g):
    print()
    if len(g)==0: cprint("You added no games...","red")
    else:
        counter=1
        for t in g:
            print(f"{counter}. {g[t][10]}:")
            print(f"{g[t][0]} | {g[t][1]} | Made by {g[t][2]} | PEGI {g[t][3]} | Released in {g[t][4]} | Price: {g[t][5]}$ | Genre: {g[t][6]} | Online: {g[t][7]} | {g[t][8]} players | {g[t][9]}")
            print()
            counter+=1
def cancel(g):
    view(g)
    cor=False
    while not cor:
        elim=input("Which game do you want to delete? ").strip().title()
        if elim not in g: cprint("Game not found! :(","red")
        else: cor=True
    g.pop(elim)
    cprint("Game deleted!","green")
#programma principale
FILE="File di testo/games.json"
games={}
games=upload(FILE)
count=0
exit=False
while not exit:
    choice=menu()
    if choice=="1": games,title=add(games)
    elif choice=="2": view(games)
    elif choice=="3": cancel(games)
    elif choice=="Q":
        print("Arrivederci!")
        save(games,FILE)
        exit=True