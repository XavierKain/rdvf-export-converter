# 📖 Guide d'utilisation - RDVF Export Converter

## 🎯 Objectif

Cette application permet de transformer automatiquement vos fichiers d'export de commandes pour les adapter au format RDVF requis, en dupliquant intelligemment les lignes pour chaque personne.

---

## 🚀 Démarrage rapide

### 1️⃣ Première utilisation

```bash
# Ouvrir un terminal dans le dossier du projet
cd /Users/xavier/VSCode3/RDVF_Export_excel

# Lancer l'application
./run.sh
```

Ou manuellement:

```bash
# Activer l'environnement virtuel
source .venv/bin/activate

# Lancer Streamlit
streamlit run app.py
```

### 2️⃣ Accéder à l'application

L'application s'ouvrira automatiquement dans votre navigateur à l'adresse:
```
http://localhost:8501
```

---

## 📝 Utilisation de l'application

### Étape 1: Upload du fichier
1. Cliquez sur **"Browse files"** ou glissez-déposez votre fichier
2. Sélectionnez votre fichier d'export de commandes (.xls ou .xlsx)
3. Attendez la confirmation de chargement ✅

### Étape 2: Vérification
- Consultez les **statistiques** affichées:
  - Nombre de lignes
  - Nombre de colonnes
  - Nombre de commandes uniques
- Déroulez l'aperçu pour voir vos données source

### Étape 3: Transformation
1. Cliquez sur le bouton **"🔄 Transformer les données"**
2. Attendez la confirmation ✨
3. Vérifiez les statistiques de transformation:
   - Lignes avant/après
   - Nombre de lignes ajoutées

### Étape 4: Téléchargement
1. Consultez l'aperçu des données transformées
2. Cliquez sur **"📥 Télécharger le fichier transformé"**
3. Le fichier sera téléchargé avec un nom contenant la date du jour

---

## 🔄 Logique de transformation

### Cas 1: Commande simple avec 2 personnes
**Avant** (1 ligne):
```
Order ID: 12345 | Mathieu Renaudineau | Buffet + 1 item | Stephanie Mederic (Person 2)
```

**Après** (2 lignes):
```
Order ID: 12345 | Mathieu Renaudineau | Buffet + 1 item |
Order ID: 12345 | Stephanie Mederic   | Buffet + 1 item |
```

### Cas 2: Commande avec plusieurs produits et 2 personnes
**Avant** (2 lignes):
```
Order ID: 12345 | Mathieu Renaudineau | Buffet + 1 item | Stephanie Mederic (Person 2)
Order ID: 12345 | Mathieu Renaudineau | Buffet + 2 items | Stephanie Mederic (Person 2)
```

**Après** (4 lignes):
```
Order ID: 12345 | Mathieu Renaudineau | Buffet + 1 item |
Order ID: 12345 | Stephanie Mederic   | Buffet + 1 item |
Order ID: 12345 | Mathieu Renaudineau | Buffet + 2 items |
Order ID: 12345 | Stephanie Mederic   | Buffet + 2 items |
```

### Cas 3: Commande simple sans 2ème personne
**Avant** (1 ligne):
```
Order ID: 12346 | John Doe | Buffet + 3 items | (pas de Person 2)
```

**Après** (1 ligne):
```
Order ID: 12346 | John Doe | Buffet + 3 items |
```

---

## 📊 Mapping des colonnes

### Colonnes conservées (Person 1)
- ✅ Order Number, Order ID, Order Date
- ✅ Ticket Number, Order Status
- ✅ Gender, First Name, Last Name
- ✅ Email, Phone, billing_currentjob
- ✅ Product Name, Product Price
- ✅ IQAMA, Nationality, Birth Date
- ✅ Country Birth, City of Birth
- ✅ ID Image upload Link, payment_proof
- ✅ Coupons Used

### Colonnes pour Person 2 (quand présente)
Les informations de Person 2 deviennent les colonnes principales:
- ✅ Gender 2 → Gender
- ✅ First Name 2 → First Name
- ✅ Last Name 2 → Last Name
- ✅ Phone 2 → Phone
- ✅ Current Job 2 → billing_currentjob
- ✅ Iquama / Passport Number 2 → IQAMA
- ✅ Nationality 2 → Nationality
- ✅ Birth Date 2 → Birth Date
- ✅ Country Birthplace 2 → Country Birth
- ✅ City Birth 2 → City of Birth
- ✅ ID image upload link 2 → ID Image upload Link

### Colonnes ajoutées/vides
- 🆕 **Validation** (à remplir manuellement)
- 📝 Phone 2, Current Job 2 (vides dans le fichier de sortie)
- 📝 Unnamed: 24, Unnamed: 25 (vides)
- 📝 Autres colonnes Person 2 (vides)

---

## 💡 Conseils et bonnes pratiques

### ✅ Avant de transformer
1. **Vérifiez votre fichier source**
   - Assurez-vous qu'il contient toutes les colonnes requises
   - Vérifiez qu'il n'y a pas de lignes vides
   
2. **Faites une sauvegarde**
   - Gardez toujours une copie de votre fichier original

3. **Testez avec un petit fichier**
   - Pour votre première utilisation, testez avec quelques lignes

### ✅ Après la transformation
1. **Vérifiez le fichier de sortie**
   - Ouvrez-le dans Excel pour vérifier les données
   - Comptez les lignes pour confirmer les duplications
   
2. **Complétez la colonne "Validation"**
   - Cette colonne est vide et doit être remplie manuellement

3. **Archivez vos fichiers**
   - Gardez une trace de la date de transformation

---

## 🐛 Résolution de problèmes

### Erreur: "Module not found"
```bash
pip install -r requirements.txt
```

### Erreur: "File is corrupted"
- Ouvrez le fichier dans Excel
- Enregistrez-le à nouveau au format .xlsx
- Réessayez

### L'application ne se lance pas
```bash
# Vérifier l'installation de Streamlit
streamlit --version

# Réinstaller si nécessaire
pip install --upgrade streamlit
```

### Les colonnes ne correspondent pas
- Vérifiez que votre fichier source suit le format standard
- Contactez le support si le problème persiste

---

## 📞 Support

Pour toute question ou problème:
1. Consultez d'abord ce guide
2. Vérifiez le fichier README.md
3. Contactez l'équipe technique

---

## 🎨 Interface de l'application

L'application comprend:
- 📤 **Zone d'upload**: Pour charger vos fichiers
- 📊 **Statistiques**: Affichage des métriques clés
- 👀 **Aperçus**: Visualisation des données avant/après
- 🔄 **Bouton de transformation**: Lance le processus
- 📥 **Bouton de téléchargement**: Récupère le fichier transformé

---

## ⚡ Raccourcis clavier (dans le navigateur)

- `Ctrl + R` ou `Cmd + R`: Recharger l'application
- `Ctrl + S` ou `Cmd + S`: Télécharger le fichier (quand disponible)

---

## 🎉 Félicitations!

Vous êtes maintenant prêt à utiliser l'application RDVF Export Converter!

N'oubliez pas de toujours vérifier votre fichier de sortie avant de l'utiliser en production.

---

*Dernière mise à jour: 29 octobre 2025*
