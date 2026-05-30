is_sick = False

koalas = ["Blinky", "Mochi", "Waffles", "Coco", "Pebbles"]

# Add food for each koala one at a time
for koala in koalas:

    if is_sick:
        food = 1.5
    else:
        food = 4

    # Waffles always makes a mess with the leaves
    if koala == "Waffles":
        food = 2

    print("Serve " + food + " kilograms tooday!")
