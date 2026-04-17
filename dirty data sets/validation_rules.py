def assign_battery(engine_cc, fuel_type, vehicle_type):
    if engine_cc <= 1300:
        battery = "N40"
        ah = 40
        cca = 350
    elif engine_cc <= 1800:
        battery = "N50"
        ah = 50
        cca = 450
    elif engine_cc <= 2500:
        battery = "N70"
        ah = 70
        cca = 600
    else:
        battery = "N100"
        ah = 100
        cca = 850

    # Diesel adjustment
    if fuel_type.lower() == "diesel":
        cca = int(cca * 1.2)

    return battery, ah, cca