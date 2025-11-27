cookbook = {
    "sandwich": {
        "ingredients": ["ham", "bread", "cheese", "tomatoes"],
        "meal": "lunch",
        "prep_time": 10
    },
    "cake": {
        "ingredients": ["flout", "sugar", "eggs"],
        "meal": "dessert",
        "prep_time": 60
    },
    "salad": {
        "ingredients": ["avocado", "arugula", "tomatoes", "spinach"],
        "meal": "lunch",
        "prep_time": 15
    }
}


def ft_displaybook(books=cookbook):
    if not isinstance(books, dict):
        return
    for foodname, foodinfo in books.items():
        print(f"{foodname}")


def ft_fooddetail(food):
    try:
        print(f"\nRecipe for {food}:")
        print(f"Ingredients list: {cookbook[food]["ingredients"]}")
        print(f"To be eaten for {cookbook[food]["meal"]}")
        print(f"Taken {cookbook[food]["prep_time"]} minutes of cooking\n")
    except KeyError:
        print(f"{food} does not exist")
        return


def ft_delfood(food):
    try:
        del cookbook[food]
    except KeyError:
        print(f"{food} does not exist")


def ft_addfood(food):
    if food not in cookbook:
        cookbook[food] = {
            "ingredients": [],
            "meal": "",
            "prep_time": ""}
    print("Enter ingredients:")
    prev_empty = False
    while True:
        s = input()
        if s == "":
            if prev_empty:
                break
            prev_empty = True
        else:
            cookbook[food]["ingredients"].append(s)
            prev_empty = False
    print("Enter meal type:")
    cookbook[food]["meal"] = input()
    print("Enter a preparation time:")
    while True:
        try:
            prep_time = int(input())
            cookbook[food]["prep_time"] = prep_time
            break
        except ValueError:
            print(f"Please enter correct preparation time")


def ft_behaviour(a):
    if a == 1 or a == 2:
        print("Enter a name")
        foodname = input()
        if a == 1:
            ft_addfood(foodname)
        else:
            ft_delfood(foodname)
    elif a == 3:
        print("Please enter a recipe name to get its details")
        foodname = input()
        ft_fooddetail(foodname)
    else:
        ft_displaybook()


def main():
    print("Welcome to the Python Cookbook !")
    while True:
        try:
            print("List of available options:")
            print(f"1: Add a recipe\n2: Delete a recipe")
            print(f"3: Print a recipe\n4: Print the cookbook\n5: Quit")
            while True:
                print("\nPlease select an option:")
                try:
                    a = int(input())
                except ValueError:
                    print("\nSorry, this option does not exist")
                    break
                if a < 1 or a > 5:
                    print("\nSorry, this option does not exist")
                elif a == 5:
                    print("\nCookbook closed. Goodbye !")
                    return
                else:
                    ft_behaviour(a)
        except AssertionError:
            return


if __name__ == "__main__":
    main()
