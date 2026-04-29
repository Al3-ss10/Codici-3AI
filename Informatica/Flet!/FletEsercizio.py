import flet as f
#nome, cognome, classe, M/F
def main(page: f.Page):
    def check(e):
        if nome.value=="":
            nome.label=""
            nome.label+="Manca il nome"
        if cog.value=="":
            cog.label=""
            cog.label+="Manca il cognome"
        if mag.value=="":
            mag.label=""
            mag.label+="Manca l'età"
        if sx.value=="":
            sx.label=""
            sx.label+="Manca il sesso"

    titolo=f.Text(
        "Campionato freccette",size=50,color=f.Colors.ORANGE,
        bgcolor=f.Colors.BLACK,weight=f.FontWeight.BOLD)
    nome=f.TextField(label="Nome",on_submit=check)
    cog=f.TextField(label="Cognome",on_submit=check)
    mag=f.TextField(label="Sei maggiorenne?",on_submit=check)
    sx=f.TextField(label="Sesso",on_submit=check)

    layout=f.Column([
        f.Row([titolo]),
        f.Row([nome,cog]),
        f.Row([mag,sx]),
    ])
    page.add(layout)
f.run(main)