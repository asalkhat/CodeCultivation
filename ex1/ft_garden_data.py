class Plant:
    def show(display):
        print(f"{display.name}:  {display.height}cm, {display.age} days old")


rose = Plant()
sunflower = Plant()
cactus = Plant()

rose.name = "Rose"
rose.height = 25
rose.age = 30

sunflower.name = "Sunflower"
sunflower.height = 80
sunflower.age = 45

cactus.name = "Cactus"
cactus.height = 15
cactus.age = 120

print("=== Garden Plant Regeistry ===")
rose.show()
sunflower.show()
cactus.show()
