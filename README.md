# 🛡️ Détection de fraude par abonnement dans les télécommunications

> **Projet de fin d'études** : analyse et détection des fraudes dans les transactions financières des télécommunications, plus précisément la fraude par abonnement, grâce au Machine Learning. Le modèle est intégré dans une application web **Django**.

---

## 🎯 Problématique

- Qu'est-ce que la **fraude par abonnement** ? Un fraudeur souscrit à un service sous une fausse identité, ou avec l'intention de ne jamais payer.
- Quel type d'apprentissage automatique, et quel algorithme, conviennent le mieux pour **repérer une activité suspecte** ?
- Comment **intégrer cette solution dans une interface graphique** utilisable par un administrateur ?

Il s'agit d'un problème d'**apprentissage supervisé** de type **classification binaire** : activité frauduleuse ou non.

---

## 🗂️ Données

Les données décrivent l'**historique des abonnés** d'un service de télécommunications. Chaque abonné est décrit par :

- son identité et ses coordonnées : nom, adresse, e-mail, numéro de téléphone ;
- son activité : SMS envoyés, dernière connexion ;
- son compte : solde, type d'abonnement ou de forfait ;
- la **variable cible** `Activité_Suspecte` (True / False).

---

## ⚙️ Démarche Machine Learning

```
Collecte ──► Analyse exploratoire (EDA) ──► Prétraitement ──► Entraînement ──► Évaluation ──► Déploiement
```

### 1. Nettoyage des données
- Normalisation des numéros de téléphone, qui étaient écrits dans des formats différents.
- Conversion des dates de dernière connexion et extraction de l'année et du mois.

### 2. Analyse exploratoire
- Répartition des abonnés entre activité frauduleuse et non frauduleuse.
- Étude des variables temporelles et des corrélations.

### 3. Prétraitement
- **Encodage des variables catégorielles** : One-hot encoding et Label encoding (par exemple, le domaine de l'e-mail : `.org`, `.com`, `.net`).
- **Normalisation** avec `StandardScaler` (moyenne 0, écart-type 1).
- **Création de nouvelles variables.**
- **Réduction de dimensionnalité.**

### 4. Division des données
- **70 %** pour l'entraînement, **30 %** pour le test.

### 5. Modèles comparés
Support Vector Classifier · K-Nearest Neighbors · Artificial Neural Network · Gaussian Naive Bayes · Random Forest · Decision Tree · Logistic Regression

---

## 📊 Résultats

| Modèle | Accuracy | Précision | Recall | F1-score |
|---|:---:|:---:|:---:|:---:|
| SVC | 0.92 | 0.86 | 0.83 | 0.93 |
| KNN | 0.88 | 0.80 | 0.76 | 0.86 |
| ANN | 0.94 | 0.90 | 0.86 | 0.92 |
| **Naive Bayes** | **0.95** | **0.91** | **0.88** | **0.94** |
| Random Forest | 0.93 | 0.89 | 0.85 | 0.92 |
| Decision Tree | 0.88 | 0.82 | 0.88 | 0.85 |
| Logistic Regression | 0.93 | 0.89 | 0.85 | 0.92 |

**Modèle retenu : Decision Tree**, choisi pour son interprétabilité : on peut suivre chaque règle de décision (solde du compte, type de forfait…) qui conduit à classer un abonné comme suspect.

---

## 🖥️ Application web

L'application est développée avec **Django**, qui suit l'architecture **MVT** (Model – View – Template), une variante du modèle MVC.

### Fonctionnalités
- 👤 **Création de compte** et **authentification**
- 📤 **Importation des données** des abonnés
- 🔮 **Prédiction** des abonnés frauduleux grâce au modèle entraîné
- 📋 **Consultation des résultats** de détection

### Acteurs
- **Client** : crée un compte, s'authentifie, importe des données, consulte les prédictions.
- **Administrateur** : gère les utilisateurs (ajout, modification, suppression).
- **Système prédictif** : produit les résultats de détection.

### Conception
La conception a été modélisée avec **UML** (diagrammes de cas d'utilisation, de séquence et de classes) et **BPMN** (processus Machine Learning et prétraitement).

---

## 🛠️ Technologies

| Domaine | Outils |
|---|---|
| **Back end** | Python, Django |
| **Front end** | HTML, CSS, JavaScript |
| **Machine Learning** | Scikit-learn, Pandas, Jupyter, Anaconda |

---

## 🚀 Installation et lancement

```bash
# 1. Cloner le dépôt
git clone https://github.com/<votre-compte>/<nom-du-depot>.git
cd <nom-du-depot>

# 2. Installer les dépendances
pip install -r requirements.txt

# 3. Appliquer les migrations et lancer le serveur
python manage.py migrate
python manage.py runserver
```

Ouvrez ensuite **http://127.0.0.1:8000** dans votre navigateur.

---

## 🔮 Perspectives
- Gérer le déséquilibre des classes (SMOTE, pondération des classes).
- Mettre en place une détection en temps réel.
- Ajouter un tableau de bord de suivi des fraudes.

---

## 👥 Équipe

- **Yousra Najjat**
- **Kamal El Haghag**
- **Anouar El Gorch**

**Encadrement :** Pr. Marzak Abdelaziz (encadrant), Mr. Elouatili Reda, Mme Ezzahoui Ibtissam, Mme Mihrab Fadwa, Mme Tarsi Mariame (co-encadrants)

Faculté des Sciences Ben M'Sick, Université Hassan II de Casablanca, département Mathématiques & Informatique
