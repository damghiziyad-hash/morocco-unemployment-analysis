# 🇲🇦 Morocco Unemployment Analysis (2017–2025)

### Analyse de l'évolution du chômage au Maroc selon les provinces, préfectures et milieux de résidence





\


---

## 📌 1. Présentation du projet

Le chômage représente un enjeu économique et social majeur au Maroc. Son évolution peut varier considérablement selon les régions, les provinces et les milieux de résidence.

Ce projet consiste à réaliser une analyse exploratoire des données (EDA) du taux de chômage au Maroc sur la période **2017–2025**, en utilisant des données provenant du Haut-Commissariat au Plan (HCP).

L'objectif est d'étudier les tendances du chômage, de comparer les milieux urbain et rural et d'identifier les provinces et préfectures les plus touchées.

Ce travail s'inscrit dans une démarche de Data Analysis, depuis la préparation des données jusqu'à l'interprétation des résultats.

## 🎯 2. Problématique

**Comment le taux de chômage a-t-il évolué au Maroc entre 2017 et 2025, et quelles différences observe-t-on entre les provinces et préfectures ainsi qu'entre les milieux urbain et rural ?**

### Questions secondaires

1. Comment le taux de chômage a-t-il évolué entre 2017 et 2025 ?
2. Le chômage est-il plus élevé en milieu urbain ou rural ?
3. Quelles sont les provinces et préfectures les plus touchées ?
4. Quelles sont les provinces qui ont enregistré les plus fortes augmentations du chômage ?
5. Quelles provinces ont connu les diminutions les plus importantes ?
6. Existe-t-il des disparités importantes entre les territoires marocains ?

## 📊 3. Source et description des données

Les données utilisées dans ce projet proviennent du :

**Haut-Commissariat au Plan (HCP) – Maroc**

Indicateur étudié :

*Taux de chômage selon les provinces/préfectures et le milieu.*

### Informations sur le dataset

| Élément                 | Description               |
| ----------------------- | ------------------------- |
| Source                  | Haut-Commissariat au Plan |
| Pays                    | Maroc                     |
| Période                 | 2017–2025                 |
| Indicateur              | Taux de chômage           |
| Couverture géographique | 71 provinces/préfectures  |
| Milieux                 | National, Urbain, Rural   |
| Format initial          | Excel                     |
| Fichier                 | `i_imt_txch_02_data.xlsx` |

### Principales variables

- **Provinces/Préfectures :** nom de la province ou préfecture concernée.
- **Milieu :** catégorie géographique (National, Urbain ou Rural).
- **2017 à 2025 :** taux de chômage correspondant à chaque année.

Les taux de chômage sont exprimés en pourcentage (%).

## 🛠️ 4. Technologies et bibliothèques utilisées

Le projet a été réalisé avec Python et plusieurs bibliothèques dédiées à l'analyse de données.

| Technologie      | Utilisation                           |
| ---------------- | ------------------------------------- |
| Python           | Langage de programmation              |
| Pandas           | Manipulation et nettoyage des données |
| NumPy            | Calculs numériques                    |
| Matplotlib       | Création des visualisations           |
| Seaborn          | Visualisation statistique             |
| Scikit-learn     | Imputation et évaluation des modèles  |
| Jupyter Notebook | Environnement de travail              |

## 🔄 5. Méthodologie

Le projet suit plusieurs étapes organisées.

### Étape 1 – Chargement des données

- Importation du fichier Excel.
- Chargement des données dans un DataFrame Pandas.
- Vérification des premières lignes.
- Identification des dimensions du dataset.

### Étape 2 – Exploration initiale

Une première exploration a permis de comprendre la structure des données.

Les opérations réalisées comprennent :

- Analyse des types de variables.
- Vérification des dimensions.
- Identification des variables catégorielles et numériques.
- Analyse des statistiques descriptives.
- Identification des valeurs manquantes.

### Étape 3 – Nettoyage des données

Cette étape vise à améliorer la qualité des données avant leur analyse.

Les opérations effectuées :

- Conversion des colonnes annuelles en valeurs numériques.
- Transformation des valeurs manquantes représentées par `-` en `NaN`.
- Vérification des doublons et de la cohérence des données.
- Analyse des valeurs aberrantes.

Les valeurs aberrantes détectées ont été examinées afin de déterminer si elles représentaient des erreurs ou des observations plausibles.

Les valeurs jugées plausibles ont été conservées.

### Étape 4 – Traitement des valeurs manquantes

L'analyse des valeurs manquantes a montré que plusieurs années contenaient une proportion importante de données absentes.

Deux approches ont été utilisées :

**1. Imputation par la médiane**

Pour les années 2020 à 2025, les valeurs manquantes ont été remplacées par la médiane calculée selon le milieu de résidence.

Cette méthode permet de conserver les différences entre les catégories National, Urbain et Rural.

**2. Imputation par Machine Learning**

Pour les années 2017, 2018 et 2019, une approche basée sur la régression linéaire a été utilisée.

Les variables explicatives comprennent notamment :

- Les autres années disponibles.
- Le milieu de résidence.
- La province ou préfecture.

Les variables catégorielles ont été transformées à l'aide du One-Hot Encoding.

Les performances des modèles ont été évaluées sur des observations connues mises temporairement de côté.

### Étape 5 – Encodage des variables catégorielles

La méthode One-Hot Encoding a été utilisée pour transformer les variables catégorielles en variables numériques.

Les variables concernées :

- `Milieu`
- `Provinces/Préfectures`

L'option `drop_first=True` a été utilisée afin d'éviter la multicolinéarité parfaite liée aux variables indicatrices dans les modèles avec constante.

### Étape 6 – Validation des modèles d'imputation

Les modèles ont été évalués avec trois indicateurs :

- **MAE (Mean Absolute Error) :** mesure l'erreur absolue moyenne entre les valeurs réelles et prédites.
- **MSE (Mean Squared Error) :** mesure la moyenne des erreurs au carré.
- **R² (Coefficient de détermination) :** mesure la capacité du modèle à expliquer la variabilité des valeurs observées.

Les résultats obtenus :

| Année |    MAE |    MSE |     R² |
| ----- | -----: | -----: | -----: |
| 2017  | 1.6581 | 4.3134 | 0.8940 |
| 2018  | 1.0014 | 1.7847 | 0.9353 |
| 2019  | 0.8926 | 1.7958 | 0.9197 |

Ces résultats indiquent que les modèles ont obtenu de bonnes performances sur les observations de validation.

### Étape 7 – Analyse exploratoire des données (EDA)

Après le nettoyage et le traitement des valeurs manquantes, plusieurs analyses ont été réalisées.

#### 7.1 Évolution du chômage entre 2017 et 2025

Une visualisation sous forme de graphique linéaire permet d'observer l'évolution annuelle du taux moyen de chômage.

Principales observations :

- Diminution du taux moyen entre 2017 et 2019.
- Augmentation importante entre 2019 et 2021.
- Légère diminution en 2022.
- Nouvelle augmentation jusqu'en 2024.
- Légère baisse en 2025.

Le taux moyen calculé à partir des provinces atteint environ 13,30 % en 2024, contre 9,08 % en 2019.

#### 7.2 Comparaison entre milieu urbain et rural

Une comparaison des taux moyens selon le milieu de résidence a été réalisée.

Principales observations :

- Le chômage est systématiquement plus élevé en milieu urbain.
- Le milieu rural présente des taux de chômage plus faibles.
- Les deux milieux connaissent des évolutions au fil des années.
- L'écart entre les deux milieux reste important sur la période étudiée.

Cette analyse met en évidence les différences entre les territoires urbains et ruraux.

#### 7.3 Classement des provinces les plus et les moins touchées

Un classement basé sur la moyenne des taux de chômage entre 2017 et 2025 a été réalisé.

Les dix provinces les plus touchées comprennent notamment :

- Laâyoune.
- Guelmim.
- Oujda-Angad.
- Tan-Tan.
- Jerada.
- Meknès.
- Taourirt.
- Berkane.
- Nador.
- Casablanca.

Les dix provinces présentant les taux moyens les plus faibles comprennent notamment :

- Taounate.
- Essaouira.
- Al Haouz.
- Rehamna.
- Chefchaouen.
- Chichaoua.
- Settat.
- Ouezzane.
- Sidi Bennour.
- Taza.

Cette comparaison révèle des disparités territoriales importantes.

#### 7.4 Évolution du chômage par province entre 2017 et 2025

Une dernière analyse a été réalisée afin d'identifier les provinces ayant enregistré les plus fortes augmentations et diminutions du chômage.

La variation est calculée selon la formule :

**Variation = Taux de chômage en 2025 − Taux de chômage en 2017**

Les variations sont exprimées en points de pourcentage.

Principales observations :

**Plus fortes augmentations :**

- Laâyoune : environ +20,7 points.
- Es-Semara : environ +19,1 points.
- Sefrou : environ +8,4 points.
- Béni Mellal : environ +7,9 points.
- Nador : environ +7,7 points.

**Plus fortes diminutions :**

- Youssoufia : environ −9,8 points.
- Safi : environ −3,3 points.
- Rabat : environ −2,4 points.
- Mohammedia : environ −1,9 point.
- Sidi Slimane : environ −1,9 point.

Cette analyse montre que l'évolution du chômage varie fortement selon les provinces et préfectures.

## 📈 6. Principaux résultats

L'analyse permet de dégager plusieurs constats :

1. Le chômage moyen calculé à partir des taux provinciaux a connu une évolution variable entre 2017 et 2025.
2. Le milieu urbain présente des taux moyens de chômage supérieurs à ceux du milieu rural.
3. Des différences importantes existent entre les provinces et préfectures.
4. Certaines provinces, notamment Laâyoune et Es-Semara, présentent de fortes augmentations entre 2017 et 2025.
5. Youssoufia présente la diminution la plus importante parmi les provinces étudiées.

Dans l'ensemble, les résultats montrent que le chômage constitue un phénomène qui évolue différemment selon les territoires.

## ⚠️ 7. Limites de l'analyse

Quelques limites doivent être prises en considération lors de l'interprétation des résultats.

**1. Valeurs manquantes**

Certaines observations ont été estimées à l'aide de méthodes d'imputation. Les valeurs imputées ne représentent donc pas nécessairement les valeurs réellement observées.

**2. Moyennes non pondérées**

Les moyennes calculées à partir des taux provinciaux sont des moyennes arithmétiques simples. Elles ne prennent pas en compte la taille de la population active de chaque province.

Elles ne doivent donc pas être interprétées comme les taux officiels nationaux ou régionaux pondérés.

**3. Imputation rétrospective**

Les modèles d'imputation utilisent des données d'autres années pour estimer les valeurs manquantes. Pour les années 2017 à 2019, cela implique notamment l'utilisation d'informations provenant d'années ultérieures.

Il s'agit d'une estimation rétrospective et non d'une prévision.

**4. Limites des modèles**

Les performances obtenues lors de la validation ne garantissent pas que toutes les valeurs imputées soient exactes.

Les résultats doivent donc être interprétés avec prudence.

## 🏁 8. Conclusion générale

Ce projet a permis d'étudier l'évolution du chômage au Maroc entre 2017 et 2025 à travers une analyse des données du Haut-Commissariat au Plan.

Les différentes étapes de préparation et d'exploration ont permis de mettre en évidence plusieurs tendances importantes, notamment la différence entre les milieux urbain et rural et les disparités observées entre les provinces et préfectures.

L'analyse montre que le chômage ne suit pas une évolution uniforme sur l'ensemble du territoire marocain. Certaines provinces connaissent des augmentations importantes, tandis que d'autres enregistrent des diminutions.

Ce projet a également permis de mettre en pratique plusieurs compétences en Data Analysis, notamment le nettoyage des données, le traitement des valeurs manquantes, l'encodage des variables catégorielles, l'évaluation de modèles de Machine Learning et la visualisation statistique.

## 📂 9. Structure du projet

Exemple de structure recommandée :

```text
morocco-unemployment-analysis/
│
├── data/
│   ├── raw/
│   │   └── i_imt_txch_02_data.xlsx
│   │
│   └── processed/
│       └── dataset_cleaned.xlsx
│
├── notebooks/
│   └── unemployment_analysis.ipynb
│
├── README.md
│
└── requirements.txt
```

*Cette structure est indicative : adapte les noms des dossiers et fichiers à l'organisation réelle de ton repository.*

## 🚀 10. Installation et utilisation

### Prérequis

- Python 3.x
- Jupyter Notebook ou JupyterLab
- Git

### Cloner le repository

```bash
git clone https://github.com/USERNAME/morocco-unemployment-analysis.git
```

### Accéder au projet

```bash
cd morocco-unemployment-analysis
```

### Installer les dépendances

Si le fichier `requirements.txt` est disponible :

```bash
pip install -r requirements.txt
```

### Lancer Jupyter Notebook

```bash
jupyter notebook
```

Ouvrir ensuite le notebook d'analyse et exécuter les cellules dans l'ordre.

## 📚 11. Compétences développées

Ce projet m'a permis de développer et de mettre en pratique les compétences suivantes :

- Data Collection and Exploration.
- Data Cleaning and Preprocessing.
- Missing Data Analysis.
- Statistical Analysis.
- Exploratory Data Analysis (EDA).
- One-Hot Encoding.
- Linear Regression.
- Model Evaluation (MAE, MSE, R²).
- Data Visualization.
- Data Interpretation.
- Python for Data Analysis.

## 👨‍💻 12. Auteur

**Ziyad Damghi**

Étudiant en  en IA (Data Analyst) , intéressé par la Data Science, l'analyse de données et l'intelligence artificielle.

Ce projet a été réalisé dans le cadre de mon apprentissage pratique de Python et de la Data Analysis.

---

⭐ Si ce projet vous intéresse, n'hésitez pas à consulter le notebook et à explorer les différentes analyses.

**Source des données :** Haut-Commissariat au Plan (HCP) – Royaume du Maroc.
