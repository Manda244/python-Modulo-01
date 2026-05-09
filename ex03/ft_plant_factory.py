#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_plant_factory.py                                  :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: marasolo <marasolo@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/06 07:02:59 by marasolo            #+#    #+#            #
#   Updated: 2026/05/09 11:18:33 by marasolo           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

class plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age
    
    def show(self) -> None:
        print(f"Created: {self.name}: {self.height}cm, {self.age} days old")
        
print("=== Plant Factory Output ===")
