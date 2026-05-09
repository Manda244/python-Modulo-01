#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_garden_data.py                                    :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: marasolo <marasolo@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/01 08:42:08 by marasolo            #+#    #+#            #
#   Updated: 2026/05/09 11:15:30 by marasolo           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

class plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")


p = plant("Rose", 25, 30)
p1 = plant("Sunflower", 80, 45)
p2 = plant("Cactus", 15, 120)
print("=== Garden Plant Registry ===")
p.show()
p1.show()
p2.show()
