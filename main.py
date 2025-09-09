import pandas as pd

df = pd.read_csv("data.csv")

# Filtering = Keeping the rows that match a condition

# Filter any Pokemon with a Height above 2 meters
tall_pokemon = df[df["Height"] >= 2]

# Filter any Pokemon with a Weight above 2 meters
heavy_pokemon = df[df["Weight"] > 100]

# Filter all legendary Pokemon. Boolean value of True also equals 1
legendary_pokemon = df[df["Legendary"] == True]

# Filter any water type Pokemon
# If using AndOr operators. Enclose each condition in parentheses
water_pokemon = df[(df["Type1"] == "Water") |
                   (df["Type2"] == "Water")]

# Filter Pokemon that are type Fire and can fly
# If using AndOr operators. Enclose each condition in parentheses
ff_pokemon = df[(df["Type1"] == "Fire") &
                (df["Type2"] == "Flying")]

# Filter any Poison type Pokemon
poison_pokemon = df[(df["Type1"] == "Poison") |
                    (df["Type2"] == "Poison") ]

print(poison_pokemon)