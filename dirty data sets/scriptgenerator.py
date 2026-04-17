import pandas as pd

vehicles = [
    {"make":"Toyota","model":"Corolla Axio","year":2012,"engine_cc":1500,"fuel":"Petrol"},
    {"make":"Toyota","model":"RAV4","year":2015,"engine_cc":2000,"fuel":"Petrol"},
    {"make":"Subaru","model":"Forester","year":2014,"engine_cc":2000,"fuel":"Petrol"},
    {"make":"Toyota","model":"Prado","year":2015,"engine_cc":2800,"fuel":"Diesel"},
]

def assign_battery(engine_cc, fuel):
    if engine_cc <= 1300:
        return "N40",40,350
    elif engine_cc <= 1800:
        return "N50",50,450
    elif engine_cc <= 2500:
        return "N70",70,600
    else:
        return "N100",100,850

def adjust_for_diesel(cca, fuel):
    if fuel == "Diesel":
        return int(cca * 1.2)
    return cca

rows = []

for v in vehicles:
    battery, ah, cca = assign_battery(v["engine_cc"], v["fuel"])
    cca = adjust_for_diesel(cca, v["fuel"])

    rows.append({
        **v,
        "battery": battery,
        "ah": ah,
        "cca": cca
    })

df = pd.DataFrame(rows)
df.to_csv("battery_dataset.csv", index=False)

print("Dataset generated!")