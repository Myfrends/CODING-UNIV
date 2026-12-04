
nilai_uts = {
    "Mady": 8,
    "Roger": 5,
    "Paul": 5,
    "Lucy": 7
}

nilai_susulan = {
    "ken": 8,
    "andrea": 7,
    "smith": 6
}


nilai_uts.update(nilai_susulan)


nilai_uts["Roger"] = 8
nilai_uts["Paul"] = 8
nilai_uts["smith"] = 8


for nama, nilai in nilai_uts.items():
    if nilai >= 8:
        print(nama, "=", nilai)
