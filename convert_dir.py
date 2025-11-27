import sys
import os
import csv

def process_all_dir(input_dir, output_dir):
    # --- SECURITE : On crée le dossier de sortie s'il n'existe pas ---
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"Dossier de sortie créé : {output_dir}")

    # On liste les fichiers
    files = os.listdir(input_dir)
    count = 0

    for file in files:
        if file.endswith(".all"):
            input_path = os.path.join(input_dir, file)
            # Le fichier de sortie aura le même nom mais en .csv
            output_filename = os.path.splitext(file)[0] + ".csv"
            output_path = os.path.join(output_dir, output_filename)
            
            # 1. Extraction du nom du gène
            filename = os.path.basename(input_path)       
            name_no_ext = os.path.splitext(filename)[0]   
            gene_name = name_no_ext.split('-')[0]         

            # 2. Traitement
            try:
                with open(input_path, 'r', encoding='utf-8') as f_in:
                    # On prépare l'écriture tout de suite
                    with open(output_path, 'w', newline='', encoding='utf-8') as f_out:
                        writer = csv.writer(f_out)
                        
                        for line in f_in:
                            line = line.strip()
                            if not line: continue 

                            if ':' in line:
                                entry_part, ids_part = line.split(':', 1)
                                entry_name = entry_part.strip()
                                ids = [x.strip() for x in ids_part.split(',') if x.strip()]
                                
                                row = [gene_name, entry_name] + ids
                                writer.writerow(row)
                
                print(f"Traîté : {filename} -> {output_filename}")
                count += 1

            except Exception as e:
                print(f"Erreur sur le fichier '{filename}' : {e}")

    print(f"\nTerminé ! {count} fichiers ont été convertis dans '{output_dir}'.")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        # J'ai mis à jour le message d'aide car on attend des DOSSIERS maintenant
        print("Usage : python script.py <dossier_entree> <dossier_sortie>")
    else:
        input_dir = sys.argv[1]
        output_dir = sys.argv[2]
        
        # Vérification que le dossier d'entrée existe vraiment
        if os.path.isdir(input_dir):
            process_all_dir(input_dir, output_dir)
        else:
            print(f"Erreur : Le dossier d'entrée '{input_dir}' n'existe pas.")