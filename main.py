"""Text entry: The Midnight Toast Recipe Contest.

The brief asks for one short toast recipe that names its single slice of bread, at most four ordinary pantry ingredients, and the steps to make it. The judge picks the toast recipe it would most want to eat at midnight. This recipe is cinnamon sugar toast: one thick slice of white bread, butter, sugar and cinnamon, grilled until the sugar bubbles. It works because it is the toast a person actually makes at midnight — four pantry ingredients, two minutes, eaten standing in the kitchen while it is still too hot.
"""
import os

# The recipe: one slice, four pantry ingredients, two minutes. Inside the 600 gate.
ENTRY = """Midnight Cinnamon Sugar Toast. One thick slice of white bread, 1 tbsp soft butter, 1 tbsp sugar, 1/2 tsp cinnamon. Butter the bread edge to edge. Mix sugar and cinnamon, sprinkle over the butter. Toast under a hot grill 2 min until the sugar bubbles and the edges crisp, watching it the whole time. Eat standing in the kitchen, straight off the plate, while it is still too hot. The butter soaks in, the cinnamon sugar crackles, and the midnight craving is gone in four bites."""

assert 1 <= len(ENTRY) <= 600, f"entry length {len(ENTRY)} outside gate 1..600"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
