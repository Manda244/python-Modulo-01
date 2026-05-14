#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_garden_security.py                                :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: marasolo <marasolo@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/09 13:10:48 by marasolo            #+#    #+#            #
#   Updated: 2026/05/14 19:37:00 by marasolo           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = 0.0
        self.age = 0

        if (height >= 0):
            self.height = height
        elif (height < 0):
            print(f"{self.name}: Error, height can't be negative")

        if (age >= 0):
            self.age = age
        elif (age < 0):
            print(f"{self.name}:  Error, age can't be negative")

        print(f"Plant created: {self.show()}")

    def set_height(self, height: float) -> None:
        if (height >= 0):
            self.height = height
            print(f"Height updated: {round(self.height)}cm")
        elif (height < 0):
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")

    def set_age(self, age: int) -> None:
        if (age >= 0):
            self.age = age
            print(f"Age updated: {self.age} days")
        elif (age < 0):
            print(f"{self.name}:  Error, age can't be negative")
            print("Age update rejected")

    def get_height(self) -> float:
        return self.height

    def get_age(self) -> int:
        return self.age

    def show(self) -> str:
        return f"{self.name}: {self.height}cm, {self.age} days old"


if __name__ == "__main__":
    print("=== Garden Security System ===")

    rose = Plant("Rose", 15.0, 10)
    print()
    rose.set_height(25.0)
    rose.set_age(30)
    print()
    rose.set_height(-5)
    rose.set_age(-3)
    print()
    print(f"Current state: {rose.show()}")
