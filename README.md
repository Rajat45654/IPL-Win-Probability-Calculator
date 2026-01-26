# IPL Win Probability Predictor

A machine learning project that predicts the win probability for Indian Premier League (IPL) cricket teams during live matches based on real-time match statistics.

## 🚀 Demo
Live working Model: https://ipl-win-probcalc.streamlit.app/

## Features

- **Real-time Win Prediction**: Predict match outcomes at any point during the second innings
- **Feature Engineering**: Incorporates key cricket metrics like:
  - Current run rate (CRR)
  - Required run rate (RRR)
  - Remaining runs needed
  - Balls remaining
  - Wickets remaining
  - Team, venue, and matchup information

- **Machine Learning Model**: Trained on historical IPL match data using Random Forest Classifier
- **High Accuracy**: Achieves strong predictive performance on test data
- **Team Normalization**: Handles historical team name changes (e.g., Delhi Daredevils → Delhi Capitals)

## 📂 Dataset

The model was trained on the [IPL DataSet](https://www.kaggle.com/datasets/ramjidoolla/ipl-data-set).

## Project Structure

```
├── matches.csv                    # Historical IPL match data
├── deliveries.csv                 # Ball-by-ball delivery data
├── updated_ipl_win_prob.ipynb    # Main analysis and model training notebook
├── pipe.pkl                       # Serialized trained model
└── README.md                      # This file
```

## Data

The project uses two datasets:

- **matches.csv**: Match-level information including teams, winner, venue, and match conditions
- **deliveries.csv**: Ball-by-ball data with runs, wickets, and other delivery details

## Getting Started

### Prerequisites

- Python 3.8+
- Required packages:
  - pandas
  - numpy
  - scikit-learn
  - jupyter (for notebook exploration)

### Installation

1. Clone the repository:
```bash
git clone <https://github.com/Rajat45654/IPL-Win-Probability-Calculator>
cd IPL-win-prob
```

2. Create a virtual environment (optional but recommended):
```bash
python -m venv env
source env/Scripts/activate  # On Windows: env\Scripts\activate
```

3. Install dependencies:
```bash
pip install pandas numpy scikit-learn jupyter
```

### Usage

#### Option 1: Run the Jupyter Notebook

Open and run the `updated_ipl_win_prob.ipynb` notebook to:
- Load and explore the cricket data
- Preprocess and engineer features
- Train the Random Forest model
- Evaluate model performance

```bash
jupyter notebook updated_ipl_win_prob.ipynb
```

#### Option 2: Use the Pre-trained Model

```python
import pickle
import pandas as pd

# Load the trained model
model = pickle.load(open('pipe.pkl', 'rb'))

# Create a prediction with match features
match_data = pd.DataFrame({
    'batting_team': ['Mumbai Indians'],
    'bowling_team': ['Royal Challengers Bangalore'],
    'city': ['Mumbai'],
    'left_runs': [45],
    'balls_left': [24],
    'wickets_left': [4],
    'total_runs_x': [165],
    'crr': [8.5],
    'rrr': [11.25]
})

# Get win probability
prediction = model.predict_proba(match_data)
print(f"Win probability: {prediction[0][1]:.2%}")
```

## Model Details

### Training Pipeline

1. **Data Preprocessing**: 
   - Filters to 8 core IPL teams
   - Removes matches with Duckworth-Lewis adjustments
   - Handles missing values

2. **Feature Engineering**:
   - Calculates real-time match statistics
   - Derives current and required run rates
   - Tracks cumulative runs and wickets

3. **Model Architecture**:
   - **Preprocessing**: One-hot encoding for categorical features (teams, city)
   - **Classifier**: Random Forest with 100 estimators and max depth of 20
   - **Target**: Binary classification (win/loss)

### Performance

The model achieves competitive accuracy on held-out test data. Run the notebook to see the latest metrics.

## Data Flow

```
Raw CSV Data
    ↓
Data Cleaning & Standardization
    ↓
Feature Engineering (CRR, RRR, etc.)
    ↓
Train-Test Split
    ↓
Preprocessing (One-hot encoding)
    ↓
Random Forest Training
    ↓
Model Serialization (pipe.pkl)
```

## Key Insights

- **Run Rate Dynamics**: Current and required run rates are critical predictors
- **Wickets Impact**: Remaining wickets significantly influence win probability
- **Venue Effect**: Home ground advantage and venue conditions matter
- **Team Strength**: Historical performance and team composition play important roles

## Files Explained

- **pipe3.pkl**: Alternative model checkpoint
- **updated_ipl_win_prob.ipynb**: Complete data processing and model training workflow

## Support

For questions or issues:
- Review the notebook for detailed step-by-step explanations
- Check the data source documentation for field definitions
- Verify input data format matches the training features

## License

This project uses publicly available IPL match data. Ensure compliance with data usage policies before using for commercial purposes.

## Acknowledgments

- IPL cricket data from publicly available sources
- Built using scikit-learn and pandas libraries

## Author

Rajat Malik

- **GitHub** - [@Rajat45654](https://github.com/Rajat45654)
- **LinkedIn** - [LinkedIn](https://www.linkedin.com/in/rajat-bb228a323/)
