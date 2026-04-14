calorie_database = {
    # buah
    "apple": 52,
    "banana": 96,
    "orange": 47,
    "grape": 69,
    "mango": 60,
    "pineapple": 50,
    "watermelon": 30,

    # makanan utama
    "rice": 130,
    "noodles": 138,
    "pasta": 131,

    # fast food
    "burger": 295,
    "pizza": 266,
    "fried_chicken": 260,
    "hotdog": 290,
    "fries": 312,

    # roti & dessert
    "bread": 265,
    "cake": 257,
    #"donut": 452,

    # protein
    "egg": 155,
    "sausage": 301
}

food_alias = {

    # buah (COCO + tambahan)
    "apple": "apple",
    "banana": "banana",
    "orange": "orange",

    # generalisasi buah (kalau nanti pakai model lain)
    "grapes": "grape",
    "mango": "mango",
    "pineapple": "pineapple",
    "watermelon": "watermelon",

    # fast food
    "pizza": "pizza",
    "sandwich": "burger",
    "hamburger": "burger",
    "hot dog": "hotdog",

    # ayam & protein
    "chicken": "fried_chicken",
    "fried chicken": "fried_chicken",
    "sausage": "sausage",
    "egg": "egg",

    # karbohidrat
    "rice": "rice",
    "noodles": "noodles",
    "pasta": "pasta",

    # roti & dessert
    "bread": "bread",
    "toast": "bread",
    "bagel": "bread",

    "cake": "cake",
    #"donut": "donut",

    # tambahan umum
    "fries": "fries",
    "french fries": "fries"
}


def get_calorie(food_name):

    food_name = food_name.lower()

    # mapping alias
    food_name = food_alias.get(food_name, food_name)

    return calorie_database.get(food_name, 0)


def is_food(name):

    return name.lower() in food_alias