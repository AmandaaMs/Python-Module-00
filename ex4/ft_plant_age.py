# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_plant_age.py                                    :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: amanda <amanda@student.42.fr>              +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/08/10 16:57:51 by amoura-d          #+#    #+#             #
#    Updated: 2026/08/11 22:14:13 by amanda           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

def ft_plant_age():
    days = int(input("Enter plant age in days: "))
    if days > 60:
        print("Plant is ready to harvest!")
    else:
        print("Plant needs more time to grow.")
