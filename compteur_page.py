class CompteurPage:
    # attribut de classe : partagé par toutes les pages
    total_visites = 0

    def __init__(self, url: str):
        # self.url = attribut d'instance (propre à chaque objet)
        self.url = url

        # À chaque fois qu'on crée un nouvel objet : on incrémente
        CompteurPage.total_visites += 1

    def afficher_stats(self) -> str:
        return f"Page {self.url} — visites globales : {CompteurPage.total_visites}"