def gravità():
    pianeti={"mercurio":3.7,"venere":8.87,"terra":9.81,"marte":3.71,"giove":24.79,"saturno":10.44,"urano":8.87,"nettuno":11.15}
    p=input("Inserisci un pianeta: ").strip().lower()
    if p in pianeti.keys(): g=pianeti[p]
    else: print("Pianeta non trovato!")
    return g