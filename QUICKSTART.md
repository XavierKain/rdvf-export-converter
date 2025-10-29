# 🎯 Guide Rapide de Déploiement

## Méthode Automatique (Recommandée)

Exécutez simplement le script de déploiement :

```bash
./deploy.sh
```

Le script vous guidera à travers toutes les étapes !

## Méthode Manuelle

### 1. Créer le Repository GitHub

1. Allez sur https://github.com/new
2. Nom du repository : `rdvf-export-converter`
3. Visibilité : **Private** (recommandé)
4. Ne cochez PAS "Initialize with README"
5. Cliquez sur "Create repository"

### 2. Pousser le Code

**Remplacez `VOTRE_USERNAME` par votre nom d'utilisateur GitHub :**

```bash
cd /Users/xavier/VSCode3/RDVF_Export_excel

# Ajouter le remote GitHub
git remote add origin https://github.com/VOTRE_USERNAME/rdvf-export-converter.git

# Renommer la branche en main
git branch -M main

# Pousser le code
git push -u origin main
```

> ⚠️ **Authentification GitHub** : Utilisez un Personal Access Token au lieu du mot de passe
> - Créez-le sur : https://github.com/settings/tokens
> - Cochez `repo`
> - Copiez le token et utilisez-le comme mot de passe

### 3. Déployer sur Streamlit Cloud

1. Allez sur https://share.streamlit.io
2. Cliquez sur **"Sign in with GitHub"**
3. Autorisez l'accès à vos repositories
4. Cliquez sur **"New app"**
5. Configuration :
   - **Repository** : `VOTRE_USERNAME/rdvf-export-converter`
   - **Branch** : `main`
   - **Main file path** : `app.py`
6. Cliquez sur **"Deploy!"**

### 4. C'est Fait ! 🎉

Votre application sera disponible sur :
```
https://VOTRE-APP-NAME.streamlit.app
```

Le déploiement prend environ **2-5 minutes**.

---

## 📱 Partager l'Application

Une fois déployée, partagez simplement l'URL avec votre équipe !

## 🔄 Mettre à Jour l'Application

Après modifications du code :

```bash
git add -A
git commit -m "Description des modifications"
git push
```

Streamlit Cloud redéploiera automatiquement l'application.

---

## 📚 Documentation Complète

- [DEPLOYMENT.md](DEPLOYMENT.md) - Guide détaillé
- [README.md](README.md) - Documentation technique
- [GUIDE_UTILISATION.md](GUIDE_UTILISATION.md) - Guide utilisateur

## ❓ Besoin d'Aide ?

- Streamlit Docs : https://docs.streamlit.io
- Forum : https://discuss.streamlit.io
