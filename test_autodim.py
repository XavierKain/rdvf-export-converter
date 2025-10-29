"""Test de l'auto-dimensionnement des colonnes"""
import pandas as pd
from test_transform import transform_data
from io import BytesIO

# Lire et transformer
df = pd.read_excel('Orders-Export-type.xls')
print(f'📖 Lecture: {len(df)} lignes')

df_result = transform_data(df)
print(f'🔄 Transformation: {len(df_result)} lignes')

# Créer le fichier Excel avec auto-dimensionnement
output = BytesIO()
with pd.ExcelWriter(output, engine='openpyxl') as writer:
    df_result.to_excel(writer, index=False, sheet_name='Sheet1')
    
    worksheet = writer.sheets['Sheet1']
    
    print('\n📏 Ajustement des largeurs de colonnes:')
    for idx, col in enumerate(df_result.columns, 1):
        max_length = len(str(col))
        column_letter = worksheet.cell(row=1, column=idx).column_letter
        
        for cell in worksheet[column_letter]:
            try:
                if cell.value:
                    max_length = max(max_length, len(str(cell.value)))
            except:
                pass
        
        adjusted_width = min(max_length + 2, 50)
        worksheet.column_dimensions[column_letter].width = adjusted_width
        
        col_name = col if len(col) <= 25 else col[:25] + '...'
        print(f'  {column_letter:3s}: {col_name:30s} → largeur {adjusted_width}')

# Sauvegarder
output.seek(0)
with open('test_autodim.xlsx', 'wb') as f:
    f.write(output.read())

print('\n✅ Fichier test_autodim.xlsx créé avec colonnes auto-dimensionnées!')
