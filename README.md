# 📊 RDVF Export Converter

Application web Streamlit pour transformer les fichiers d'export de commandes au format RDVF.

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://share.streamlit.io)

## 🎯 Fonctionnalités

- **Upload de fichiers Excel** (.xls, .xlsx)
- **Réorganisation automatique des colonnes** selon le format cible (19 colonnes essentielles)
- **Duplication intelligente des lignes** pour les contacts de la deuxième personne
- **Auto-dimensionnement des colonnes** dans le fichier Excel de sortie
- **Interface professionnelle** simple et efficace
- **Téléchargement du fichier transformé** au format Excel

## 🌐 Version en ligne

L'application est déployée sur Streamlit Cloud et accessible publiquement.
Consultez [DEPLOYMENT.md](DEPLOYMENT.md) pour les instructions de déploiement.

## 📋 Logique de transformation

L'application effectue les transformations suivantes:

1. **Lecture du fichier source** avec toutes les colonnes d'origine
2. **Détection des commandes avec plusieurs personnes** (basée sur les champs "Gender 2", "First Name 2", etc.)
3. **Gestion des commandes dupliquées** (plusieurs produits pour la même commande)
4. **Création de lignes séparées** pour chaque personne tout en conservant les informations de commande

### Règles de duplication

- Si une commande a **une seule ligne** et des infos pour la personne 2 → **2 lignes** créées
- Si une commande a **plusieurs lignes** (produits différents) et des infos pour la personne 2 → Chaque ligne produit génère **2 lignes** (une par personne)
- Les informations communes (Order ID, Email, Product Name, etc.) sont préservées

## 🚀 Installation

1. Assurez-vous d'avoir Python 3.9+ installé
2. Installez les dépendances:

```bash
pip install -r requirements.txt
```

## ▶️ Utilisation

Lancez l'application avec:

```bash
streamlit run app.py
```

L'application s'ouvrira automatiquement dans votre navigateur à l'adresse `http://localhost:8501`

## 📁 Structure des fichiers

```
RDVF_Export_excel/
├── app.py                    # Application Streamlit principale
├── requirements.txt          # Dépendances Python
├── README.md                # Ce fichier
├── Orders-Export-type.xls   # Exemple de fichier source
└── Copie de AS_IFAS_RDVF... # Exemple de fichier cible
```

## 📊 Format des fichiers

### Fichier source (Orders-Export)
Contient 34 colonnes incluant les informations de 2 personnes:
- Informations de commande
- Personne 1: Gender, First Name, Last Name, Phone, etc.
- Personne 2: Gender 2, First Name 2, Last Name 2, Phone 2, etc.

### Fichier cible (AS_IFAS_RDVF)
Contient 32 colonnes avec une ligne par personne:
- Chaque personne a sa propre ligne
- Les colonnes de la personne 2 du fichier source sont principalement vides
- Colonne "Validation" ajoutée (vide, à remplir manuellement)

## 🛠️ Technologies utilisées

- **Streamlit**: Interface web interactive
- **Pandas**: Manipulation de données
- **OpenPyXL**: Lecture/écriture de fichiers Excel

## 📝 Notes

- Les colonnes "Validation", "Phone 2", "Current Job 2", etc. dans le fichier de sortie sont laissées vides
- Le format de date est préservé lors de la transformation
- Les liens vers les images et preuves de paiement sont conservés

## 🐛 Dépannage

Si vous rencontrez des erreurs:

1. Vérifiez que le fichier Excel est bien au format `.xls` ou `.xlsx`
2. Assurez-vous que les colonnes du fichier source correspondent au format attendu
3. Vérifiez que toutes les dépendances sont installées

## 📧 Support

Pour toute question ou problème, veuillez contacter l'équipe technique.
