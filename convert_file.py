import sys
import os
import csv

def process_single_file(input_path, output_path):
    # 1. Extraction du nom du gène depuis le nom du fichier d'entrée
    filename = os.path.basename(input_path)       # ex: "gene-1-ALL.all"
    name_no_ext = os.path.splitext(filename)[0]   # ex: "gene-1-ALL"
    
    # On garde la logique : tout ce qui est avant le premier tiret
    gene_name = name_no_ext.split('-')[0]         # ex: "gene"

    print(f"Traitement de '{filename}' (Gène identifié : {gene_name})...")

    # 2. Ouverture des fichiers
    with open(output_path, 'w', newline='', encoding='utf-8') as f_out:
        writer = csv.writer(f_out)
        
        try:
            with open(input_path, 'r', encoding='utf-8') as f_in:
                for line in f_in:
                    line = line.strip()
                    if not line: continue 

                    if ':' in line:
                        entry_part, ids_part = line.split(':', 1)
                        
                        entry_name = entry_part.strip()
                        ids = [x.strip() for x in ids_part.split(',') if x.strip()]
                        
                        # Col 0: gene, Col 1: entrée, Col 2+: ids
                        row = [gene_name, entry_name] + ids
                        writer.writerow(row)
            
            print(f"Succès ! Fichier créé : {output_path}")

        except FileNotFoundError:
            print(f"Erreur : Le fichier '{input_path}' n'existe pas.")

if __name__ == "__main__":
    # Vérification qu'on a bien donné les arguments dans le terminal
    if len(sys.argv) < 3:
        print("Usage : python convert_one.py <fichier_entree.all> <fichier_sortie.csv>")
    else:
        input_file = sys.argv[1]
        output_file = sys.argv[2]
        process_single_file(input_file, output_file)