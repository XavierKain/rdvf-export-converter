import streamlit as st
import pandas as pd
from io import BytesIO
from datetime import datetime

st.set_page_config(page_title="RDVF Export Converter", page_icon="📊", layout="wide")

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
            'Order Date': row['Order Date'],
            'Ticket Number': row['Ticket Number'],
            'Order Status': row['Order Status'],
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
            'Validation': '',  # Colonne vide à remplir manuellement
            'Phone 2': '',
            'Current Job 2': '',
            'Unnamed: 24': '',
            'Unnamed: 25': '',
            'Iquama / Passport Number 2': '',
            'Nationality 2': '',
            'Birth Date 2': '',
            'Country Birthplace 2': '',
            'City Birth 2': '',
            'ID image upload link 2': ''
        }
    else:  # person_number == 2
        return {
            'Order Number': row['Order Number'],
            'Order ID': row['Order ID'],
            'Order Date': row['Order Date'],
            'Ticket Number': row['Ticket Number'],
            'Order Status': row['Order Status'],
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
            'Validation': '',  # Colonne vide à remplir manuellement
            'Phone 2': '',
            'Current Job 2': '',
            'Unnamed: 24': '',
            'Unnamed: 25': '',
            'Iquama / Passport Number 2': '',
            'Nationality 2': '',
            'Birth Date 2': '',
            'Country Birthplace 2': '',
            'City Birth 2': '',
            'ID image upload link 2': ''
        }

def transform_data(df):
    """Transforme les données du format source au format cible"""
    result_rows = []
    
    # Grouper par Order ID pour identifier les commandes déjà dupliquées
    grouped = df.groupby('Order ID')
    
    for order_id, group in grouped:
        # Si le groupe a plusieurs lignes, c'est une commande avec plusieurs produits
        if len(group) > 1:
            # Pour chaque ligne du groupe
            for idx, row in group.iterrows():
                # Vérifier s'il y a une deuxième personne
                if has_second_person(row):
                    # La ligne existe déjà pour la personne 1 avec ce produit
                    result_rows.append(create_person_row(row, person_number=1))
                    # Ajouter une ligne pour la personne 2 avec le même produit
                    result_rows.append(create_person_row(row, person_number=2))
                else:
                    # Pas de deuxième personne, juste ajouter la ligne
                    result_rows.append(create_person_row(row, person_number=1))
        else:
            # Une seule ligne pour cette commande
            row = group.iloc[0]
            # Ajouter la ligne pour la personne 1
            result_rows.append(create_person_row(row, person_number=1))
            
            # Si il y a une deuxième personne, ajouter une ligne pour elle
            if has_second_person(row):
                result_rows.append(create_person_row(row, person_number=2))
    
    # Créer le DataFrame résultat
    result_df = pd.DataFrame(result_rows)
    
    # Réorganiser les colonnes dans l'ordre du fichier cible
    target_columns = [
        'Order Number', 'Order ID', 'Order Date', 'Ticket Number', 'Order Status',
        'Gender', 'First Name', 'Last Name', 'Email', 'Phone',
        'billing_currentjob', 'Product Name', 'Product Price', 'IQAMA', 'Nationality',
        'Birth Date', 'Country Birth', 'City of Birth', 'Coupons Used',
        'ID Image upload Link', 'payment_proof', 'Validation',
        'Phone 2', 'Current Job 2', 'Unnamed: 24', 'Unnamed: 25',
        'Iquama / Passport Number 2', 'Nationality 2', 'Birth Date 2',
        'Country Birthplace 2', 'City Birth 2', 'ID image upload link 2'
    ]
    
    return result_df[target_columns]

def to_excel(df):
    """Convertit le DataFrame en fichier Excel en mémoire"""
    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Sheet1')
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
        # Lire le fichier
        with st.spinner("📖 Lecture du fichier..."):
            df_source = pd.read_excel(uploaded_file)
        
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
            
            st.balloons()
    
    except Exception as e:
        st.error(f"❌ Erreur lors du traitement du fichier: {str(e)}")
        st.exception(e)
else:
    st.info("👆 Veuillez uploader un fichier Excel pour commencer")

# Pied de page
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: gray; padding: 20px;'>
    <small>RDVF Export Converter | Créé avec Streamlit 🚀</small>
</div>
""", unsafe_allow_html=True)
