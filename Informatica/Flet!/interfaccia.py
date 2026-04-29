import flet as f, random
def main(page: f.Page):
    def cambiacolor(e):
        titolo.color=f.Colors.random()
        titolo.bgcolor=f.Colors.random()
    def cambiatheme(e):
        if page.theme_mode==f.ThemeMode.LIGHT:
            page.theme_mode=f.ThemeMode.DARK
        else: page.theme_mode=f.ThemeMode.LIGHT
    def hovered(e):
        if btnH.content=="Hoverami!":
            btnH.content="Mi fai il solletico XD"
            ask.label="Stai attento!"
        else:
            btnH.content="Hoverami!"
            ask.label="Scrivi un pensiero..."
    def thank(e):
        if ask.value=="": ask.label="Non hai inserito niente!"
        else: ask.label="Grazie del pensiero! :D"
    def resettext(e): ask.label="Scrivi un pensiero..."
    def changecolor(e):
        colori=["RED","ORANGE","YELLOW","GREEN","BLUE","PURPLE","GREY"]
        titolo.color=colori[int(rdb.value)-1]
    def selection(e):
        cifra=random.randint(1,3)
        if cifra==1: titolo.value=f"Interfaccia Flet {drop.value}.84"
        elif cifra==2: titolo.value=f"Interfaccia Flet 0.{drop.value}4"
        elif cifra==3: titolo.value=f"Interfaccia Flet 0.8{drop.value}"

    titolo=f.Text(
        value="Interfaccia Flet 0.84", size=50,
        color=f.Colors.BLACK, weight=f.FontWeight.BOLD)
    btnC=f.Button("Cambia colore",on_click=cambiacolor)
    btnT=f.Button("Cambia modalità",on_click=cambiatheme)
    btnH=f.Button("Hoverami!",on_hover=hovered)
    ask=f.TextField(
        label="Scrivi un pensiero...",hint_text="Ciao!",
        on_click=resettext,on_submit=thank)
    img=f.Image(
        src="https://pluspng.com/img-png/python-logo-png-python-logo-png-img-565-565-free-transparent-python-png-900x580.jpg",
        width=350, height=250)
    drop=f.Dropdown(
        label="Scegli un numero",
        width=200, height=225, on_select=selection,
        options=[
            f.DropdownOption("0"),
            f.DropdownOption("1"),
            f.DropdownOption("2"),
            f.DropdownOption("3"),
            f.DropdownOption("4"),
            f.DropdownOption("5"),
            f.DropdownOption("6"),
            f.DropdownOption("7"),
            f.DropdownOption("8"),
            f.DropdownOption("9")
        ])
    c1=f.Radio(value="1",label="Red",fill_color=f.Colors.RED)
    c2=f.Radio(value="2",label="Orange",fill_color=f.Colors.ORANGE)
    c3=f.Radio(value="3",label="Yellow",fill_color=f.Colors.YELLOW)
    c4=f.Radio(value="4",label="Green",fill_color=f.Colors.GREEN)
    c5=f.Radio(value="5",label="Blue",fill_color=f.Colors.BLUE)
    c6=f.Radio(value="6",label="Purple",fill_color=f.Colors.PURPLE)
    c7=f.Radio(value="7",label="Gray",fill_color=f.Colors.GREY)
    rdb=f.RadioGroup(content=f.Column([c1,c2,c3,c4,c5,c6,c7]),on_change=changecolor)
    
    layout=f.Column([
        f.Row([titolo,ask]),
        f.Row([btnC,btnT,btnH]),
        f.Divider(),
        f.Row([img,rdb]),
        f.Row([drop])
    ])
    page.title="Interfaccia!"
    page.add(layout)
f.run(main)
#https://flet-controls-gallery.fly.dev/
#pneumonoultramicroscopicsilicovolcanoconiosis
"""evento=azione fatta dall'utente (click,hover,focus...)
CPU va solo allo scattare dell'evento"""