# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_water_reminder.py                               :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: amanda <amanda@student.42.fr>              +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/08/10 16:57:51 by amoura-d          #+#    #+#             #
#    Updated: 2026/08/11 22:14:13 by amanda           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

def ft_water_reminder():
    days = int(input("Days since last watering: "))
    if days > 2:
        print("Water the plants!")
    else:
        print("Plants are fine")
