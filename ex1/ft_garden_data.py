#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_garden_data.py                                    :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: marasolo <marasolo@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/01 08:42:08 by marasolo            #+#    #+#            #
#   Updated: 2026/05/16 09:55:36 by marasolo           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self._height = height
        self._age = age

    def show(self) -> None:
        print(f"{self.name}: {self._height}cm, {self._age} days old")


if __name__ == "__main__":
    p = Plant("Rose", 25, 30)
    p1 = Plant("Sunflower", 80, 45)
    p2 = Plant("Cactus", 15, 120)
    print("=== Garden Plant Registry ===")
    p.show()
    p1.show()
    p2.show()
