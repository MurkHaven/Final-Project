"""
Code for D&D City and Location generation
Author: Joshua Stoneking
Date: 12/4/2026
"""
import random

First = ["Terra", "Humus", "Tellus", "Mundus", "Campus", "Glaria", "Solum", "Ager", "Cespus", "Saeculum", "Caespus", "Pavimentum", "Ignis", "Incendium", "Focus", "Volcanus", "Ardor", "Aestus", "Fulmen", "Abitere", "Igniculus", "Absedere", "Volcanus", "Ambustio", "Aqua", "Liquor", "Unda", "Inrigo", "Adrigo", "Ardus", "Nymphe", "irrigo", "Madefacio", "Aer", "Aether", "Anima", "Caelus", "Aura", "Caelum", "Melos", "Voltus", "Ventus", "Melum"]
Second = ["echo", "solace", "reverie", "horizon", "paradise", "harmony", "clarity", "gate", "whisper", "swallow", "nebula", "light", "malady", "cadaver", "vertex", "lake", "briar", "aurora", "vesper", "clover", "fable", "sterling", "fern", "divide", "margin", "flat", "ripple", "inky", "sonder", "barley", "terrace", "tile", "verdant", "shiver", "fir", "mist", "dew", "sangria", "vale", "centuria", "rock", "onyx", "saffron", "blacken", "violet"]

sizes = [100, 500, 1000, 5000, 10000, 50000, 100000, 500000, 1000000, 5000000]
religions = ["Christianity", "Islam", "Buddhism", "Hinduism", "Judaism", "Sikhism", "Shinto", "Folk", "Shinto", "Taosim", "Yoruba", "Voodoo", "Ahmadiyya", "Spiritism", "Mu-ism", "Ayyavazhi", "Confucianism", "Jainism", "Gnosticism", "None"]

biomes = {
    "Tropical Rainforest": "Dense, lush forest with high rainfall and biodiversity.",
    "Desert": "Arid landscape with extreme temperature swings and sparse vegetation.",
    "Grassland": "Open plains dominated by grasses with few trees.",
    "Temperate Forest": "Mixed deciduous and coniferous trees with four distinct seasons.",
    "Tundra": "Treeless, frozen terrain with permafrost and short growing seasons.",
    "Wetland": "Water-saturated land with unique aquatic and semi-aquatic plant life.",
    "Savanna": "Tropical grassland with scattered trees and seasonal rainfall.",
    "Taiga": "Boreal forest of coniferous trees in cold, subarctic climates."
}

def generate_name():
    """Generate a random place name by combining a prefix from First and a suffix from Second."""
    return random.choice(First) + random.choice(Second)

def generate_city():
    """Generate and print a random city with a name, population, and dominant religion."""
    name = generate_name()
    size = random.choice(sizes)
    religion = random.choice(religions)
    print(f"City: {name}")
    print(f"Population: {size:,}")
    print(f"Religion: {religion}")

def generate_location():
    """Generate and print a random location with a name, biome, and biome description."""
    name = generate_name()
    biome = random.choice(list(biomes.keys()))
    print(f"Location: {name}")
    print(f"Biome: {biome}")
    print(f"Description: {biomes[biome]}")

def main():
    """Display the menu and prompt the user to generate a city or location. Loops until valid input."""
    while True:
        print("\n1. Generate a City")
        print("2. Generate a Location")
        choice = input("Enter your choice (1 or 2): ")

        if choice == "1":
            generate_city()
        elif choice == "2":
            generate_location()
        else:
            print("Please choose either 1 or 2. The input given is not an option.")

if __name__ == "__main__":
    main()   