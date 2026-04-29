import datetime
import flet as f

def main(page: f.Page):
    # Eventi
    def btNome_click(e): #def dentro un altro def
        print("scrivo nella console") #si scrive su console per il debug

    def btFaiQ_click(e): #"e" per forza ma il nome lo scelgo io, NON mettere il richiamo ma solo il nome
        print("Qualcosa premuto")
        tbConta.value=int(tbConta.value)+1

    def btFaiQ_hover(e):
        lbTitolo.bgcolor=f.Colors.RED_800
        print("hoverato")
    
    def bt_click(e):
        b=e.control.content
        tb01.value+=b

    # Controlli
    # https://flet-controls-gallery.fly.dev/
    lbTitolo=f.Text("Uso controlli Flet",size=50,color=f.Colors.BLACK,weight=f.FontWeight.BOLD)
    tbNome = f.TextField(label="Inserire nome", icon=f.Icons.GROUP_ADD)
    btNome = f.Button("Conferma", on_click=btNome_click)
    lbNome = f.Text("Messaggio")
    btfai01 = f.Button("Fai qualcosa", on_click=bt_click, on_hover=btFaiQ_hover)
    tbConta = f.TextField(value=0)
    tb01 = f.TextField("Contenuto da elaborare")
    #flet presuppone che il programma giri su tutto
    #label=... -> parametri nominali, "Fai qualcosa" -> parametri posizionali

    # Layout pagina
    layout = f.Column([
        f.Row([lbTitolo]),
        f.Row([btfai01,tbConta]),
        f.Row([ f.Text("App dimostrativa per l'uso dei controlli") ]),
        f.Row([ tbNome, btNome ]),
        f.Row([ lbNome ]),
        f.Row([ f.Text("Divertiti con il mio programma") ]),
        f.Row([tb01])
    ])

    page.add(layout)

f.run(main)
