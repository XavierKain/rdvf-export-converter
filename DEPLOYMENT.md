# Guide de Déploiement - RDVF Export Converter

## 📋 Prérequis

- Un compte GitHub (gratuit)
- Un compte Streamlit Cloud (gratuit, se connecte avec GitHub)

## 🚀 Étapes de Déploiement

### 1. Créer un Repository GitHub

1. Allez sur [github.com](https://github.com) et connectez-vous
2. Cliquez sur le bouton **"New"** (ou le **+** en haut à droite > New repository)
3. Remplissez les informations :
   - **Repository name**: `rdvf-export-converter` (ou autre nom)
   - **Description**: "Application Streamlit pour transformer les exports Excel RDVF"
   - **Visibilité**: Private (pour garder vos données privées) ou Public
   - **Ne cochez PAS** "Initialize with README" (on a déjà nos fichiers)
4. Cliquez sur **"Create repository"**

### 2. Pousser le Code sur GitHub

Copiez et exécutez ces commandes dans votre terminal (remplacez `VOTRE_USERNAME` par votre nom d'utilisateur GitHub) :

```bash
cd /Users/xavier/VSCode3/RDVF_Export_excel

# Ajouter l'origine GitHub (remplacez VOTRE_USERNAME)
git remote add origin https://github.com/VOTRE_USERNAME/rdvf-export-converter.git

# Pousser le code
git branch -M main
git push -u origin main
```

> **Note**: GitHub va vous demander de vous authentifier. Utilisez un **Personal Access Token** au lieu du mot de passe :
> - Allez sur GitHub > Settings > Developer settings > Personal access tokens > Tokens (classic)
> - Generate new token (classic)
> - Cochez `repo` pour donner accès aux repositories
> - Copiez le token et utilisez-le comme mot de passe

### 3. Déployer sur Streamlit Cloud

1. Allez sur [share.streamlit.io](https://share.streamlit.io)
2. Cliquez sur **"Sign in with GitHub"** et autorisez l'accès
3. Cliquez sur **"New app"**
4. Remplissez les informations :
   - **Repository**: Sélectionnez `VOTRE_USERNAME/rdvf-export-converter`
   - **Branch**: `main`
   - **Main file path**: `app.py`
5. Cliquez sur **"Advanced settings"** (optionnel) :
   - **Python version**: 3.9
6. Cliquez sur **"Deploy!"**

### 4. Attendre le Déploiement

- Le déploiement prend 2-5 minutes
- Streamlit Cloud va installer les dépendances depuis `requirements.txt`
- Une URL publique sera générée automatiquement : `https://VOTRE_APP.streamlit.app`

## 🔧 Mises à Jour Futures

Pour mettre à jour l'application après des modifications :

```bash
# Faire vos modifications dans le code
# Puis :
git add -A
git commit -m "Description de vos modifications"
git push

# Streamlit Cloud détectera automatiquement les changements et redéploiera
```

## 🔒 Sécurité

- **Repository privé recommandé** : Vos données d'exemple ne seront pas publiques
- **Pas de données sensibles** : Ne commitez jamais de vrais fichiers Excel avec des données personnelles
- **Le .gitignore** est configuré pour exclure les fichiers .xls et .xlsx

## 🌐 Partage de l'Application

Une fois déployée, partagez simplement l'URL Streamlit avec votre équipe :
```
https://VOTRE_APP.streamlit.app
```

## 📊 Monitoring

- **Logs** : Visibles dans Streamlit Cloud > Manage app > Logs
- **Ressources** : 1GB RAM gratuit, suffisant pour cette application
- **Limites** : Pas de limite de déploiements pour les apps publiques

## ❓ Problèmes Courants

### "Error deploying app"
- Vérifiez que `requirements.txt` est présent et correct
- Vérifiez que `app.py` est à la racine du repository

### "Module not found"
- Ajoutez le module manquant dans `requirements.txt`
- Format : `nom-du-package==version`

### L'app redémarre souvent
- Normal si personne ne l'utilise (sleep après 7 jours d'inactivité)
- Se réveille automatiquement au premier accès

## 📝 Support

Pour toute question sur Streamlit Cloud :
- Documentation : [docs.streamlit.io](https://docs.streamlit.io)
- Forum : [discuss.streamlit.io](https://discuss.streamlit.io)
