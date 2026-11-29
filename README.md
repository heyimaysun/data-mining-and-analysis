# Data Mining and Analysis

<<<<<<< HEAD
This project explores fundamental data mining and machine learning techniques using two well-known datasets: the Iris dataset and the Heart Disease dataset.

The project covers data exploration, visualization, preprocessing, clustering, classification, and model evaluation using Python.

## Project Overview

### 1. Exploratory Data Analysis (EDA)
- Exploring dataset structures and statistical properties.
- Visualizing data distributions using histograms.
- Identifying relationships between features using scatter plots.
- Analyzing distributions using box plots and quantiles.

### 2. Data Preprocessing
- Identifying and handling missing values.
- Converting data into appropriate numerical formats.
- Applying Min-Max normalization.
- Preparing datasets for further analysis.

### 3. Clustering
The following unsupervised learning algorithms are explored:
- K-Means
- DBSCAN
- Agglomerative Hierarchical Clustering

Clustering performance is evaluated using:
- Silhouette Score
- Davies-Bouldin Index

Hierarchical clustering is also visualized using dendrograms.

### 4. Classification
Two supervised learning algorithms are implemented:
- Decision Tree Classifier
- Gaussian Naive Bayes

Model performance is evaluated using:
- Accuracy
- Weighted F1-Score

## Datasets

This project uses two publicly available datasets:

- **Iris Dataset:** Used for exploratory data analysis, visualization, clustering, and classification.
- **Heart Disease Dataset (Cleveland):** Used for data preprocessing and handling missing values.

The datasets are obtained from the UCI Machine Learning Repository.

## Technologies and Libraries

- Python
- Jupyter Notebook
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- SciPy

## Installation and Usage

1. Clone the repository:

   ```bash
   git clone https://github.com/YOUR-USERNAME/data-mining-and-analysis.git
   ```

2. Navigate to the project directory:

   ```bash
   cd data-mining-and-analysis
   ```

3. Install the required dependencies:
=======
A Python/Jupyter Notebook project covering exploratory data analysis, data preprocessing, clustering, and classification.

## Project Contents

```text
data-mining-and-analysis/
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   └── raw/                         # Downloaded datasets (not committed)
├── notebooks/
│   └── Data_Mining_Project.ipynb
└── scripts/
    └── download_data.py
```

## Topics Covered

### Exploratory Data Analysis — Iris
- Descriptive statistics and missing-value checks
- Histograms, scatter plots, and box plots
- Quartiles and mean comparisons
- Line plot of petal length across observations

### Data Preprocessing — Cleveland Heart Disease
- Handling `?` markers as missing values
- Numeric conversion
- Median imputation
- Min-max normalization of selected features

### Clustering — Iris
- K-Means
- DBSCAN
- Agglomerative clustering
- Hierarchical dendrogram
- PCA visualization
- Silhouette Score and Davies-Bouldin Index

The species label is excluded from clustering inputs to avoid using the known class label in an unsupervised task.

### Classification — Iris
- Decision Tree
- Gaussian Naive Bayes
- Accuracy and weighted F1-Score

## Requirements

- Python 3.9+
- Jupyter
- pandas
- numpy
- matplotlib
- seaborn
- scikit-learn
- scipy

## Setup and Run

1. Clone this repository:

   ```bash
   git clone https://github.com/YOUR-USERNAME/data-mining-and-analysis.git
   cd data-mining-and-analysis
   ```

2. (Optional but recommended) Create and activate a virtual environment.

3. Install dependencies:
>>>>>>> ebf0f08 (Initial commit: add data mining project)

   ```bash
   pip install -r requirements.txt
   ```

4. Download the datasets:

   ```bash
   python scripts/download_data.py
   ```

<<<<<<< HEAD
5. Open the Jupyter Notebook:
=======
5. Start Jupyter:
>>>>>>> ebf0f08 (Initial commit: add data mining project)

   ```bash
   jupyter notebook
   ```

<<<<<<< HEAD
## Acknowledgments

The datasets used in this project are publicly available through the UCI Machine Learning Repository.

Please refer to the original dataset pages for their respective citations and licensing information.# data-mining-and-analysis
=======
6. Open `notebooks/Data_Mining_Project.ipynb` and run the cells from top to bottom.

## Datasets and Attribution

The project uses:
- **Iris** — UCI Machine Learning Repository.
- **Heart Disease (Cleveland subset)** — UCI Machine Learning Repository.

The download script retrieves the original public dataset files and writes normalized CSV copies to `data/raw/`. Please consult the UCI dataset pages for citation and licensing details before redistributing dataset copies.

- Iris: https://archive.ics.uci.edu/dataset/53/iris
- Heart Disease: https://archive.ics.uci.edu/dataset/45/heart+disease

## Notes

- Dataset files are downloaded locally and are excluded from Git using `.gitignore`.
- The notebook expects to be run from the repository root or its `notebooks/` directory.
- Clustering results can vary with algorithm parameters and feature scaling.
>>>>>>> ebf0f08 (Initial commit: add data mining project)
