import flet as f

def main(page: f.Page):
    # Eventi
    def check(e):
        if tfN.value=="": tfN.bgcolor=f.Colors.RED
        else: tfN.bgcolor=f.Colors.WHITE
        if tfC.value=="": tfC.bgcolor=f.Colors.RED
        else: tfC.bgcolor=f.Colors.WHITE

    # Controlli
    # https://flet-controls-gallery.fly.dev/
    # https://examples.flet.dev/icons_browser/
    
    tfN=f.TextField(label="Inserisci il tuo nome",hint_text="Mario")
    tfC=f.TextField(label="Inserisci il tuo cognome",hint_text="Bros")
    cm=f.Dropdown(
                label="Comune di provenienza",
                options=[
                    f.DropdownOption("1"),
                    f.DropdownOption("2"),
                    f.DropdownOption("3"),  
                    f.DropdownOption("4"),
                    f.DropdownOption("5"),
                    f.DropdownOption("6")
                ])
    

    # Layout pagina
    form = f.Column([
        f.Row([f.Text("Iscrizione alla festa di fine anno!")]),
        f.Row(tfN),
        f.Row(tfC),
        f.Row(cm),
        f.Row([
            f.Dropdown(
                label="Classe",
                options=[
                    f.DropdownOption("1G"),
                    f.DropdownOption("2G"),
                    f.DropdownOption("3AI"),
                    f.DropdownOption("4AI"),
                    f.DropdownOption("5AI")
                ]
            )]),
        f.Divider(),
        f.Row([
            f.RadioGroup(
                content=f.Row(
                    [
                        f.Radio(
                            value="niente",
                            label="Nessuna attività"
                        ),
                        f.Radio(
                            value="sport",
                            label="Sport"
                        ),
                        f.Radio(
                            value="videogiochi",
                            label="Videogiochi"
                        ),
                        f.Radio(
                            value="RPG",
                            label="Giochi da tavolo"
                        ),
                    ]
                )
            )
        ]),
        f.Row([
            f.Checkbox(value=False, label="Xbox"),
            f.Checkbox(value=True, label="PS5"),
            f.Checkbox(value=False, label="Switch 3"),
            f.Checkbox(value=False, label="DS"),
            f.Checkbox(value=False, label="GameCube"),
        ]),
        f.Row(f.Button("Iscriviti!",on_click=check))
    ])

    page.title="Festa fine anno scolastico"
    page.theme_mode=f.ThemeMode.LIGHT
    page.add(form)

f.run(main)
