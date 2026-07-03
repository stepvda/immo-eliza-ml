# -*- coding: utf-8 -*-
"""Render real project Python snippets to themed PNGs (Pygments + Menlo)."""
import os
from pygments import highlight
from pygments.lexers import PythonLexer
from pygments.formatters import ImageFormatter
from pygments.style import Style
from pygments.token import (Keyword, Name, Comment, String, Number,
                            Operator, Punctuation, Text)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets_v2")
os.makedirs(OUT, exist_ok=True)


class ImmoStyle(Style):
    background_color = "#0F141C"
    styles = {
        Text:            "#E8EAED",
        Comment:         "italic #6E7A8C",
        Keyword:         "bold #F2B035",
        Keyword.Constant:"#C792EA",
        Name:            "#E8EAED",
        Name.Function:   "#3FB6A8",
        Name.Class:      "#3FB6A8",
        Name.Builtin:    "#F2B035",
        Name.Builtin.Pseudo: "#F2B035",
        String:          "#5BD6A6",
        String.Doc:      "#5BD6A6",
        Number:          "#C792EA",
        Operator:        "#9AA4B2",
        Operator.Word:   "bold #F2B035",
        Punctuation:     "#9AA4B2",
    }


SNIPPETS = {
"problem_xy": '''# regression: the target is a continuous number
X = df[FEATURE_COLUMNS]      # the 29 input features
y = df["price"]             # euros -- what we predict''',

"split": '''from sklearn.model_selection import train_test_split

train_df, test_df = train_test_split(
    cleaned, test_size=0.20, random_state=42)
# fit on train ONLY; score on test exactly once''',

"biasvar": '''pipeline.fit(X_train, y_train)

train_r2 = pipeline.score(X_train, y_train)  # optimistic
test_r2  = pipeline.score(X_test,  y_test)   # honest
# a big train-test gap  =>  overfitting''',

"metrics": '''from sklearn.metrics import (r2_score,
    mean_absolute_error, root_mean_squared_error)

preds = pipeline.predict(X_test)
r2   = r2_score(y_test, preds)             # variance explained
mae  = mean_absolute_error(y_test, preds)  # euros, avg miss
rmse = root_mean_squared_error(y_test, preds)''',

"pipeline_build": '''Pipeline([
    ("preprocessor", build_preprocessor()),
    ("model", XGBRegressor(...))])
# ONE object: fit() and predict() run every step''',

"clean": '''df["price"] = pd.to_numeric(df["price"], errors="coerce")
df = df[df["price"].notna()]
df = df[(df["price"] >= floor) & (df["price"] <= ceil)]
# 0 m2, bad build years, >15 rooms -> NaN (imputer fixes)''',

"leakage": '''# price_per_sqm = price / surface  ->  DROP (target leak!)

# percentile trim on the TRAIN split ONLY:
low, high = train_df["price"].quantile([0.01, 0.99])
train_df  = train_df[(train_df["price"] >= low) &
                     (train_df["price"] <= high)]''',

"preprocessor": '''numeric_pipe = Pipeline([
    ("impute", SimpleImputer(strategy="median")),
    ("scale",  StandardScaler())])
categorical_pipe = Pipeline([
    ("impute", SimpleImputer(strategy="constant",
                             fill_value="missing")),
    ("onehot", OneHotEncoder(handle_unknown="ignore"))])''',

"linear": '''from sklearn.linear_model import LinearRegression

model = LinearRegression()
model.fit(X_train, y_train)
model.coef_        # one weight (beta) per feature
model.intercept_   # beta_0''',

"tree": '''from sklearn.tree import DecisionTreeRegressor

DecisionTreeRegressor(random_state=42)
# tuning caps the growth so it cannot memorise:
#   max_depth, min_samples_leaf, min_samples_split''',

"forest": '''from sklearn.ensemble import RandomForestRegressor

RandomForestRegressor(
    n_estimators=300,     # 300 bootstrapped trees
    max_depth=22, min_samples_leaf=2,
    n_jobs=-1, random_state=42)''',

"xgboost": '''from xgboost import XGBRegressor

XGBRegressor(
    n_estimators=400, learning_rate=0.05, max_depth=6,
    subsample=0.9, colsample_bytree=0.9,
    random_state=42)''',

"train": '''pipeline = joblib.load(untrained_path)
pipeline.fit(X, y)                 # learns preprocess + model
joblib.dump(pipeline, out_path, compress=3)''',

"evaluate": '''def score_model(pipeline, X, y):
    preds = pipeline.predict(X)
    return {"r2":   r2_score(y, preds),
            "mae":  mean_absolute_error(y, preds),
            "rmse": root_mean_squared_error(y, preds)}''',

"tune": '''search = RandomizedSearchCV(
    pipeline, param_distributions=space,
    n_iter=40, cv=4, scoring="r2", n_jobs=-1)
search.fit(X_train, y_train)   # test set never touched
best = search.best_estimator_''',

"predict": '''df = pd.read_csv("dummy_sale_properties.csv")
X  = df[FEATURE_COLUMNS]        # raw features, NO price
estimate = model.predict(X)     # cleaning + encoding inside''',
}


def render(key, code):
    fmt = ImageFormatter(font_name="Menlo", font_size=32, style=ImmoStyle,
                         line_numbers=False, line_pad=10, image_pad=26)
    png = highlight(code, PythonLexer(), fmt)
    path = os.path.join(OUT, f"code_{key}.png")
    with open(path, "wb") as f:
        f.write(png)
    return path


if __name__ == "__main__":
    for k, c in SNIPPETS.items():
        render(k, c)
        print("  code_", k, sep="")
    print(f"done. {len(SNIPPETS)} code snippets -> {OUT}")
