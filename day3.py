foods = ["pho", "pizza", "sushi", "pasta", "burgers"]
print(f"I have {len(foods)} foods")

number = 1

for food in foods:
    print(f"{number}. {food}")
    number += 1

new_food = input("Name any food: ")
foods.append(new_food)

number = 1

for food in foods:
    print(f"{number}. {food}")
    number += 1