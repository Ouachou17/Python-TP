villes = ( ("Casablanca", 33.5731, -7.5898),
           ("Rabat",      34.0209, -6.8416),
           ("Marrakech",  31.6295, -7.9811),
           ("Fès",        34.0331, -5.0003),
        )

print(villes[1][0])

nom,lat,lon = villes[2]

print(nom,lat,lon)

# villes[1][1] = 0
# TypeError: 'tuple' object does not support item assignment

new = [elem[0] for elem in villes  if elem[1] > 32]

print(new)