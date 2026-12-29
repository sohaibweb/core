import random


def main() -> None:
    players = ["Alice", "bob", "Charlie", "dylan", "Emma",
               "Gregory", "john", "kevin", "Liam"]

    my_list = [item.capitalize() for item in players]
    new_list = [item for item in players if item[0].isupper()]
    my_dict = {item: random.randint(1, 1000) for item in my_list}
    average = round(sum(my_dict.values()) / len(my_dict), 2)
    new_dict = {key: value for key, value in my_dict.items()
                if value > average}

    print(f"Initial list of players: {players}")
    print(f"New list with all names capitalized: {my_list}")
    print(f"New list of capitalized names only: {new_list}\n")
    print(f"Score dict: {my_dict}")
    print(f"Score average is {average}")
    print(f"High scores: {new_dict}")


if __name__ == "__main__":
    main()
