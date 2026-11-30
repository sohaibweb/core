def ft_garden_intro(name: str, height: int, age: int) -> None:
    print(f"Plant: {name}")
    print(f"Height: {height}cm")
    print(f"Age: {age} days")


if __name__ == "__main__":
    name = "Rose"
    height = 25
    age = 30

    print("=== Welcome to My Garden ===")
    ft_garden_intro(name, height, age)
    print("=== End of Program ===")
