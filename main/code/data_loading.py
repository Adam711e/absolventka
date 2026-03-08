import os
import numpy as np

def build_and_save_matrices(raw_dir="../data/raw", out_dir="../data/processed"):
    metylation_data = []
    with open(os.path.join(raw_dir, "data_methylation_promoters_rrbs.txt"), "r") as f:
        for line in f:
            gene = line.strip().split('\t')
            metylation_data.append(gene)

    all_gene_names = [gene[0] for gene in metylation_data[1:]]  
    methylation_dict = {}
    mapping = {}
    i = 0
    for individual in metylation_data[0]:
        mapping[i] = individual
        methylation_dict[individual] = []
        i += 1

    for gene in metylation_data[1:]:
        i = 0
        for value in gene:
            if value == "NA":
                value = "0"

            methylation_dict[mapping[i]].append(value)
            i += 1

    # labels
    label_dictionary = {}
    with open(os.path.join(raw_dir, "data_clinical_patient.txt"), "r") as f:
        i = 0
        for line in f:
            patient = line.strip().split('\t')
            if i > 4 and patient[0].startswith("MB"):
                if patient[15] not in ["", "NC", "Normal"]:
                    subtype_map = {"LumA":0, "LumB":1, "Her2":2, "Basal":3, "claudin-low":4}
                    label_dictionary[patient[0]] = subtype_map.get(patient[15], -1)
            else:
                i += 1

    # common individuals
    common_ids = sorted(set(methylation_dict) & set(label_dictionary))
    
    # create numpy arrays
    X_meth = np.array([methylation_dict[pid] for pid in common_ids], dtype=np.float32)
    y = np.array([label_dictionary[pid] for pid in common_ids], dtype=np.int8)

    # save them
    np.save(os.path.join(out_dir, "X_meth.npy"), X_meth)
    np.save(os.path.join(out_dir, "y_labels.npy"), y)
    np.save(os.path.join(out_dir, "gene_names.npy"), np.array(all_gene_names))
    
    print(f"✅ Matrices created and saved")

def load_created(out_dir="../data/processed"):
    X_meth = np.load(os.path.join(out_dir, "X_meth.npy"))
    y = np.load(os.path.join(out_dir, "y_labels.npy"))
    gene_names = np.load(os.path.join(out_dir, "gene_names.npy"))
    print(f"✅ Matrices loaded")
    return X_meth, y, gene_names
