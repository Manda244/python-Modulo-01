#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_garden_intro.py                                   :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: marasolo <marasolo@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/21 22:44:56 by marasolo            #+#    #+#            #
#   Updated: 2026/05/18 20:16:37 by marasolo           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def ft_garden_intro() -> None:
    print("=== Welcome to My Garden ===")
    name = "Rose"
    height = 25
    age = 30
    print(f"Plant: {name}")
    print(f"Height: {height}cm")
    print(f"Age: {age} days")
    print()
    print("=== End of Program ===")


if __name__ == "__main__":
    ft_garden_intro()
