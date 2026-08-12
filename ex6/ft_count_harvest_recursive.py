# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_count_harvest_recursive.py                      :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: amanda <amanda@student.42.fr>              +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/08/10 16:57:51 by amoura-d          #+#    #+#             #
#    Updated: 2026/08/11 22:14:13 by amanda           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #


def ft_count_harvest_recursive():
    day = int(input("Days until harvest: "))

    def helper(day_i, day_f):
        if day_i > day_f:
            print("Harvest time!")
        else:
            print("Day", day_i)
            helper(day_i + 1, day_f)
    helper(1, day)
