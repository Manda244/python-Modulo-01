#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_garden_analytics.py                               :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: marasolo <marasolo@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/13 15:40:29 by marasolo            #+#    #+#            #
#   Updated: 2026/05/14 19:30:06 by marasolo           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

class Plant:
    class Stat:
        def __init__(self) -> None:
            self.grow_count = 0
            self.age_count = 0
            self.show_count = 0

        def re_grow(self) -> None:
            self.grow_count += 1

        def re_age(self) -> None:
            self.age_count += 1

        def re_show(self) -> None:
            self.show_count += 1

        def display(self) -> None:
            print(f"Stats: {self.grow_count} grow, "
                  f"{self.age_count} age, {self.show_count} show")

    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age
        self.stat = Plant.Stat()

    @staticmethod
    def is_older_than_a_year(days: int) -> bool:
        return days > 365

    @classmethod
    def Created_Anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)

    def grow(self) -> None:
        self.height = round(self.height + 1.0, 1)
        self.stat.re_grow()

    def age_plant(self) -> None:
        self.age += 1
        self.stat.re_age()

    def show(self) -> None:
        self.stat.re_show()
        print(f"{self.name}: {self.height}cm, {self.age} days old")

    def display_stat(self) -> None:
        self.stat.display()

    def get_stats(self) -> "Stat":
        return self.stat


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.blooming = False

    def bloom(self) -> None:
        self.blooming = True

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")

        if self.blooming:
            print(f" {self.name} is blooming beautifully!")
        else:
            print(f" {self.name} has not bloomed yet")

    def grow(self) -> None:
        self.height += 8.0
        self.get_stats().re_grow()


class Tree(Plant):
    class Tree_shade(Plant.Stat):
        def __init__(self) -> None:
            super().__init__()
            self.shade_count = 0

        def re_shade(self) -> None:
            self.shade_count += 1

        def display(self) -> None:
            super().display()
            print(f" {self.shade_count} shade")

    def __init__(self, name: str, height: float,
                 age: int, diameter: float) -> None:
        super().__init__(name, height, age)
        self.diameter = diameter
        self.tree_stat = Tree.Tree_shade()

    def produce_shade(self) -> None:
        self.tree_stat.re_shade()
        print(f"Tree {self.name} now produces a shade of "
              f"{self.height}cm long and {self.diameter}cm wide.")

    def show(self) -> None:
        super().show()
        self.tree_stat.re_show()
        print(f" Trunk diameter: {self.diameter}")

    def display_stat(self) -> None:
        self.tree_stat.display()


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int,
                 color: str, seed_count: int = 0) -> None:
        super().__init__(name, height, age, color)
        self.seed_count = seed_count

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self.seed_count}")

    def grow(self) -> None:
        self.height += 30.0
        self.get_stats().re_grow()

    def age_plant(self) -> None:
        self.age += 20
        self.get_stats().re_age()

    def set_seeds(self, count: int) -> None:
        self.seed_count = count


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.is_older_than_a_year(30)}")
    print(f"Is 400 days more than a year? -> "
          f"{Plant.is_older_than_a_year(400)}")

    print("\n")

    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    print(f"[statistics for {rose.name}]")
    rose.display_stat()
    print("[asking the rose to grow and bloom]")
    rose.grow()
    rose.bloom()
    rose.show()
    print(f"[statistics for {rose.name}]")
    rose.display_stat()

    print("\n")

    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print(f"[statistics for {oak.name}]")
    oak.display_stat()
    print(f"[asking the {oak.name} to produce shade]")
    oak.produce_shade()
    print(f"[statistics for {oak.name}]")
    oak.display_stat()

    print("\n")

    print("=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow")
    sunflower.show()
    print(f"[statistics for {sunflower.name}]")
    sunflower.display_stat()
    print(f"[make {sunflower.name} grow, age and bloom]")
    sunflower.grow()
    sunflower.age_plant()
    sunflower.bloom()
    sunflower.set_seeds(42)
    sunflower.show()
    print(f"[statistics for {sunflower.name}]")
    sunflower.display_stat()

    print("\n")

    print("=== Anonymous")
    anon = Plant.Created_Anonymous()
    anon.show()
    print("[statistics for Unknown plant")
    anon.display_stat()
