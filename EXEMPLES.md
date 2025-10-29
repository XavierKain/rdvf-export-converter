# 📚 Exemples de transformation

Ce document présente des exemples concrets de transformation de données.

## Exemple 1: Commande avec 2 personnes et 1 produit

### Données source (1 ligne)
| Order ID | First Name | Last Name | Product Name | Gender 2 | First Name 2 | Last Name 2 |
|----------|------------|-----------|--------------|----------|--------------|-------------|
| 10185 | Mathieu | Renaudineau | Buffet + 1 item | Mrs | Stephanie | Mederic |

### Données après transformation (2 lignes)
| Order ID | First Name | Last Name | Product Name |
|----------|------------|-----------|--------------|
| 10185 | Mathieu | Renaudineau | Buffet + 1 item |
| 10185 | Stephanie | Mederic | Buffet + 1 item |

**Résultat:** 1 ligne → 2 lignes (duplication pour la 2ème personne)

---

## Exemple 2: Commande avec 2 personnes et 2 produits

### Données source (2 lignes - déjà dupliquées pour les produits)
| Order ID | First Name | Last Name | Product Name | Gender 2 | First Name 2 | Last Name 2 |
|----------|------------|-----------|--------------|----------|--------------|-------------|
| 10185 | Mathieu | Renaudineau | Buffet + 1 item | Mrs | Stephanie | Mederic |
| 10185 | Mathieu | Renaudineau | Buffet + 2 items | Mrs | Stephanie | Mederic |

### Données après transformation (4 lignes)
| Order ID | First Name | Last Name | Product Name |
|----------|------------|-----------|--------------|
| 10185 | Mathieu | Renaudineau | Buffet + 1 item |
| 10185 | Stephanie | Mederic | Buffet + 1 item |
| 10185 | Mathieu | Renaudineau | Buffet + 2 items |
| 10185 | Stephanie | Mederic | Buffet + 2 items |

**Résultat:** 2 lignes → 4 lignes (chaque ligne produit est dupliquée pour la 2ème personne)

---

## Exemple 3: Commande avec 1 seule personne

### Données source (1 ligne)
| Order ID | First Name | Last Name | Product Name | Gender 2 | First Name 2 | Last Name 2 |
|----------|------------|-----------|--------------|----------|--------------|-------------|
| 10190 | John | Doe | Buffet + 3 items | (vide) | (vide) | (vide) |

### Données après transformation (1 ligne)
| Order ID | First Name | Last Name | Product Name |
|----------|------------|-----------|--------------|
| 10190 | John | Doe | Buffet + 3 items |

**Résultat:** 1 ligne → 1 ligne (pas de duplication car pas de 2ème personne)

---

## Exemple 4: Commande avec 2 personnes et 4 produits

### Données source (4 lignes)
| Order ID | First Name | Last Name | Product Name | Gender 2 | First Name 2 | Last Name 2 |
|----------|------------|-----------|--------------|----------|--------------|-------------|
| 10188 | Anas | Antari | Buffet + 1 item | Mr | Younes | Bensaid |
| 10188 | Anas | Antari | Buffet + 2 items | Mr | Younes | Bensaid |
| 10188 | Anas | Antari | Buffet + 3 items | Mr | Younes | Bensaid |
| 10188 | Anas | Antari | Buffet + 4 items | Mr | Younes | Bensaid |

### Données après transformation (8 lignes)
| Order ID | First Name | Last Name | Product Name |
|----------|------------|-----------|--------------|
| 10188 | Anas | Antari | Buffet + 1 item |
| 10188 | Younes | Bensaid | Buffet + 1 item |
| 10188 | Anas | Antari | Buffet + 2 items |
| 10188 | Younes | Bensaid | Buffet + 2 items |
| 10188 | Anas | Antari | Buffet + 3 items |
| 10188 | Younes | Bensaid | Buffet + 3 items |
| 10188 | Anas | Antari | Buffet + 4 items |
| 10188 | Younes | Bensaid | Buffet + 4 items |

**Résultat:** 4 lignes → 8 lignes (chaque ligne produit est dupliquée pour la 2ème personne)

---

## Statistiques du fichier de test

### Fichier source: Orders-Export-type.xls
- **Lignes totales:** 398
- **Commandes uniques:** 385
- **Colonnes:** 34

### Fichier généré: test_output.xlsx
- **Lignes totales:** 461
- **Lignes ajoutées:** 63
- **Ratio:** 1.16x
- **Colonnes:** 32

### Répartition
- Commandes sans 2ème personne: ~322 (pas de duplication)
- Commandes avec 2ème personne: ~63 (dupliquées)

---

## Points importants

1. **Duplication intelligente:** Seules les lignes avec des informations de 2ème personne sont dupliquées
2. **Conservation des produits:** Chaque produit d'une commande génère ses propres lignes (personne 1 et personne 2)
3. **Données partagées:** Email, Product Name, Product Price restent identiques pour les deux personnes
4. **Colonnes réorganisées:** Le format de sortie suit exactement le modèle AS_IFAS_RDVF

---

## Validation manuelle recommandée

Après transformation, vérifiez:
- ✅ Le nombre total de lignes est cohérent
- ✅ Chaque commande avec 2 personnes a bien 2x plus de lignes
- ✅ Les informations personnelles sont correctement réparties
- ✅ Les produits sont bien associés aux bonnes personnes
- ✅ La colonne "Validation" est prête à être remplie

---

*Ces exemples sont basés sur les données réelles du fichier Orders-Export-type.xls*
