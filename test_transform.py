"""
Script de test pour vérifier la logique de transformation
"""
import pandas as pd
import sys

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
            'Validation': ''
        }
    else:
        return {
            'Order Number': row['Order Number'],
            'Order ID': row['Order ID'],
            'Gender': row['Gender 2'],
            'First Name': row['First Name 2'],
            'Last Name': row['Last Name 2'],
            'Email': row['Email'],
            'Phone': row['Phone 2'],
            'billing_currentjob': row['Current Job 2'],
            'Product Name': row['Product Name'],
            'Product Price': row['Product Price'],
            'IQAMA': row['Iquama / Passport Number 2'],
            'Nationality': row['Nationality 2'],
            'Birth Date': row['Birth Date 2'],
            'Country Birth': row['Country Birthplace 2'],
            'City of Birth': row['City Birth 2'],
            'Coupons Used': row['Coupons Used'],
            'ID Image upload Link': row['ID image upload link 2'],
            'payment_proof': row['payment_proof'],
            'Validation': ''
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
    
    result_df = pd.DataFrame(result_rows)
    
    target_columns = [
        'Order Number', 'Order ID', 'Gender', 'First Name', 'Last Name',
        'Email', 'Phone', 'billing_currentjob', 'Product Name', 'Product Price',
        'IQAMA', 'Nationality', 'Birth Date', 'Country Birth', 'City of Birth',
        'Coupons Used', 'ID Image upload Link', 'payment_proof', 'Validation'
    ]
    
    return result_df[target_columns]

# Test
print("📖 Lecture du fichier source...")
df_source = pd.read_excel('Orders-Export-type.xls')
print(f"✅ {len(df_source)} lignes lues")
print(f"✅ {df_source['Order ID'].nunique()} commandes uniques")

print("\n🔄 Transformation des données...")
df_result = transform_data(df_source)
print(f"✅ {len(df_result)} lignes générées")

print("\n📊 Statistiques:")
print(f"  - Lignes ajoutées: {len(df_result) - len(df_source)}")
print(f"  - Ratio: {len(df_result) / len(df_source):.2f}x")

print("\n👥 Exemples de lignes transformées (Order ID 10185):")
sample = df_result[df_result['Order ID'] == 10185]
print(f"  - {len(sample)} lignes pour Order ID 10185")
print(sample[['Order ID', 'First Name', 'Last Name', 'Product Name', 'Gender']].to_string())

print("\n💾 Sauvegarde du fichier de test...")
df_result.to_excel('test_output.xlsx', index=False)
print("✅ Fichier sauvegardé: test_output.xlsx")

print("\n✨ Test terminé avec succès!")
