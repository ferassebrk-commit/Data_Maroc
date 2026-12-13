![Data Maroc — Python · pandas · NumPy · Excel](readme-cover.svg)

# Data Maroc

**Comment isoler les lignes nationales dans un classeur organisé par ville ?**

Ce script lit [data_Maroc.xlsx](data_Maroc.xlsx), puis affiche dans le terminal les lignes dont la colonne `Villes` contient exactement `National`.

## De la feuille Excel au résultat

```python
df = pd.read_excel('data_Maroc.xlsx', header=1)
print(df[df['Villes'] == 'National'])
```

`header=1` désigne la deuxième ligne de la feuille. La première est donc ignorée pour nommer les colonnes. Le filtre sélectionne des lignes déjà présentes dans le fichier, sans calculer une nouvelle moyenne nationale.

## Exécuter le script

Avec Python 3 dans un environnement virtuel actif, depuis le dossier qui contient le classeur, lancer

```sh
python -m pip install pandas numpy openpyxl
python NumPy.py
```

Sur un système de fichiers insensible à la casse, si `NumPy.py` masque la bibliothèque `numpy`, renommer la copie locale du script en `analyse_maroc.py` avant de relancer `python analyse_maroc.py`.

## Explorer une autre ville

Dans [NumPy.py](NumPy.py), afficher d’abord les libellés disponibles avec `print(df['Villes'].unique())`. Remplacer ensuite `National` par un libellé de cette liste, en respectant les espaces et les majuscules.

Si la colonne `Villes` est introuvable, vérifier la ligne d’en-tête du classeur avec `print(df.columns.tolist())`.
