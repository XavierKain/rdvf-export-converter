#!/usr/bin/env python3
"""
Script de vérification finale de l'installation
Vérifie que tous les composants sont en place et fonctionnels
"""

import os
import sys

def check_file(filepath, description):
    """Vérifie l'existence d'un fichier"""
    exists = os.path.exists(filepath)
    status = "✅" if exists else "❌"
    print(f"{status} {description}: {filepath}")
    return exists

def check_import(module_name):
    """Vérifie qu'un module Python peut être importé"""
    try:
        __import__(module_name)
        print(f"✅ Module {module_name} : OK")
        return True
    except ImportError:
        print(f"❌ Module {module_name} : MANQUANT")
        return False

print("="*60)
print("🔍 VÉRIFICATION DE L'INSTALLATION")
print("="*60)
print()

# Vérification des fichiers
print("📁 Fichiers du projet:")
files_ok = True
files_ok &= check_file("app.py", "Application Streamlit")
files_ok &= check_file("test_transform.py", "Script de test")
files_ok &= check_file("requirements.txt", "Dépendances")
files_ok &= check_file("run.sh", "Script de lancement")
files_ok &= check_file("README.md", "Documentation")
files_ok &= check_file("GUIDE_UTILISATION.md", "Guide utilisateur")
files_ok &= check_file("EXEMPLES.md", "Exemples")
files_ok &= check_file("Orders-Export-type.xls", "Fichier source exemple")
print()

# Vérification des modules Python
print("📦 Modules Python:")
modules_ok = True
modules_ok &= check_import("streamlit")
modules_ok &= check_import("pandas")
modules_ok &= check_import("openpyxl")
modules_ok &= check_import("xlrd")
print()

# Vérification de la logique de transformation
print("🧪 Test de la logique de transformation:")
try:
    import pandas as pd
    df = pd.read_excel("Orders-Export-type.xls")
    print(f"✅ Lecture du fichier source: {len(df)} lignes")
    
    # Import des fonctions de l'app
    sys.path.insert(0, os.path.dirname(__file__))
    from app import transform_data
    
    df_result = transform_data(df)
    print(f"✅ Transformation réussie: {len(df_result)} lignes générées")
    print(f"✅ Lignes ajoutées: {len(df_result) - len(df)}")
    logic_ok = True
except Exception as e:
    print(f"❌ Erreur lors du test: {str(e)}")
    logic_ok = False
print()

# Résumé
print("="*60)
print("📊 RÉSUMÉ")
print("="*60)
all_ok = files_ok and modules_ok and logic_ok

if all_ok:
    print("✅ ✅ ✅ TOUT EST OPÉRATIONNEL! ✅ ✅ ✅")
    print()
    print("🚀 Pour lancer l'application:")
    print("   ./run.sh")
    print()
    print("   ou")
    print()
    print("   streamlit run app.py")
    print()
    print("L'application sera disponible sur: http://localhost:8501")
else:
    print("❌ Certains composants sont manquants")
    print()
    if not modules_ok:
        print("Pour installer les dépendances:")
        print("   pip install -r requirements.txt")
    if not files_ok:
        print("Vérifiez que tous les fichiers sont présents")
print("="*60)
