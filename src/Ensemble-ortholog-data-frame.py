# This parses ortholog data from Ensembl on a gene with a given target species (like humans). Specifically, this code retrieves orthologous genes for a selected reference gene from Ensembl. It then extracts their species, identifiers, orthology types, and protein sequences, and organizes the results into a Pandas dataframe for comparative evolutionary analysis.
# Cell 1
---
import requests
# Fetch data from the Ensembl database and check its status code
base_url = "https://rest.ensembl.org"
# Identify humans as the target species (we will be looking at orthologs of the Trace amine associated receptor 1 (TAAR1) gene in this example)
species_name = "homo_sapiens"
gene_name = "TAAR1"

url = f"{base_url}/homology/symbol/{species_name}/{gene_name}"

params = {
    "type": "orthologues",
    "format": "full",
    "sequence": "protein"
}

response = requests.get(
    url,
    params=params,
    headers={"Content-Type": "application/json"}
)

print("Status code:", response.status_code)

data = response.json()

print(data.keys())

# Output: 
# Status code: 200 (available for analysis)
# dict_keys(['data'])
---
# Cell 2:
---
import pandas as pd
homologies = data["data"][0]["homologies"]

ortholog_results = []
# Identify target parameters for the table
for item in homologies:

    target = item["target"]

    ortholog_results.append({
        "Gene": gene_name,
        "Species": target["species"],
        "Ensembl_ID": target["id"],
        "Orthology_Type": item["type"],
        "Percent_Identity": target.get("perc_id"),
        "Protein_Sequence": target.get("align_seq")
    })
# Create a table with the ortholog results using a Pandas dataframe
ortholog_df = pd.DataFrame(ortholog_results)
# Displays the table
display(ortholog_df)
