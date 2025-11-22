from article import Article

a1 = Article("A01", "Stylo", 2.5, 100)
a2 = Article("B02", "Cahier", 10, 50)
a3 = Article("C03", "Sac", 120, 10)

articles = (a1, a2, a3)

for a in articles:
    print(a)

total = sum(a.valeur_stock() for a in articles)
print(f"Valeur d’inventaire : {total:.2f} €")
