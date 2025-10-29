#!/bin/bash

# Script pour lancer l'application RDVF Export Converter

echo "🚀 Lancement de RDVF Export Converter..."
echo ""

# Vérifier si le venv existe
if [ ! -d ".venv" ]; then
    echo "⚠️  Environnement virtuel non trouvé. Création..."
    python3 -m venv .venv
    echo "✅ Environnement virtuel créé"
fi

# Activer l'environnement virtuel
source .venv/bin/activate

# Installer les dépendances si nécessaire
if ! python -c "import streamlit" 2>/dev/null; then
    echo "📦 Installation des dépendances..."
    pip install -r requirements.txt
    echo "✅ Dépendances installées"
fi

# Lancer l'application
echo ""
echo "📊 Ouverture de l'application..."
echo "🌐 L'application sera disponible sur: http://localhost:8501"
echo ""
echo "Pour arrêter l'application, appuyez sur Ctrl+C"
echo ""

streamlit run app.py
