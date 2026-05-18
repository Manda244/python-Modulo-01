#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_plant_factory.py                                  :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: marasolo <marasolo@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/06 07:02:59 by marasolo            #+#    #+#            #
#   Updated: 2026/05/18 20:52:16 by marasolo           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age_ = age

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age_} days old")

    def grow(self) -> None:
        self.height = round(self.height + 1.0, 1)
    
    def age(self) -> None:
        self.age_ += 1


if __name__ == "__main__":
    plants = [
        Plant("Rose", 25.0, 30),
        Plant("Oak", 200.0, 365),
        Plant("Cactus", 5.0, 90),
        Plant("Sunflower", 80.0, 45),
        Plant("Fern", 15.0, 120),
    ]
    print("=== Plant Factory Output ===")

    for p in plants:
        print("Created: ", end="")
        p.show()
