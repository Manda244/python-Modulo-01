#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_plant_growth.py                                   :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: marasolo <marasolo@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/01 09:11:26 by marasolo            #+#    #+#            #
#   Updated: 2026/05/16 10:14:29 by marasolo           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height = height
        self._age = age

    def show(self) -> None:
        print(f"{self.name}: {self._height}cm, {self._age} days old")

    def grow(self) -> None:
        self._height = round(self._height + 0.8, 1)

    def age(self) -> None:
        self._age += 1


if __name__ == "__main__":
    p = Plant("Rose", 25.0, 30)
    init_height = p._height
    print("=== Garden Plant Growth ===")
    p.show()
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        p.grow()
        p.age()
        p.show()
    print(f"Growth this week: {round(p._height - init_height, 1)}cm")
