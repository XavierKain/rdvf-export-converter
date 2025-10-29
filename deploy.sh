#!/bin/bash

# Script de déploiement - RDVF Export Converter
# =============================================

echo "🚀 Déploiement de l'application RDVF Export Converter"
echo "======================================================"
echo ""

# Variables à personnaliser
read -p "Entrez votre nom d'utilisateur GitHub: " GITHUB_USERNAME
read -p "Entrez le nom du repository (rdvf-export-converter): " REPO_NAME
REPO_NAME=${REPO_NAME:-rdvf-export-converter}

echo ""
echo "📝 Configuration:"
echo "   - Utilisateur: $GITHUB_USERNAME"
echo "   - Repository: $REPO_NAME"
echo ""

# Vérifier si Git est configuré
echo "🔍 Vérification de la configuration Git..."
if ! git config user.name > /dev/null 2>&1; then
    read -p "Entrez votre nom Git: " GIT_NAME
    git config user.name "$GIT_NAME"
fi

if ! git config user.email > /dev/null 2>&1; then
    read -p "Entrez votre email Git: " GIT_EMAIL
    git config user.email "$GIT_EMAIL"
fi

echo "✅ Git configuré"
echo ""

# Afficher l'état actuel
echo "📊 État actuel du repository:"
git status --short
echo ""

# Vérifier si on a déjà un remote
if git remote | grep -q "origin"; then
    echo "⚠️  Un remote 'origin' existe déjà"
    read -p "Voulez-vous le remplacer? (o/N): " REPLACE_REMOTE
    if [[ $REPLACE_REMOTE == "o" || $REPLACE_REMOTE == "O" ]]; then
        git remote remove origin
        git remote add origin "https://github.com/$GITHUB_USERNAME/$REPO_NAME.git"
        echo "✅ Remote 'origin' mis à jour"
    fi
else
    git remote add origin "https://github.com/$GITHUB_USERNAME/$REPO_NAME.git"
    echo "✅ Remote 'origin' ajouté"
fi

echo ""

# Afficher les commandes pour créer le repo sur GitHub
echo "📋 ÉTAPES SUIVANTES:"
echo "==================="
echo ""
echo "1️⃣  Créez le repository sur GitHub:"
echo "   👉 Allez sur: https://github.com/new"
echo "   👉 Repository name: $REPO_NAME"
echo "   👉 Description: Application Streamlit pour transformer les exports Excel RDVF"
echo "   👉 Visibilité: Private (recommandé) ou Public"
echo "   👉 NE COCHEZ PAS 'Initialize with README'"
echo "   👉 Cliquez sur 'Create repository'"
echo ""

read -p "Appuyez sur Entrée une fois le repository créé sur GitHub..."

echo ""
echo "2️⃣  Push du code vers GitHub..."

# Renommer la branche en main si nécessaire
CURRENT_BRANCH=$(git branch --show-current)
if [[ $CURRENT_BRANCH != "main" ]]; then
    echo "   🔄 Renommage de la branche $CURRENT_BRANCH en main..."
    git branch -M main
fi

# Push
echo "   📤 Push en cours..."
if git push -u origin main; then
    echo "   ✅ Code poussé avec succès!"
else
    echo "   ❌ Erreur lors du push"
    echo ""
    echo "   💡 Si GitHub demande un mot de passe, utilisez un Personal Access Token:"
    echo "      1. Allez sur: https://github.com/settings/tokens"
    echo "      2. Cliquez sur 'Generate new token (classic)'"
    echo "      3. Cochez 'repo'"
    echo "      4. Générez et copiez le token"
    echo "      5. Utilisez-le comme mot de passe"
    echo ""
    exit 1
fi

echo ""
echo "3️⃣  Déploiement sur Streamlit Cloud:"
echo "   👉 Allez sur: https://share.streamlit.io"
echo "   👉 Connectez-vous avec GitHub"
echo "   👉 Cliquez sur 'New app'"
echo "   👉 Sélectionnez:"
echo "      - Repository: $GITHUB_USERNAME/$REPO_NAME"
echo "      - Branch: main"
echo "      - Main file path: app.py"
echo "   👉 Cliquez sur 'Deploy!'"
echo ""
echo "⏱️  Le déploiement prend 2-5 minutes"
echo "🌐 Votre app sera disponible sur: https://VOTRE-APP.streamlit.app"
echo ""
echo "✅ DÉPLOIEMENT TERMINÉ!"
echo ""
echo "📚 Documentation complète dans DEPLOYMENT.md"
