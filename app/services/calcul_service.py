class CalculService:

    @staticmethod
    def total_ligne(ligne):
        total_ht = ligne.quantite * ligne.prix_unitaire
        montant_tva = total_ht * (ligne.tva / 100)
        total_ttc = total_ht + montant_tva

        return {
            "ht": total_ht,
            "tva": montant_tva,
            "ttc": total_ttc
        }

    @staticmethod
    def total_document(lignes):
        total_ht = 0
        total_tva = 0

        for ligne in lignes:
            calc = CalculService.total_ligne(ligne)
            total_ht += calc["ht"]
            total_tva += calc["tva"]

        return {
            "total_ht": total_ht,
            "total_tva": total_tva,
            "total_ttc": total_ht + total_tva
        }
