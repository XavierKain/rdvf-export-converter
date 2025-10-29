import streamlit as st
import pandas as pd
from io import BytesIO
from datetime import datetime
import tempfile
import os
import xlrd

st.set_page_config(page_title="RDVF Export Converter", page_icon="📊", layout="wide")

def read_excel_file(uploaded_file):
    """
    Essaie plusieurs méthodes pour lire un fichier Excel
    Gère les fichiers .xls corrompus ou dans des formats spéciaux
    """
    # Réinitialiser le pointeur de fichier
    uploaded_file.seek(0)
    
    # Méthode 1: Essayer avec xlrd (format .xls ancien)
    try:
        df = pd.read_excel(uploaded_file, engine='xlrd')
        return df
    except:
        pass
    
    # Méthode 1b: Essayer avec xlrd en mode tolérant (ignorer les erreurs de format)
    try:
        uploaded_file.seek(0)
        import xlrd
        # Sauvegarder temporairement
        with tempfile.NamedTemporaryFile(delete=False, suffix='.xls') as tmp_file:
            tmp_file.write(uploaded_file.read())
            tmp_path = tmp_file.name
        
        try:
            # Ouvrir avec xlrd directement en mode de récupération
            workbook = xlrd.open_workbook(tmp_path, formatting_info=False, on_demand=True, ragged_rows=True)
            sheet = workbook.sheet_by_index(0)
            
            # Extraire les données manuellement
            data = []
            for row_idx in range(sheet.nrows):
                row_data = []
                for col_idx in range(sheet.ncols):
                    try:
                        cell_value = sheet.cell_value(row_idx, col_idx)
                        row_data.append(cell_value)
                    except:
                        row_data.append(None)
                data.append(row_data)
            
            # Créer le DataFrame
            if len(data) > 1:
                df = pd.DataFrame(data[1:], columns=data[0])
                os.unlink(tmp_path)
                return df
        except:
            pass
        finally:
            try:
                os.unlink(tmp_path)
            except:
                pass
    except:
        pass
    
    # Méthode 2: Essayer avec openpyxl (format .xlsx moderne)
    try:
        uploaded_file.seek(0)
        df = pd.read_excel(uploaded_file, engine='openpyxl')
        return df
    except:
        pass
    
    # Méthode 3: Essayer de lire comme HTML (certains exports .xls sont en fait du HTML)
    try:
        uploaded_file.seek(0)
        content = uploaded_file.read()
        
        # Essayer différents encodages
        for encoding in ['latin-1', 'cp1252', 'utf-8', 'iso-8859-1', 'windows-1252']:
            try:
                html_content = content.decode(encoding)
                
                # Vérifier si c'est vraiment du HTML
                if '<html' in html_content.lower() or '<table' in html_content.lower():
                    from io import StringIO
                    df_list = pd.read_html(StringIO(html_content))
                    if df_list:
                        df = df_list[0]
                        return df
            except:
                continue
    except:
        pass
    
    # Méthode 4: Sauvegarder temporairement et essayer avec un autre format
    try:
        uploaded_file.seek(0)
        # Créer un fichier temporaire
        with tempfile.NamedTemporaryFile(delete=False, suffix='.xls') as tmp_file:
            tmp_file.write(uploaded_file.read())
            tmp_path = tmp_file.name
        
        # Essayer de lire avec différentes méthodes
        for engine in ['xlrd', 'openpyxl', None]:
            try:
                if engine:
                    df = pd.read_excel(tmp_path, engine=engine)
                else:
                    df = pd.read_excel(tmp_path)
                os.unlink(tmp_path)
                return df
            except:
                continue
        
        os.unlink(tmp_path)
    except:
        pass
    
    # Si toutes les méthodes échouent, afficher un message simple
    st.error("""
    ❌ **Impossible de lire ce fichier.**
    
    **Solution :** Ouvrez le fichier dans Excel, puis faites "Enregistrer sous" au format `.xlsx` et réessayez.
    """)
    
    raise Exception("Fichier illisible")

def has_second_person(row):
    """Vérifie si une ligne contient des informations pour une deuxième personne"""
    second_person_fields = ['Gender 2', 'First Name 2', 'Last Name 2', 'Phone 2']
    return any(pd.notna(row[field]) and str(row[field]).strip() != '' for field in second_person_fields)

def create_person_row(row, person_number=1):
    """Crée une ligne pour une personne spécifique (1 ou 2)"""
    if person_number == 1:
        return {
            'Order Number': row['Order Number'],
            'Order ID': row['Order ID'],
            'Gender': row['Gender'],
            'First Name': row['First Name'],
            'Last Name': row['Last Name'],
            'Email': row['Email'],
            'Phone': row['Phone'],
            'billing_currentjob': row['billing_currentjob'],
            'Product Name': row['Product Name'],
            'Product Price': row['Product Price'],
            'IQAMA': row['IQAMA'],
            'Nationality': row['Nationality'],
            'Birth Date': row['Birth Date'],
            'Country Birth': row['Country Birth'],
            'City of Birth': row['City of Birth'],
            'Coupons Used': row['Coupons Used'],
            'ID Image upload Link': row['ID Image upload Link'],
            'payment_proof': row['payment_proof'],
            'Validation': ''  # Colonne vide à remplir manuellement
        }
    else:  # person_number == 2
        return {
            'Order Number': row['Order Number'],
            'Order ID': row['Order ID'],
            'Gender': row['Gender 2'],
            'First Name': row['First Name 2'],
            'Last Name': row['Last Name 2'],
            'Email': row['Email'],  # Même email
            'Phone': row['Phone 2'],
            'billing_currentjob': row['Current Job 2'],
            'Product Name': row['Product Name'],  # Même produit
            'Product Price': row['Product Price'],  # Même prix
            'IQAMA': row['Iquama / Passport Number 2'],
            'Nationality': row['Nationality 2'],
            'Birth Date': row['Birth Date 2'],
            'Country Birth': row['Country Birthplace 2'],
            'City of Birth': row['City Birth 2'],
            'Coupons Used': row['Coupons Used'],
            'ID Image upload Link': row['ID image upload link 2'],
            'payment_proof': row['payment_proof'],
            'Validation': ''  # Colonne vide à remplir manuellement
        }

def transform_data(df):
    """
    Transforme les données du format source au format cible
    
    Logique:
    - Si une commande a 1 seule ligne et 2 personnes: créer 2 lignes
    - Si une commande a déjà plusieurs lignes (produits différents):
      * Ne PAS dupliquer si les infos person 2 sont identiques sur toutes les lignes
      * Juste éditer la 2ème ligne avec les infos de la personne 2
    """
    result_rows = []
    
    # Grouper par Order ID pour identifier les commandes
    grouped = df.groupby('Order ID')
    
    for order_id, group in grouped:
        group_list = list(group.iterrows())
        
        # Cas 1: Une seule ligne pour cette commande
        if len(group_list) == 1:
            idx, row = group_list[0]
            # Ajouter la ligne pour la personne 1
            result_rows.append(create_person_row(row, person_number=1))
            
            # Si il y a une deuxième personne, ajouter une ligne pour elle
            if has_second_person(row):
                result_rows.append(create_person_row(row, person_number=2))
        
        # Cas 2: Plusieurs lignes (produits différents)
        else:
            # Vérifier si toutes les lignes ont les mêmes infos pour la personne 2
            first_row = group_list[0][1]
            has_person_2 = has_second_person(first_row)
            
            if has_person_2:
                # La commande a déjà 2+ lignes et une personne 2
                # On va alterner: ligne 1 = personne 1, ligne 2 = personne 2, etc.
                for i, (idx, row) in enumerate(group_list):
                    if i % 2 == 0:
                        # Ligne paire: personne 1
                        result_rows.append(create_person_row(row, person_number=1))
                    else:
                        # Ligne impaire: personne 2
                        result_rows.append(create_person_row(row, person_number=2))
                
                # Si nombre impair de lignes, ajouter une dernière ligne pour personne 2
                if len(group_list) % 2 == 1:
                    last_row = group_list[-1][1]
                    result_rows.append(create_person_row(last_row, person_number=2))
            else:
                # Pas de personne 2, juste ajouter toutes les lignes
                for idx, row in group_list:
                    result_rows.append(create_person_row(row, person_number=1))
    
    # Créer le DataFrame résultat
    result_df = pd.DataFrame(result_rows)
    
    # Colonnes finales (19 colonnes comme demandé)
    target_columns = [
        'Order Number', 'Order ID', 'Gender', 'First Name', 'Last Name',
        'Email', 'Phone', 'billing_currentjob', 'Product Name', 'Product Price',
        'IQAMA', 'Nationality', 'Birth Date', 'Country Birth', 'City of Birth',
        'Coupons Used', 'ID Image upload Link', 'payment_proof', 'Validation'
    ]
    
    return result_df[target_columns]

def to_excel(df):
    """
    Convertit le DataFrame en fichier Excel en mémoire
    avec auto-dimensionnement des colonnes
    """
    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Sheet1')
        
        # Accéder au worksheet pour ajuster les largeurs de colonnes
        worksheet = writer.sheets['Sheet1']
        
        # Auto-dimensionner chaque colonne
        for idx, col in enumerate(df.columns, 1):
            # Calculer la longueur maximale
            max_length = 0
            column_letter = worksheet.cell(row=1, column=idx).column_letter
            
            # Vérifier le titre de la colonne
            max_length = len(str(col))
            
            # Vérifier les valeurs dans la colonne
            for cell in worksheet[column_letter]:
                try:
                    if cell.value:
                        max_length = max(max_length, len(str(cell.value)))
                except:
                    pass
            
            # Ajouter une marge et limiter la largeur maximale
            adjusted_width = min(max_length + 2, 50)
            worksheet.column_dimensions[column_letter].width = adjusted_width
    
    output.seek(0)
    return output

# Interface Streamlit
st.title("📊 RDVF Export Converter")
st.markdown("### Convertisseur d'exports de commandes")

st.markdown("""
Cette application transforme vos fichiers d'export de commandes au format RDVF.

**Fonctionnalités:**
- 📤 Upload de fichiers Excel (.xls, .xlsx)
- 🔄 Réorganisation automatique des colonnes
- 👥 Duplication des lignes pour les contacts de la deuxième personne
- 💾 Téléchargement du fichier transformé
""")

st.markdown("---")

# Upload du fichier
uploaded_file = st.file_uploader(
    "Choisissez votre fichier d'export de commandes",
    type=['xls', 'xlsx'],
    help="Sélectionnez un fichier Excel au format Orders-Export"
)

if uploaded_file is not None:
    try:
        # Lire le fichier avec gestion des formats corrompus
        with st.spinner("📖 Lecture du fichier..."):
            df_source = read_excel_file(uploaded_file)
        
        # Afficher les informations du fichier source
        st.success(f"✅ Fichier chargé avec succès: {uploaded_file.name}")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Nombre de lignes", len(df_source))
        with col2:
            st.metric("Nombre de colonnes", len(df_source.columns))
        with col3:
            orders_count = df_source['Order ID'].nunique()
            st.metric("Nombre de commandes", orders_count)
        
        # Afficher un aperçu des données source
        with st.expander("👀 Aperçu des données source (5 premières lignes)"):
            st.dataframe(df_source.head(), use_container_width=True)
        
        # Bouton de transformation
        if st.button("🔄 Transformer les données", type="primary"):
            with st.spinner("⚙️ Transformation en cours..."):
                df_result = transform_data(df_source)
            
            st.success("✨ Transformation terminée!")
            
            # Afficher les statistiques de la transformation
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Lignes avant", len(df_source))
            with col2:
                st.metric("Lignes après", len(df_result))
            with col3:
                delta = len(df_result) - len(df_source)
                st.metric("Différence", f"+{delta}" if delta > 0 else str(delta))
            
            # Afficher un aperçu des données transformées
            with st.expander("👀 Aperçu des données transformées (10 premières lignes)"):
                st.dataframe(df_result.head(10), use_container_width=True)
            
            # Préparer le fichier de téléchargement
            excel_file = to_excel(df_result)
            
            # Générer un nom de fichier avec la date
            today = datetime.now().strftime("%Y-%m-%d")
            output_filename = f"RDVF_Export_Transformed_{today}.xlsx"
            
            # Bouton de téléchargement
            st.download_button(
                label="📥 Télécharger le fichier transformé",
                data=excel_file,
                file_name=output_filename,
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                type="primary"
            )
    
    except Exception as e:
        st.error(f"❌ Erreur lors du traitement du fichier: {str(e)}")
else:
    st.info("👆 Veuillez uploader un fichier Excel pour commencer")

# Pied de page
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: gray; padding: 20px;'>
    <small>RDVF Export Converter | Créé avec Streamlit 🚀</small>
</div>
""", unsafe_allow_html=True)
