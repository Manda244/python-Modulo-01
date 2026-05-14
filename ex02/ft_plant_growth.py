#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_plant_growth.py                                   :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: marasolo <marasolo@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/01 09:11:26 by marasolo            #+#    #+#            #
#   Updated: 2026/05/14 17:47:15 by marasolo           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")

    def grow(self) -> None:
        self.height = round(self.height + 0.8, 1)
        self.age += 1


if __name__ == "__main__":
    p = Plant("Rose", 25.0, 30)
    init_height = p.height
    print("=== Garden Plant Growth ===")
    p.show()
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        p.grow()
        p.show()
    print(f"Growth this week: {round(p.height - init_height, 1)}cm")
