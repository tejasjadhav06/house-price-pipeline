import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

df = pd.read_csv("data/houses.csv").drop_duplicates()

target = "price"
cat_cols = ["driveway", "recroom", "fullbase", "gashw", "airco", "prefarea"]
num_cols = ["lotsize", "bedrooms", "bathrms", "stories", "garagepl"]

X = df[num_cols + cat_cols]
y = df[target]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

preprocessor = ColumnTransformer(
    transformers=[
        ("num", "passthrough", num_cols),
        ("cat", OneHotEncoder(drop="if_binary", handle_unknown="ignore"), cat_cols),
    ]
)

model = Pipeline([
    ("prep", preprocessor),
    ("reg", Ridge(alpha=1.0)),
])

model.fit(X_train, y_train)
preds = model.predict(X_test)

print(f"MAE={mean_absolute_error(y_test, preds):,.2f} R2={r2_score(y_test, preds):.4f}")
for row, actual, pred in zip(
    X_test.head(5).to_dict(orient="records"),
    y_test.head(5),
    preds[:5],
):
    print(f"actual={actual:,.2f} predicted={pred:,.2f} input={row}")
