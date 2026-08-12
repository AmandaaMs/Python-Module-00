# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_harvest_total.py                                :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: amanda <amanda@student.42.fr>              +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/08/10 16:57:51 by amoura-d          #+#    #+#             #
#    Updated: 2026/08/11 22:14:13 by amanda           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

def ft_harvest_total():
    day1 = int(input("Day 1 harvest: "))
    day2 = int(input("Day 2 harvest: "))
    day3 = int(input("Day 3 harvest: "))
    harvest = day1 + day2 + day3
    print("Total harvest:", harvest)
