#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_plant_factory.py                                  :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: marasolo <marasolo@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/06 07:02:59 by marasolo            #+#    #+#            #
#   Updated: 2026/05/09 12:51:14 by marasolo           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

class plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age
    
    def show(self) -> None:
        print(f"Created: {self.name}: {self.height}cm, {self.age} days old")

    def grow(self) -> None:
        self.height = round(self.height + 1.0, 1)

plants = [
    plant("Rose", 25.0, 30),
    plant("Oak", 200.0, 365),
    plant("Cactus", 5.0, 90),
    plant("Sunflower", 80.0, 45),
    plant("Fern", 15.0, 120),
]
print("=== Plant Factory Output ===")

for p in plants:
    p.show()
