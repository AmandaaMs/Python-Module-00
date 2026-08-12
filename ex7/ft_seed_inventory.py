# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_count_harvest_iterative.py                      :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: amanda <amanda@student.42.fr>              +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/08/10 16:57:51 by amoura-d          #+#    #+#             #
#    Updated: 2026/08/11 22:14:13 by amanda           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:

    if unit == "packets":
        print(seed_type.capitalize(), "seeds:", quantity, "packets available")
    elif unit == "grams":
        print(seed_type.capitalize(), "seeds:", quantity, "grams total")
    elif unit == "area":
        print(seed_type.capitalize(), "seeds: covers",
              quantity, "square meters")
    else:
        print("Unknown unit type")
