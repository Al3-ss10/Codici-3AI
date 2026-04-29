import flet as f, requests as rq, json as js

def main(page:f.Page):
    def conv(e):
        monete=js.loads(sito.text)
        if opt.value=="USD":
            see.label=f"1€ = {monete["rates"][m1.value]} $🇺🇸"
        elif opt.value=="CAD":
            see.label=f"1€ = {monete["rates"][m2.value]} $🇨🇦"
        elif opt.value=="JPY":
            see.label=f"1€ = {monete["rates"][m3.value]} ¥🇯🇵"
        elif opt.value=="GBP":
            see.label=f"1€ = {monete["rates"][m4.value]} £🇬🇧"
        elif opt.value=="CNY":
            see.label=f"1€ = {monete["rates"][m5.value]} ¥🇨🇳"
        
    m1=f.Radio(value="USD",label="Dollari US")
    m2=f.Radio(value="CAD",label="Dollari CAD")
    m3=f.Radio(value="JPY",label="Yen")
    m4=f.Radio(value="GBP",label="Sterline")
    m5=f.Radio(value="CNY",label="Yuan")
    opt=f.RadioGroup(
        content=f.Row([m1,m2,m3,m4,m5]),on_change=conv)
    see=f.TextField(hint_text="Qui vedrai la conversione",read_only=True)

    layout=f.Column([
        f.Row(see), f.Row(opt)
    ])
    page.add(layout)

sito=rq.get(f"https://open.er-api.com/v6/latest/eur")
if sito.status_code != 200:
    print("Sito non trovato! :(")
else: f.run(main)
#https://open.er-api.com/v6/latest/jpy