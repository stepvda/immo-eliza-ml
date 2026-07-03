# -*- coding: utf-8 -*-
"""
deck_v2.py — v2 of the Immo Eliza explainer.

Adds, on every concept slide, a recurring four-part card:
  • IN PLAIN TERMS  — the term(s) defined in everyday language
  • THE FORMULA     — the maths, with a one-line plain reading
  • IN THE CODE     — a real snippet from the project's src/
  • VISUAL          — a diagram (when one helps)
The narration speaks the definition, reads the formula in plain terms, and
walks the code — every time. All numbers verbatim from README / eval CSV.
"""

THEME = {
    "bg": "#0E1116", "panel": "#161B22", "panel2": "#1E2430",
    "code": "#0F141C", "formula": "#141B26",
    "ink": "#E8EAED", "muted": "#9AA4B2", "accent": "#F2B035",
    "accent2": "#3FB6A8", "good": "#5BD6A6", "warn": "#E86A5B", "line": "#2A3140",
}
BRAND = "IMMO ELIZA  ·  MACHINE-LEARNING PRICE PREDICTION  ·  v2"

SLIDES = [
    # -------------------------------------------------------------- 1 TITLE
    dict(kind="title",
         eyebrow="A REGRESSION PROJECT · BELGIAN RESIDENTIAL MARKET · v2 — WITH CODE & MATHS",
         title="Pricing Belgian Property\nwith Machine Learning",
         subtitle="The complete project — now with the code, the formulas, and every term defined in plain language, step by step.",
         chips=[("4", "algorithm families"), ("2", "markets · sale + rent"),
                ("8", "trained pipelines"), ("29", "features")],
         narration=(
             "Welcome to the extended, version-two walkthrough of the Immo Eliza project — a machine-learning system that predicts the price of Belgian homes, both to buy and to rent. "
             "This edition is built for learning. On top of the full story — cleaning the data, building the pipeline, training and tuning four families of models — every concept slide now carries four things, every single time. "
             "First, the term, defined in plain everyday language. Second, the mathematical formula behind it. Third, that formula read out loud in plain terms, so the symbols actually mean something. And fourth, a real snippet of the project's own Python code, so you can see exactly how the idea becomes something that runs. "
             "Definition, formula, plain reading, and code — repeated on every step, so nothing is left as jargon. Let's begin."
         )),

    # -------------------------------------------------------------- 2 LEGEND
    dict(kind="legend",
         eyebrow="HOW TO READ THESE SLIDES",
         title="Every concept, four ways",
         legend=[
             ("IN PLAIN TERMS", "The term you need, defined in everyday language — no jargon left unexplained.", "accent"),
             ("THE FORMULA", "The mathematics behind it, with a one-line plain reading of what the symbols say.", "accent2"),
             ("IN THE CODE", "A real snippet from the project's src/ — the idea turned into Python that runs.", "good"),
             ("VISUAL", "A diagram, whenever a picture makes the idea land faster than words.", "muted"),
         ],
         keyidea="Definition → formula → plain reading → code. Repeated on every concept, on purpose.",
         narration=(
             "Here's the pattern you'll see again and again, so you know exactly where to look. "
             "The top-left box, in amber, is 'in plain terms' — the key word or words for that slide, defined the way you'd explain them to a friend. "
             "The top-right box, in teal, is 'the formula' — the actual mathematics, and directly beneath it, a plain-language reading, because a formula you can't read is just decoration. "
             "The lower-left box, in green, is 'in the code' — a genuine snippet from this project's source files, so the theory is always tied to something concrete that executes. "
             "And when a picture helps, the fourth box holds a diagram. "
             "So every concept comes to you four ways at once — a definition, a formula, a plain reading of that formula, and working code. If a term ever feels abstract, just look to the boxes; the meaning is always right there."
         )),

    # -------------------------------------------------------------- 3 PROBLEM (concept)
    dict(kind="concept",
         eyebrow="① THE PROBLEM",
         title="Two markets, one modelling question",
         terms=[("Regression", "predicting a continuous number — here, a price in euros. (If we predicted a category, that would be classification.)"),
                ("Target (y)", "the thing we want to predict; here, sale price or monthly rent.")],
         formula="regression", formula_read="y is a real number in euros — so we measure success by how many euros we miss by.",
         code="problem_xy",
         keyidea="Sale and rent share the same 29 features and the same preprocessing — only the data differs.",
         narration=(
             "Immo Eliza is a fictional agency that wants to price properties automatically. Let's start with the single most basic question: what kind of problem is this? "
             "The term is regression. In plain terms, regression means predicting a continuous number — here, a price in euros. If instead we were sorting homes into categories — will it sell, yes or no — that would be classification. But we want a number, so this is regression. "
             "The formula box makes it precise: our target, which we write as y, is a real number measured in euros. And that has a direct consequence — because the answer is a number, we judge the model by how many euros it misses by, not by a simple right-or-wrong. "
             "Now look at the code. It's just two lines: capital X holds the twenty-nine input features — the surface, the location, the energy rating — and lowercase y holds the price, the thing we're trying to predict. "
             "One more design choice: we build two separate models, one for sale and one for rent, because their price scales are completely different. But both share the exact same features and preprocessing — so we're really solving one problem twice."
         )),

    # -------------------------------------------------------------- 4 SUPERVISED (concept)
    dict(kind="concept",
         eyebrow="② FOUNDATIONS · HOW MACHINES LEARN",
         title="Supervised learning: fitting a function from examples",
         terms=[("Supervised learning", "learning from labelled examples — homes whose price we already know — to predict the price of new ones."),
                ("Generalisation", "doing well on unseen homes, not just memorising the training ones.")],
         formula="supervised", formula_read="find a function f that turns features x into a price, making the loss L — the gap between guess and truth — as small as possible.",
         code="problem_xy",
         keyidea="Learning = generalising from examples, not memorising them.",
         narration=(
             "So how does the machine actually learn a price? The term is supervised learning. In plain terms, it means we teach by example: we show the computer thousands of homes whose prices we already know — those known prices are the 'labels' — and it works out the pattern that connects a home's features to its price. "
             "The formula says it cleanly. We're looking for a function, f, that takes the features x and returns a predicted price, y-hat. And we choose the f that minimises the loss, written L — the loss is simply a measure of how far our guesses are from the true prices. Reading it in plain terms: find the function that makes the total error as small as possible. "
             "But here's the subtlety captured by the second term, generalisation. We don't want an f that just memorises the training homes; we want one that does well on tomorrow's homes, the ones it has never seen. "
             "In the code, this is the same X and y from before — features in, known prices out — and in a moment we'll hand them to a model's fit method, which performs exactly this search for the best f."
         )),

    # -------------------------------------------------------------- 5 SPLIT (concept)
    dict(kind="concept",
         eyebrow="② FOUNDATIONS · THE CARDINAL RULE",
         title="Train / test split: never grade on what you studied",
         terms=[("Train/test split", "hold back a slice of data the model never sees while learning, to test it honestly."),
                ("Data leakage", "any test information sneaking into training — it makes scores look great and mean nothing.")],
         formula="split", formula_read="80% of the data trains the model; the remaining 20% is locked away to score it — once.",
         code="split", visual="fig_split.png",
         keyidea="Split first, evaluate last — the only honest measure of real-world performance.",
         narration=(
             "Here is the single most important rule in machine learning, and this project takes it seriously. The term is the train-test split. In plain terms: you must never grade a model on the very data it studied — so you hold a slice back. "
             "The formula box shows the ratio this project uses — eighty to twenty. Reading it plainly: eighty percent of the cleaned data is used for training, where the model learns, and the remaining twenty percent is locked away as a test set, used exactly once at the very end to see how it does on genuinely new homes. "
             "The second term is data leakage — any leak of information from that test set into training. When it happens, your scores look wonderful and mean nothing. Keep that word in mind; it returns twice in this project. "
             "And the code is one call: train-test-split, with test-size zero-point-two-zero and a fixed random-state so the split is reproducible. The comment says it all — fit on the training data only, and touch the test set exactly once."
         )),

    # -------------------------------------------------------------- 6 BIAS-VARIANCE (concept)
    dict(kind="concept",
         eyebrow="② FOUNDATIONS · THE CENTRAL TRADE-OFF",
         title="Bias, variance, and the overfitting trap",
         terms=[("Underfitting (bias)", "too simple to capture the pattern — a straight line through a curve."),
                ("Overfitting (variance)", "so flexible it memorises noise, then fails on new homes.")],
         formula="biasvar", formula_read="total error splits into three parts: bias squared, variance, and irreducible noise you can never remove.",
         code="biasvar", visual="fig_biasvariance.png",
         keyidea="A big gap between train and test error is the fingerprint of overfitting.",
         narration=(
             "Every model we build lives or dies by this trade-off. Two terms. Underfitting, also called high bias, means the model is too simple to capture the real pattern — like forcing a straight line through data that clearly curves. Overfitting, or high variance, is the opposite — the model is so flexible it memorises the noise and the exact training homes, and then stumbles on new ones. "
             "The formula makes it exact. A model's expected error decomposes into three pieces: bias squared, plus variance, plus sigma-squared. Reading it in plain terms: some error comes from being systematically wrong — that's bias; some comes from being over-sensitive to the particular training sample — that's variance; and some is just irreducible noise, a floor you can never get below. Adding complexity trades bias for variance, so the best model sits at the bottom of the U-shaped total-error curve. "
             "And the code shows how we catch overfitting in practice: we score the model on the training data and on the test data. If the training score is near perfect but the test score is much lower, that gap is the unmistakable fingerprint of overfitting — and we'll catch one model doing exactly that."
         )),

    # -------------------------------------------------------------- 7 METRICS (concept, tall formula)
    dict(kind="concept", formula_tall=True,
         eyebrow="② FOUNDATIONS · MEASURING SUCCESS",
         title="R², MAE, RMSE — three honest numbers",
         terms=[("R²", "the share of price variance explained; 1.0 is perfect, 0 is no better than guessing the average."),
                ("MAE", "mean absolute error — the typical miss, in euros; every error weighted evenly."),
                ("RMSE", "root-mean-squared error — like MAE but squares first, so big misses hurt more.")],
         formula="metrics3", formula_read="R² is one minus (your errors ÷ the errors of always guessing the mean). MAE averages the sizes of the misses; RMSE squares them first, then takes the root.",
         code="metrics",
         keyidea="Because we predict euros, the head-line is R² — always shown beside the euro errors.",
         narration=(
             "When you predict a category, you can talk about accuracy. But when you predict a number, accuracy makes no sense — you're never exactly right to the euro. So regression reports three numbers, and here are all three, defined and derived. "
             "The head-line is R-squared. In plain terms, it's the share of the variation in price that the model explains — one-point-zero is perfect, zero means you're doing no better than always guessing the average. The formula reads: one, minus the sum of your squared errors, divided by the sum of squared errors you'd get from always guessing the mean price. If your errors are tiny compared to that baseline, R-squared is close to one. "
             "The mean absolute error, M-A-E, is the typical miss in euros — the formula just averages the absolute sizes of the mistakes. And the root-mean-squared error, R-M-S-E, squares the errors before averaging and then takes the square root, which makes a few huge misses count much more heavily. "
             "The code is the whole scorecard: predict on the test set, then call r2-score, mean-absolute-error, and root-mean-squared-error. Three numbers, and together they keep us honest."
         )),

    # -------------------------------------------------------------- 8 PIPELINE (concept)
    dict(kind="concept",
         eyebrow="② FOUNDATIONS · THE REUSABLE PIPELINE",
         title="One Pipeline from raw data to price",
         terms=[("Pipeline", "a single object that chains every step — clean, transform, model — with one fit() and one predict()."),
                ("ColumnTransformer", "routes each column to the right treatment: scale numbers, one-hot encode categories.")],
         formula="pipeline", formula_read="the prediction is the model applied to the preprocessed features — the two are composed into one function.",
         code="pipeline_build", visual="fig_pipeline.png",
         keyidea="Wrapping every step in a Pipeline kills leakage and keeps training and serving identical.",
         narration=(
             "Before any model, meet the idea that holds the project together: the pipeline. In plain terms, a Pipeline is a single object that chains every step — cleaning, transforming, and the model itself — behind one fit method to train it and one predict method to use it. "
             "The formula captures the structure: the prediction, y-hat, equals the model applied to the preprocessed features. Reading it plainly — preprocessing and the model are composed into one function, so raw features go in and a price comes out, with nothing in between that you have to remember to run. "
             "The second term is the ColumnTransformer, which we'll see next — it's the part that routes each column to the right treatment. "
             "Why does this matter? Two reasons, and the code shows both. First, every transform is fitted on the training data only, so no information leaks. Second, because fit and predict run the identical steps, the path your data takes in training is exactly the path a new home takes at prediction time. In fact, pricing a new house becomes a single call: pipeline-dot-predict."
         )),

    # -------------------------------------------------------------- 9 ARCHITECTURE (content reuse)
    dict(kind="content",
         eyebrow="③ THE PROJECT · ARCHITECTURE",
         title="Six scripts, run in order",
         image="fig_architecture.png",
         bullets=[("preprocessing → create → train", "Clean & split the data, build eight untrained pipelines, then fit them."),
                  ("evaluate → tune → evaluate", "Score the trained models, run a cross-validated search, then compare."),
                  ("predict", "Price twenty brand-new dummy properties with every model.")],
         keyidea="4 algorithms × 2 markets = 8 models, saved at three stages: empty, trained, tuned.",
         narration=(
             "Here's the project on disk — six small Python scripts, run in order like a recipe. "
             "Preprocessing cleans the raw listings and splits them. Create-models builds eight untrained pipelines — four algorithms, each for sale and for rent. Train-models fits them. Evaluate scores them on the held-out test set. Tune-models runs a cross-validated search for better settings. We evaluate again to compare. And predict prices brand-new homes. "
             "The arithmetic: four algorithm families, times two markets, gives eight models — saved at three stages: empty, trained on defaults, and tuned. That staged layout lets you see exactly what training did, and exactly what tuning added. Now let's open the code, starting with the data."
         )),

    # -------------------------------------------------------------- 10 CLEANING (concept)
    dict(kind="concept",
         eyebrow="③ PIPELINE · STEP 1 · CLEANING",
         title="Cleaning: taming the messy raw listings",
         terms=[("Imputation", "filling in missing values with a sensible stand-in — here, the column's median."),
                ("Domain bounds", "hard-coded sane limits; a €0 house or a €1 rent is a data-entry error, dropped.")],
         formula="median", formula_read="a missing value is replaced by the median — the middle value — of the values we did observe.",
         code="clean",
         keyidea="≈25 of 58 raw columns were over 40% missing — cleaning is where most of the work lives.",
         narration=(
             "Real scraped data is messy — here, around twenty-five of the fifty-eight raw columns were more than forty percent empty. So cleaning is where most of the work lives. Two terms anchor it. "
             "First, imputation. In plain terms, imputation means filling a missing value with a sensible stand-in rather than throwing the row away. This project uses the median — and the formula says exactly that: a missing value is replaced by the median, the middle value, of the values we actually observed. The median is used because it shrugs off outliers a mansion won't drag it around. "
             "Second, domain bounds — hard-coded sane limits on the price. A house listed at zero euros, or a rent of one euro, is simply a data-entry error, so it's dropped. Crucially these bounds are fixed constants, not learned from the data, so they're leakage-free. "
             "In the code you can see it: coerce the price to a number, drop the missing ones, keep only prices inside the floor and ceiling, and turn impossible feature values — a zero-square-metre surface, a build year in the future, more than fifteen bedrooms — into missing values, so the imputer can deal with them later."
         )),

    # -------------------------------------------------------------- 11 LEAKAGE (concept)
    dict(kind="concept",
         eyebrow="③ PIPELINE · STEP 1 · THE LEAKAGE TRAP",
         title="Two leaks — and catching them made the numbers worse",
         terms=[("Feature leakage", "a feature that secretly contains the answer — here, price_per_sqm = price ÷ surface."),
                ("Evaluation leakage", "letting the test set influence cleaning — here, trimming outliers before the split.")],
         formula="leakage", formula_read="price-per-square-metre is just price divided by surface — it hides the target, so it must be dropped.",
         code="leakage",
         keyidea="Catching leakage often makes your numbers worse — but truer. Rent R² fell from 0.80 to 0.63.",
         narration=(
             "Leakage is information sneaking into the model that it shouldn't have, and this project caught two kinds. "
             "The first term is feature leakage — a feature that secretly is the answer. The formula makes the trap obvious: price-per-square-metre equals price divided by surface. It literally contains the target we're predicting. Leave it in, and the model looks flawless while learning nothing — so it's dropped, and never used. "
             "The second term is evaluation leakage, and it's subtler. Originally, the extreme one-percent and ninety-nine-percent price tails were trimmed before the train-test split — which quietly let the test set's distribution shape the cleaning. "
             "The code shows the fix: compute those percentile cut-offs on the training split only, and trim only the training rows. And here's the honest, uncomfortable payoff — doing this dropped the head-line rent R-squared from an inflated eighty percent to a truthful sixty-three. Catching leakage often makes your numbers look worse, but it makes them real."
         )),

    # -------------------------------------------------------------- 12 FEATURE TABLE (table)
    dict(kind="table",
         eyebrow="③ PIPELINE · STEP 1 · THE FEATURE SET",
         title="29 features, three types, handled three ways",
         table=dict(header=["Type", "Count", "Handling", "Examples"],
                    rows=[["Numeric", "12", "median impute → standardise", "livable_surface · bedrooms · build_year · latitude · longitude"],
                          ["Categorical", "7", "\"missing\" category → one-hot", "property_type · province · region · epc · building_state"],
                          ["Binary", "10", "impute 0 · pass through", "terrace · garden · swimming_pool · elevator · has_parking"]]),
         keyidea="The same 29-feature contract is shared by every model and both markets.",
         narration=(
             "Here's the feature set — the twenty-nine pieces of information every model sees, identical across both markets, and they fall into three natural types. "
             "Twelve are numeric — surface, bedrooms, build year, latitude and longitude. Missing values get the median, then every column is standardised to a common scale. Seven are categorical — property type, province, region, energy label, condition. A missing value becomes its own 'missing' category, then they're one-hot encoded into yes-or-no columns. And ten are binary amenity flags — terrace, garden, pool, elevator, parking — already zero or one. "
             "Twelve plus seven plus ten — twenty-nine features, one shared contract. Every model, sale and rent alike, speaks exactly this language. The next slide shows how the code applies all three treatments at once."
         )),

    # -------------------------------------------------------------- 13 PREPROCESSOR (concept)
    dict(kind="concept",
         eyebrow="③ PIPELINE · STEP 1 · THE PREPROCESSOR",
         title="Standardise numbers, one-hot the categories",
         terms=[("Standardisation", "rescale a number to a common scale — zero mean, unit spread — so no feature dominates by its units."),
                ("One-hot encoding", "turn a category into a set of 0/1 columns, one per possible value.")],
         formula="zscore", formula_read="subtract the mean and divide by the standard deviation, so every numeric feature is measured in the same units.",
         code="preprocessor", visual="fig_columntransformer.png",
         keyidea="handle_unknown='ignore' means an unseen category at prediction time won't break the model.",
         narration=(
             "Now the transformer that turns clean features into numbers a model can use. Two terms. "
             "First, standardisation. In plain terms, it rescales each numeric feature to a common scale so that a big-numbered feature, like surface in square metres, doesn't automatically dominate a small-numbered one, like the number of bathrooms. The formula is the z-score: take the value, subtract the column's mean, and divide by its standard deviation. Reading it plainly — after this, every numeric feature is centred on zero and measured in the same units, standard deviations. "
             "Second, one-hot encoding — turning a category like province into a set of zero-or-one columns, one per value, because a model needs numbers, not text. "
             "The code shows both, bundled in a ColumnTransformer: numbers get median imputation then the scaler; categories get a 'missing' fill then the one-hot encoder. And notice handle-unknown-ignore — if a brand-new home arrives with a category the model never saw in training, it won't crash; it's simply ignored."
         )),

    # -------------------------------------------------------------- 14 FOUR FAMILIES (content)
    dict(kind="content",
         eyebrow="④ THE MODELS · FOUR FAMILIES",
         title="Four algorithms across the bias–variance spectrum",
         two_col=dict(left=[("Linear Regression", "simple, interpretable baseline — the bar everything must beat."),
                            ("Decision Tree", "a single non-linear tree — a textbook over-fitter.")],
                      right=[("Random Forest", "a bagging ensemble — many trees, averaged. Strong, low-variance."),
                             ("XGBoost", "gradient-boosted trees — the usual champion on tabular data.")]),
         keyidea="Each model = the shared preprocessor + one estimator. Only the final engine changes.",
         narration=(
             "Now the models — four deliberately different families, spanning the bias-variance spectrum from too-simple to richly flexible. "
             "Linear regression, a straight-line baseline whose job is to set the bar. A single decision tree, a flowchart of questions that can bend where a line can't, but over-fits if unchecked. A random forest, hundreds of trees averaged together for stability. And XGBoost, gradient-boosted trees, very often the top performer on tabular data. "
             "Remember: each one is just our shared preprocessor with a different engine bolted on the end. Same spine, four different brains — and each gets its own slide, with the definition, the maths, and the code."
         )),

    # -------------------------------------------------------------- 15 LINEAR (concept)
    dict(kind="concept",
         eyebrow="④ THE MODELS · LINEAR REGRESSION",
         title="Linear regression: a weighted sum of features",
         terms=[("Linear regression", "predicts a weighted sum of the features; each weight is a fixed number of euros per unit."),
                ("Coefficient (β)", "the weight on one feature — how many euros the price moves per unit of it.")],
         formula="linear", formula_read="price is a base value plus each feature times its weight; the best weights have a neat closed-form solution.",
         code="linear",
         keyidea="Fast and transparent — but the world isn't a straight line, which caps its accuracy.",
         narration=(
             "The simplest engine is linear regression. In plain terms, it predicts a weighted sum of the features: each feature is multiplied by a weight — a fixed number of euros per unit — and they're all added up, with a base value on top. "
             "Those weights have a name — coefficients, written with the Greek letter beta. The formula shows it: y-hat equals beta-zero, the intercept, plus each feature x-j times its coefficient beta-j — which in compact matrix form is just X-beta. And beautifully, the best-fitting betas have a closed-form solution, beta-hat equals X-transpose-X inverse, times X-transpose-y. Reading it plainly: there's an exact formula for the line that minimises the squared error no iteration needed. "
             "The code is as clean as it gets: create a LinearRegression, call fit, and you can read off coef underscore, one weight per feature, and intercept underscore, the base price. It's fast and wonderfully transparent. Its one weakness is right there in the name — it's linear, and property prices bend in ways a straight line simply can't follow."
         )),

    # -------------------------------------------------------------- 16 TREE (concept)
    dict(kind="concept",
         eyebrow="④ THE MODELS · DECISION TREE",
         title="Decision tree: a cascade of yes/no questions",
         terms=[("Decision tree", "asks a sequence of yes/no questions, carving the data into boxes; each leaf predicts the average price there."),
                ("Impurity", "how mixed a group's prices are; a split is chosen to reduce it the most.")],
         formula="tree", formula_read="pick the split that most reduces impurity — the spread of prices — measured as variance around each group's average.",
         code="tree", visual="fig_tree.png",
         keyidea="Left unconstrained, a tree scores ~1.00 on training yet collapses on the test set.",
         narration=(
             "A decision tree thinks completely differently. In plain terms, it asks a cascade of yes-or-no questions about the features — is the surface above a hundred and twenty square metres? is it in Brussels? — and each question carves the data into smaller boxes. At the bottom, a leaf, it predicts the average price of the training homes that landed there. "
             "How does it choose each question? Using impurity — a measure of how mixed a group's prices are. The formula gives the split gain, delta: the impurity of the parent, minus the weighted impurity of the two children. For regression, impurity is just the variance — the average squared distance of prices from their group mean. Reading it plainly: try every feature and threshold, and keep the split that makes the two resulting groups as internally similar as possible. "
             "The code creates a DecisionTreeRegressor. But note the comment: left to grow freely, a tree keeps splitting until each leaf holds a single house — perfectly memorising the training set. So tuning caps its growth, with limits like max-depth and min-samples-leaf, to stop it overfitting."
         )),

    # -------------------------------------------------------------- 17 FOREST (concept)
    dict(kind="concept",
         eyebrow="④ THE MODELS · RANDOM FOREST · BAGGING",
         title="Random forest: the wisdom of many trees",
         terms=[("Bagging", "train many trees on random resamples of the data, then average them — errors cancel out."),
                ("De-correlation", "each split sees only a random subset of features, so the trees disagree — and averaging disagreement cuts variance.")],
         formula="bagging", formula_read="averaging B trees shrinks the variance toward ρσ² — the lower their correlation ρ, the more the error falls.",
         code="forest", visual="fig_bagging.png",
         keyidea="One tree is jumpy; a forest of de-correlated trees is steady and strong.",
         narration=(
             "One tree is jumpy. The random forest fixes that by polling a whole crowd. Two terms. "
             "First, bagging — short for bootstrap aggregating. In plain terms: train hundreds of trees, each on a different random resample of the data, then average their predictions, so their independent errors largely cancel. The formula shows why it works: the variance of the average of B trees is rho-sigma-squared plus one-minus-rho over B, times sigma-squared. Reading it plainly — as you add trees, the second term shrinks toward zero, and you're left with rho-sigma-squared, where rho is how correlated the trees are. "
             "Which is exactly why the second term matters: de-correlation. At each split, each tree may only consider a random subset of the features, so the trees genuinely disagree — a smaller rho — and averaging disagreement is what drives the variance down further. "
             "The code is a RandomForestRegressor with three hundred trees, a max depth of twenty-two, and at least two homes per leaf — a strong, stable, low-variance workhorse."
         )),

    # -------------------------------------------------------------- 18 XGBOOST (concept)
    dict(kind="concept",
         eyebrow="④ THE MODELS · XGBOOST · GRADIENT BOOSTING",
         title="XGBoost: learning from your own mistakes",
         terms=[("Gradient boosting", "build trees in sequence; each new tree predicts the errors the previous ones still make."),
                ("Residual", "what's left over — the gap between the true price and the current prediction.")],
         formula="boosting", formula_read="add a small slice (ν) of a new tree that fits the residuals — the leftover errors — round after round.",
         code="xgboost", visual="fig_boosting.png",
         keyidea="A forest averages independent trees; boosting chains dependent trees that fix each other.",
         narration=(
             "XGBoost belongs to a different, often superior family: gradient boosting. In plain terms, instead of building trees in parallel and averaging, it builds them one after another, each new tree learning from the last one's mistakes. "
             "The key term is the residual — the leftover error, the gap between the true price and the current prediction. The formula shows the loop: the new ensemble, F-m, equals the previous one, F-m-minus-one, plus nu times a new tree, h-m — and that new tree is trained on the residuals, r-i, which are simply the true prices minus the current predictions. Reading it plainly: start with a rough guess, the average price; see how wrong you are on each home; train a small tree to predict those errors; add a small slice of it — that slice size, nu, is the learning rate — and repeat hundreds of times, creeping toward the truth. "
             "The code is an XGBRegressor: four hundred trees, a gentle learning rate of zero-point-zero-five, a modest depth of six, sampling ninety percent of rows and columns per tree — the classic, careful recipe that usually tops the tabular leaderboard."
         )),

    # -------------------------------------------------------------- 19 TRAIN (concept)
    dict(kind="concept",
         eyebrow="⑤ TRAIN · TUNE · EVALUATE · STEP 3",
         title="Training: fitting the pipeline to the data",
         terms=[("Fit / training", "adjust the model's internal parameters so its predictions match the training prices."),
                ("In-sample score", "the score on the training data itself — optimistic, so used only as a sanity check.")],
         formula="train", formula_read="choose the parameters θ that minimise the total loss over the training examples.",
         code="train",
         keyidea="Fit on the training data only — the preprocessor and estimator learn together, leak-free.",
         narration=(
             "Training is almost anticlimactic — which is the whole point of the pipeline design. The term is fit, or training. In plain terms, fitting means adjusting the model's internal numbers — a linear model's coefficients, a tree's split points — so its predictions line up with the known training prices. "
             "The formula states the goal: choose the parameters, theta, that minimise the total loss over the training examples. Reading it plainly: find the settings that make the model wrong by as little as possible on the data it can see. "
             "The code is three lines: load the untrained pipeline, call fit on the training data — which in one step learns the imputation medians, the scaling, the encoding, and then the model — and save the result with compression, so even the big random forests stay small enough to share. "
             "The second term is a caution: the in-sample score, the score on the training data itself, is optimistic — the model just studied this data — so we print it only as a sanity check. The honest number comes next, on the test set."
         )),

    # -------------------------------------------------------------- 20 EVALUATE (concept)
    dict(kind="concept",
         eyebrow="⑤ TRAIN · TUNE · EVALUATE · STEP 4",
         title="Evaluation: the honest scorecard",
         terms=[("Held-out test set", "the 20% the model never saw — the only fair estimate of real-world accuracy."),
                ("Train–test gap", "train score minus test score; a wide gap exposes a memoriser.")],
         formula="r2", formula_read="R² again: one minus your errors over the errors of always guessing the mean — reported on the untouched test set.",
         code="evaluate", visual="fig_overfit.png",
         keyidea="R² is the head-line; the euro errors and the train–test gap keep it honest.",
         narration=(
             "Now the moment of truth. The term is the held-out test set — the twenty percent of homes the model never saw — and scoring on it is the only fair estimate of how it'll do in the real world. "
             "We report R-squared again — here's its formula once more, one minus your squared errors over the squared errors of always guessing the mean — plus the mean absolute and root-mean-squared errors in euros. Reading R-squared plainly: how much better than a naive average-guess is the model, measured on data it's never seen. "
             "The second term is the train-test gap, and it's a lovely diagnostic. The code's score-model function returns R-squared, M-A-E, and R-M-S-E for any model on any data — so we run it on both train and test. When a model scores nearly perfect on training but mediocre on test, that gap instantly unmasks it as a memoriser. The visual shows exactly this — one model with a huge gap, red-handed."
         )),

    # -------------------------------------------------------------- 21 TUNE (concept)
    dict(kind="concept",
         eyebrow="⑤ TRAIN · TUNE · EVALUATE · STEP 5",
         title="Tuning: a cross-validated search for better dials",
         terms=[("Hyper-parameter", "a setting you choose before training — a tree's depth, a forest's tree count, the learning rate."),
                ("Cross-validation", "rotate the validation slice k times and average, for a stable estimate — without touching the test set.")],
         formula="ridge", formula_read="the tuned linear model is Ridge: ordinary least squares plus a penalty α on large weights, to keep it stable.",
         code="tune", visual="fig_cv.png",
         keyidea="Grid search for the linear penalty; randomised search for the trees and boosting. Defaults are always in range.",
         narration=(
             "Every model has dials, and tuning searches for their best settings. The term for those dials is hyper-parameters — settings you fix before training, like a tree's maximum depth or the booster's learning rate. And the golden rule is that you search for them without ever touching the test set. "
             "That's what cross-validation is for — the second term. In plain terms, four-fold cross-validation splits the training data into four parts, rotates which part is held out for validation, and averages the four scores, giving a far more stable estimate than a single lucky split. "
             "The code runs a RandomizedSearchCV — forty candidate settings, four-fold, scoring R-squared — and refits the best. And notice the formula: ordinary linear regression has no dials, so its tuned version is Ridge — least squares plus a penalty, alpha, on large coefficients. Reading it plainly: Ridge keeps the line stable by discouraging extreme weights, and the search picks how strong that penalty should be. A thoughtful detail — every search space includes the original defaults, so tuning can never do worse in cross-validation."
         )),

    # -------------------------------------------------------------- 22 RESULTS SALE
    dict(kind="image_full",
         eyebrow="⑥ RESULTS · SALE MARKET",
         title="Sale prices: XGBoost explains ~81% of the variance",
         image="fig_results_sale.png",
         keyidea="Ensembles beat the linear baseline by 0.13–0.17 R² — price is deeply non-linear.",
         narration=(
             "Here are the sale-market results — test R-squared for each model, before and after tuning. The linear baseline explains about sixty-four percent of the variation. A tuned decision tree reaches about seventy-one. The random forest, seventy-seven. And the champion, tuned XGBoost, explains about eighty-one percent — with a typical miss, the mean absolute error, of around eighty-two thousand euros. "
             "The shape tells the story: the ensembles beat the simple linear baseline by roughly thirteen to seventeen points of R-squared. That gap is the signal that price depends on its features in richly non-linear, interacting ways — location times size times condition — that a straight line can't capture but boosted trees can. It's the same progression as the classic course example — linear in the low sixties, a forest in the high seventies, a booster in the low eighties — now on real Belgian data."
         )),

    # -------------------------------------------------------------- 23 RESULTS RENT
    dict(kind="image_full",
         eyebrow="⑥ RESULTS · RENT MARKET",
         title="Rents: the same ranking, a lower ceiling",
         image="fig_results_rent.png",
         keyidea="Tuned XGBoost leads at R²≈0.63, MAE ≈€254/month — it prices the bulk of the market well.",
         narration=(
             "The rental market tells the same story with a lower ceiling. Again XGBoost leads, explaining about sixty-three percent of the variation in monthly rents, with a typical miss of around two hundred and fifty-four euros a month. The random forest comes next, with the linear baseline and the single tree close behind — and here, on rent, the straight line just edges out the lone tree. "
             "Why is the rent R-squared lower? Not because the model is worse, but because the rental data has very few high-end examples, and a model can't learn a pattern it barely sees. Set aside just the top one-and-a-half percent — the ultra-luxury tail — and tuned XGBoost reaches about eighty-three percent on rent, and about eighty-six percent on sales. In other words, it prices the ordinary market very well, and only struggles where the data itself is thin."
         )),

    # -------------------------------------------------------------- 24 WHAT NUMBERS SAY (content)
    dict(kind="content",
         eyebrow="⑥ RESULTS · WHAT THE NUMBERS SAY",
         title="Four lessons hiding in the scorecard",
         image="fig_overfit.png",
         two_col=dict(left=[("Overfitting, caught", "the default tree scored ~1.00 on train but ~0.63 on test; tuning lifted test R² to 0.71."),
                            ("Ensembles win", "by ~0.10–0.17 R² — the relationship is non-linear.")],
                      right=[("Tuning helps the weak most", "big gain for the tree; the strong ensembles barely moved on test."),
                             ("The luxury tail", "a few ultra-expensive homes are systematically under-priced — the biggest drag on R².")]),
         keyidea="The gap between a tree's train R² (~1.00) and test R² (~0.63) is overfitting made visible.",
         narration=(
             "Four lessons hide in that scorecard. First, the overfitting we predicted, caught red-handed: the untuned decision tree scored almost a perfect one on the training data but only sixty-three percent on the test set — textbook memorisation — and tuning its depth lifted the honest test score to seventy-one. "
             "Second, the ensembles beat the linear baseline by ten to seventeen points — clear evidence the relationship is non-linear. Third, tuning helped the weak models most; the already-strong forest and booster barely moved, because they were near their ceiling. And fourth, that luxury tail — a handful of ultra-expensive homes, too rare for the model to learn — get systematically under-priced, and they're the single biggest drag on the head-line R-squared."
         )),

    # -------------------------------------------------------------- 25 PREDICT (concept)
    dict(kind="concept",
         eyebrow="⑥ RESULTS · PREDICTION · STEP 6",
         title="Pricing homes the model has never seen",
         terms=[("Inference / prediction", "using the trained model on brand-new data to produce an estimate."),
                ("Dummy properties", "20 realistic listings (10 sale + 10 rent) with no price, unseen in training.")],
         formula="predict", formula_read="the estimate for a new home is simply the pipeline's predict call on its raw features.",
         code="predict",
         keyidea="Prediction is one line — cleaning, encoding and the model all travel inside the pipeline.",
         narration=(
             "This is what it was all for. The term is inference, or prediction — using the trained model on brand-new data to produce an estimate. "
             "The formula is almost too simple: the estimate for a new home equals pipeline-dot-predict on its raw features. Reading it plainly — and this is the payoff of the whole design — you hand the model raw, uncleaned features, and the cleaning, imputation, encoding, and scaling all happen automatically inside, before the model gives its price. "
             "The code proves it: read the dummy listings, select the feature columns, and call predict. One line. The second term is those dummy properties — twenty realistic Belgian listings, ten to buy and ten to rent, carrying no price and never seen in training. The estimates come out sensible — a Charleroi flat near a hundred thousand, a Brussels penthouse north of four thousand a month — with one honest caveat: the model over-prices tiny studios and under-prices the ultra-luxury tail, because both extremes are rare in the data."
         )),

    # -------------------------------------------------------------- 26 TAKEAWAYS (content)
    dict(kind="content",
         eyebrow="THE BIG PICTURE · WHAT TO REMEMBER",
         title="Five things this project really teaches",
         two_col=dict(left=[("Cleaning is the job", "principled imputation, one-hot categories, amenity flags — the heavy lifting."),
                            ("Leakage is everywhere", "a feature that is the answer; a trim applied too early. Catch both."),
                            ("Reusable pipeline", "preprocessing lives inside every model — pricing is one call.")],
                      right=[("Overfitting is visible", "the lone tree memorised; the ensembles generalised — why bagging & boosting win."),
                             ("Honesty over vanity", "the trim fix dropped rent R² from 0.80 to 0.63 — worse, but true.")]),
         keyidea="Good machine learning is mostly good data discipline — with the right model on top.",
         narration=(
             "Five things to carry away. One: cleaning is the job — with nearly half the columns mostly empty, the real skill was a principled plan of imputation, one-hot categories, and amenity flags. Two: leakage hides everywhere — a feature that's secretly the answer, and an outlier trim applied a step too early. Three: the reusable pipeline — because preprocessing lives inside every model, pricing a new home is one clean call. "
             "Four: overfitting is real and visible — the lone tree memorised while the ensembles generalised, which is exactly why bagging and boosting win on this kind of data. And five, the big one: honesty over vanity — the team chose the truthful sixty-three percent over the flattering eighty. Because good machine learning, in the end, is mostly good data discipline, with the right model sitting on top."
         )),

    # -------------------------------------------------------------- 27 CLOSING
    dict(kind="closing",
         eyebrow="IMMO ELIZA · MACHINE-LEARNING PRICE PREDICTION · v2",
         title="From raw listings to a trustworthy price",
         subtitle="Definition → formula → plain reading → code, on every step.\nOne reusable pipeline, four models, two markets, honest numbers.",
         chips=[("R² 0.81", "sale · tuned XGBoost"), ("R² 0.63", "rent · tuned XGBoost"),
                ("1 line", "to price a new home")],
         narration=(
             "That's the whole journey — from a pile of messy scraped listings to a model you can trust to price a Belgian home — and this time, every step came with its definition, its formula, a plain reading of that formula, and the real code behind it. "
             "We cleaned the data and guarded against leakage. We built one reusable pipeline and bolted four models onto it. We trained, tuned with cross-validation, and evaluated honestly on unseen data. And we ended with tuned XGBoost — about eighty-one percent of sale prices and sixty-three percent of rents explained, and a new home priced in a single line of code. "
             "But the lasting lesson isn't the winning algorithm. It's the discipline: split before you touch anything, keep the test set sacred, hunt down every leak, and prefer the honest number to the impressive one. Get that right, and the models almost take care of themselves. Thank you so much for watching."
         )),
]
