# Python Lab

# Question 1: Noms de variables
prix_total = 150
est_valide = True
# 3valeur est un nom invalide car il commence par un chiffre.

print("Question 1:", prix_total, est_valide)


# Question 2: Division par zero
a = 10
b = 0

try:
    resultat = a / b
except ZeroDivisionError:
    print("Question 2: Division par zero impossible")


# Question 3: Listes mutables
liste = [1, 2, 3]
liste.append(4)

print("Question 3:", liste)


# Question 4: Boolean
valeur = bool("")
print("Question 4:", valeur)


# Question 5: Upper()
texte = "python"
nouveau_texte = texte.upper()

print("Question 5:", nouveau_texte)
print("Texte original:", texte)


# Question 6: Celsius vers Kelvin
C = 25
K = C + 273.15

print("Question 6:", K)


# Question 7: Append()
liste = [1, 2, 3]
liste.append(4)

print("Question 7:", liste)


# Question 8: Type Boolean
vrai_ou_faux = True

print("Question 8:", type(vrai_ou_faux))


# Question 9: Identifiant memoire
nombre = 123456
print("ID avant:", id(nombre))

nombre = 789012
print("ID apres:", id(nombre))


# Question 10: Conversion en chaine
resultat = str(1234)

print("Question 10:", resultat)
print("Type:", type(resultat))
