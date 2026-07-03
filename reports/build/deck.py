# -*- coding: utf-8 -*-
"""
deck.py — single source of truth for the Immo Eliza ML explainer.

Each slide is a dict. `narration` is the spoken script (edge-tts). On-slide text
is kept lean; the narration carries the detail. All numbers are taken verbatim
from README.md / models/evaluation_results.csv.
"""

THEME = {
    "bg":       "#0E1116",   # near-black navy
    "panel":    "#161B22",   # slightly lighter panel
    "panel2":   "#1E2430",
    "ink":      "#E8EAED",   # off-white text
    "muted":    "#9AA4B2",   # secondary text
    "accent":   "#F2B035",   # amber / gold (Immo Eliza warmth)
    "accent2":  "#3FB6A8",   # teal
    "good":     "#5BD6A6",
    "warn":     "#E86A5B",
    "line":     "#2A3140",
    "font":     "Aptos",       # falls back gracefully
    "font_bold":"Aptos Display",
}

BRAND = "IMMO ELIZA  ·  MACHINE-LEARNING PRICE PREDICTION"

SLIDES = [
    # ---------------------------------------------------------------- 1 TITLE
    dict(
        kind="title",
        eyebrow="A REGRESSION PROJECT · BELGIAN RESIDENTIAL MARKET",
        title="Pricing Belgian Property\nwith Machine Learning",
        subtitle="How a reusable data pipeline learns to predict sale prices and monthly rents — from raw scraped listings to a single predict() call.",
        chips=[("4", "algorithm families"), ("2", "markets · sale + rent"),
               ("8", "trained pipelines"), ("29", "features")],
        narration=(
            "Welcome. Over the next fifteen minutes or so, we're going to walk through a complete machine-learning "
            "project from beginning to end — a project called Immo Eliza, that predicts the price of Belgian homes. "
            "Given the details of a property — its size, its location, its energy rating, how many bathrooms it has — "
            "the goal is to put a realistic euro figure on it: a sale price if you're buying, or a monthly rent if you're renting. "
            "We'll build up the whole story: how the messy raw data is cleaned, how a single reusable pipeline turns that data into something a model can learn from, "
            "the four families of models we train, how we tune and evaluate them honestly, and finally how we use the best one to price brand-new homes. "
            "Along the way I'll pause on the theory — what learning actually means, the bias–variance trade-off, and the subtle traps of data leakage — because that theory is exactly what makes the difference between a model that looks clever and a model that's actually honest. Let's dive in."
        ),
    ),

    # ---------------------------------------------------------------- 2 ROADMAP
    dict(
        kind="content",
        eyebrow="ROADMAP",
        title="Where we're headed",
        two_col=dict(
            left=[
                ("① The problem", "Two markets, one question: what is a home worth?"),
                ("② The foundations", "Learning, the train/test split, bias–variance, and how we measure success."),
                ("③ The pipeline", "Cleaning, leakage, the 29-feature preprocessor — the reusable core."),
            ],
            right=[
                ("④ The four models", "Linear, decision tree, random forest, and gradient-boosted XGBoost."),
                ("⑤ Train · tune · evaluate", "Fit, cross-validate, and score on held-out data — honestly."),
                ("⑥ Results & prediction", "What the numbers say, and pricing twenty unseen homes."),
            ],
        ),
        keyidea="The README is our guide; the code is our proof.",
        narration=(
            "Here's the journey. We'll start with the business problem and why we model two separate markets. "
            "Then we'll lay the theoretical foundations — what it means for a machine to learn, the single most important rule in all of machine learning, and how you measure success when you're predicting a number rather than a category. "
            "From there we get practical: the cleaning and preprocessing pipeline that is the true heart of this project, the four families of models we build on top of it, "
            "and how we train, tune, and evaluate them without fooling ourselves. "
            "We'll finish by reading the results, and by using the best model to price twenty homes it has never seen before. "
            "Everything you'll see is backed by the project's own code and its README — so think of this as the guided tour, with the theory filled in behind every step."
        ),
    ),

    # ---------------------------------------------------------------- 3 PROBLEM
    dict(
        kind="content",
        eyebrow="① THE PROBLEM",
        title="Two markets, one modelling question",
        bullets=[
            ("Predict a number → regression", "Sale price in euros, or monthly rent in euros. Because the target is continuous, this is a regression problem, not classification."),
            ("Why model sale and rent separately", "Their price scales are worlds apart — hundreds of thousands of euros to buy versus a few hundred a month to rent. One model can't serve both well."),
            ("Same recipe, different data", "Both markets share the exact same 29 features and the same preprocessing. The only thing that differs is the data each model is fit on."),
        ],
        keyidea="Sale and rent are two instances of one clean, reusable design.",
        narration=(
            "Immo Eliza is a fictional real-estate company that wants to price properties automatically. "
            "Because we're predicting a number — a euro amount — this is what we call a regression problem. If instead we were predicting a category, like will this house sell or not, that would be classification. Here, it's a number, so regression it is. "
            "Now, a key design decision. We build two completely separate models: one for the sale market, one for the rental market. Why? Because their scales are utterly different — a house sells for hundreds of thousands of euros, but rents for maybe eight hundred or a thousand a month. "
            "Trying to force one model to speak both languages would just make it worse at each. "
            "But — and this is the elegant part — both markets use the exact same twenty-nine features and the exact same preprocessing. The recipe is identical; only the ingredients, the data itself, change. So really, we're solving one problem twice, which keeps the whole project clean and reusable."
        ),
    ),

    # ---------------------------------------------------------------- 4 WHAT IS LEARNING
    dict(
        kind="content",
        eyebrow="② FOUNDATIONS · HOW MACHINES LEARN",
        title="What does it mean to 'learn' a price?",
        two_col=dict(
            left=[
                ("In plain terms", "Instead of hand-writing rules, you show the computer thousands of homes with known prices, and it works out the price pattern itself — then applies it to new homes."),
                ("Supervised learning", "We have labelled examples — properties whose price we know — and we fit a function from features to price that generalises to homes we've never seen."),
            ],
            right=[
                ("The formal view", "Fit f : X → Y that minimises a loss between predicted and true price. The aim is low error on unseen data, not just on the training set."),
                ("Regression, specifically", "The target y is a continuous euro value, so we optimise for squared and absolute error — the natural currency of 'how far off are we?'"),
            ],
        ),
        keyidea="Learning = generalising from examples, not memorising them.",
        narration=(
            "So what does it actually mean for a machine to learn a price? "
            "In plain terms, instead of us sitting down and hand-writing rules like 'add ten thousand euros per bedroom', we simply show the computer thousands of real homes whose prices we already know, and we let it discover the pattern on its own. "
            "Formally, this is supervised learning: we have labelled examples — properties with known prices — and we're fitting a function that maps features, like surface and location, to a price. "
            "The whole game is captured in one word: generalisation. We don't care how well the model does on the homes it studied. We care how well it does on tomorrow's homes, the ones it has never seen. "
            "A model that simply memorised the training data would be useless in the real world. So everything we do from here on is really in service of that one idea — learning the genuine pattern, not just the answers to the practice questions."
        ),
    ),

    # ---------------------------------------------------------------- 5 TRAIN/TEST SPLIT
    dict(
        kind="content",
        eyebrow="② FOUNDATIONS · THE CARDINAL RULE",
        title="Never grade a model on what it studied",
        image="fig_split.png",
        bullets=[
            ("Hold data back", "The cleaned data is split 80% for training, 20% for a held-out test set the model never sees while learning."),
            ("Touch the test set once", "It's used exactly once, at the very end, to estimate how the model will do on genuinely new homes."),
            ("Leakage inflates everything", "If any information from the test set sneaks into training, your scores look great and mean nothing."),
        ],
        keyidea="Split first, evaluate last — the only honest measure of real-world performance.",
        narration=(
            "Here is the single most important rule in all of machine learning, and this project takes it very seriously. "
            "You must never grade a model on the very data it studied. "
            "So before we do almost anything else, we split the cleaned data: eighty percent becomes the training set, which the model learns from, and twenty percent becomes a held-out test set, which we lock in a drawer. "
            "The model never sees that test set during training. Then, right at the very end, we take it out exactly once and ask: how well do you do on these homes you've never met? "
            "That's the only honest estimate of real-world performance. "
            "And the danger to guard against is leakage — any leak of information from the test set into training. When that happens, your scores look wonderful and mean absolutely nothing. Keep that word, leakage, in mind — because later in this project it shows up in two surprisingly subtle ways."
        ),
    ),

    # ---------------------------------------------------------------- 6 BIAS-VARIANCE
    dict(
        kind="content",
        eyebrow="② FOUNDATIONS · THE CENTRAL TRADE-OFF",
        title="Underfitting, overfitting, and the sweet spot",
        image="fig_biasvariance.png",
        bullets=[
            ("Underfit = high bias", "Too simple to capture the pattern — like a straight line through a curve."),
            ("Overfit = high variance", "So flexible it memorises noise and the exact training homes, then fails on new ones."),
            ("Total error = bias² + variance + noise", "Adding complexity trades bias for variance; the best model sits at the minimum of the two, not at the most complex."),
        ],
        keyidea="Watch the gap between training and test error — a wide gap means memorisation.",
        narration=(
            "This picture governs every model we're about to build, so it's worth thirty seconds. "
            "A model can fail in two opposite ways. It can be too simple — that's underfitting, or high bias — like trying to fit a straight line through data that clearly curves; it misses the pattern entirely. "
            "Or it can be too complex — that's overfitting, or high variance — where the model is so flexible it starts memorising the noise and the exact training examples, and then falls apart on new data. "
            "Mathematically, a model's expected error breaks into three pieces: bias squared, variance, and an irreducible noise floor you can never remove. "
            "As you add complexity, bias goes down but variance goes up, and total error follows a U-shape — the best model sits at the bottom of that U, not at the far right where complexity is highest. "
            "The practical tell-tale is the gap between training error and test error. When a model scores near-perfectly on training data but poorly on the test set, that gap is the unmistakable fingerprint of overfitting — and we'll catch one of our models red-handed doing exactly that."
        ),
    ),

    # ---------------------------------------------------------------- 7 METRICS
    dict(
        kind="content",
        eyebrow="② FOUNDATIONS · HOW WE MEASURE SUCCESS",
        title="R², MAE, RMSE — three honest numbers",
        two_col=dict(
            left=[
                ("R²  ·  the head-line", "The share of price variance the model explains. 1.0 is perfect, 0 is no better than always guessing the average. There's no 'accuracy' in regression."),
                ("MAE  ·  mean absolute error", "The typical miss, in euros. Treats every error evenly — easy to explain to a client."),
            ],
            right=[
                ("RMSE  ·  root-mean-squared error", "Also in euros, but squares the errors first, so big misses hurt disproportionately. Sensitive to outliers."),
                ("Report more than one", "R² for explained variance, MAE for the everyday miss, RMSE to expose the painful large errors. Together they tell the truth."),
            ],
        ),
        keyidea="Because we predict euros, our 'accuracy' is R² — and we always show the euro errors beside it.",
        narration=(
            "When you predict a category, you can talk about accuracy — the percentage you got right. But when you predict a number, a price, accuracy makes no sense; you're almost never exactly right to the euro. So regression uses a different toolkit, and this project reports three numbers. "
            "The head-line is R-squared — the share of the variation in price that the model manages to explain. One-point-zero would be a perfect model; zero means you're doing no better than just guessing the average price every time. "
            "Alongside it we report two errors in plain euros. The mean absolute error, or M-A-E, is the typical miss — on average, how many euros are we off? It treats every mistake evenly, and it's the number you'd quote to a client. "
            "And the root-mean-squared error, R-M-S-E, squares the mistakes before averaging, so a few enormous misses on luxury mansions get penalised much harder. "
            "Reporting all three keeps us honest: R-squared for the big picture, mean absolute error for the everyday feel, and R-M-S-E to make sure a handful of wild misses aren't hiding in the average."
        ),
    ),

    # ---------------------------------------------------------------- 8 PIPELINE CONCEPT
    dict(
        kind="content",
        eyebrow="② FOUNDATIONS · THE REUSABLE PIPELINE",
        title="One conveyor belt from raw data to price",
        image="fig_pipeline.png",
        bullets=[
            ("A Pipeline chains the steps", "Clean features → preprocessor → estimator → price, bundled into one scikit-learn object with a single fit() and predict()."),
            ("It kills leakage", "Every transform — imputing, encoding, scaling — is fitted on the training fold only, then re-applied identically to new data."),
            ("Train/serve parity", "Pricing a brand-new house is literally one call: pipeline.predict(raw_features). No step can ever be skipped or mismatched."),
        ],
        keyidea="Wrap every step in a Pipeline — it guarantees the training and prediction paths are identical.",
        narration=(
            "Before we touch a single model, let's meet the idea that holds this whole project together: the pipeline. "
            "Think of a real machine-learning project as a conveyor belt. Raw features go in one end; they get cleaned, imputed, encoded, and scaled; then they reach a model that turns them into a price. "
            "Scikit-learn lets you bundle that entire conveyor belt into one object, with a single fit method to train it and a single predict method to use it. "
            "Why does this matter so much? Two reasons. First, it kills leakage: every transformation — filling in missing values, one-hot encoding categories, scaling the numbers — learns its statistics from the training data only, and then applies those same fixed statistics to new data. "
            "Second, it guarantees that the path your data takes during training is byte-for-byte the same path it takes when you're pricing a new home. "
            "In fact, in this project, pricing a brand-new house is a single line of code: pipeline-dot-predict, with the raw features. All the cleaning and transforming travels inside the model itself. That's the design we'll now build, piece by piece."
        ),
    ),

    # ---------------------------------------------------------------- 9 ARCHITECTURE
    dict(
        kind="content",
        eyebrow="③ THE PROJECT · ARCHITECTURE",
        title="Six scripts, run in order",
        image="fig_architecture.png",
        bullets=[
            ("preprocessing → create → train", "Clean & split the data, build eight untrained pipelines, then fit them on the training data."),
            ("evaluate → tune → evaluate", "Score the trained models, run a cross-validated hyper-parameter search, then compare trained vs tuned."),
            ("predict", "Price twenty brand-new dummy properties with every model."),
        ],
        keyidea="4 algorithms × 2 markets = 8 models, saved at three stages: empty, trained, tuned.",
        narration=(
            "Here's the shape of the project on disk. There are six small Python scripts, and you run them in order, like a recipe. "
            "First, preprocessing cleans the raw listings and splits them into training and test sets. Then create-models builds eight untrained pipelines — that's our four algorithms, each for the sale market and the rent market. Then train-models fits them on the training data. "
            "Evaluate scores those trained models on the held-out test set. Tune-models runs a cross-validated search for better settings. We evaluate again to compare trained against tuned. And finally, predict uses the models to price brand-new properties. "
            "Notice the arithmetic: four algorithm families, times two markets, gives eight models — and we save them at three stages. Empty, meaning built but untrained. Trained, on default settings. And tuned, after the hyper-parameter search. "
            "That staged layout means you can always see exactly what training did, and exactly what tuning added, on top. Let's start where every project should — with the data."
        ),
    ),

    # ---------------------------------------------------------------- 10 CLEANING
    dict(
        kind="content",
        eyebrow="③ PIPELINE · STEP 1 · CLEANING",
        title="Taming the messy raw listings",
        two_col=dict(
            left=[
                ("De-duplicate", "Drop exact duplicate rows and repeated property IDs."),
                ("Target hygiene", "Drop homes with a missing price, or one outside sane per-market bounds — a €0 house or a €1 rent is a data-entry error."),
            ],
            right=[
                ("Null-out the impossible", "0 m² surfaces, negative energy scores, build years outside 1750–2031, more than 15 rooms — set to missing so the imputer can fix them."),
                ("Amenity flags", "Terrace, garden, pool… coerced to clean 0/1 flags. A missing amenity is treated as simply absent."),
            ],
        ),
        keyidea="≈25 of 58 raw columns were over 40% missing — cleaning is where most of the work lives.",
        narration=(
            "Real scraped data is messy, and this dataset was no exception — around twenty-five of the fifty-eight raw columns were more than forty percent empty. So cleaning is where most of the real work lives; the modelling is almost the easy part. "
            "The cleaning does four things. First, it de-duplicates — dropping exact repeat rows and any repeated property IDs. "
            "Second, target hygiene: it drops any home with a missing price, or a price outside sane per-market bounds. A house listed at zero euros, or a rent of one euro, is simply a data-entry error, and these bounds are hard-coded constants — they're not learned from the data, so they're safe to apply everywhere. "
            "Third, it nulls-out impossible values — a zero-square-metre surface, a negative energy score, a build year before seventeen-fifty, a house with more than fifteen bedrooms — turning them into missing values so the imputer can replace them sensibly later. "
            "And fourth, it tidies the amenity columns — terrace, garden, swimming pool — into clean zero-or-one flags, treating a missing amenity as simply not there. Now, cleaning also hides a trap — and it's worth its own slide."
        ),
    ),

    # ---------------------------------------------------------------- 11 LEAKAGE
    dict(
        kind="content",
        eyebrow="③ PIPELINE · STEP 1 · THE LEAKAGE TRAP",
        title="Two subtle leaks — and catching them made the numbers worse",
        two_col=dict(
            left=[
                ("Feature leakage", "price_per_sqm is literally price ÷ surface — it contains the answer. Keeping it would give a deceptively 'perfect' model. So it's dropped, never used."),
                ("Also excluded", "Cadastral income (100% missing for rent) and high-cardinality IDs like street and locality."),
            ],
            right=[
                ("Evaluation leakage", "Trimming the 1st/99th-percentile price tails before the split let the test distribution influence cleaning."),
                ("The honest fix", "Move that percentile trim to the training split only. Head-line rent R² fell from an inflated 0.80 to an honest 0.63."),
            ],
        ),
        keyidea="Catching leakage often makes your numbers worse — but truer.",
        narration=(
            "Leakage is when information you shouldn't have sneaks into the model, and this project caught two kinds — one obvious in hindsight, one genuinely subtle. "
            "The first is feature leakage. The raw data contained a column called price-per-square-metre. But that's just the price divided by the surface — it literally contains the answer we're trying to predict. Leave it in, and the model looks flawless while having learned nothing. So it's dropped and never used. Cadastral income, which is entirely missing for rentals, and high-cardinality identifiers like street and locality, are dropped too. "
            "The second leak is far sneakier — evaluation leakage. Originally, the extreme one-percent and ninety-nine-percent price tails were trimmed off before the train-test split. That sounds harmless, but it let the test set's price distribution quietly influence the cleaning. "
            "The fix was to move that percentile trim so it only touches the training split. And here's the honest, uncomfortable part: doing that dropped the head-line rent R-squared from an inflated eighty percent down to a truthful sixty-three. Catching leakage often makes your numbers look worse — but it makes them real. That intellectual honesty is the mark of a serious model."
        ),
    ),

    # ---------------------------------------------------------------- 12 FEATURE SET
    dict(
        kind="table",
        eyebrow="③ PIPELINE · STEP 1 · THE FEATURE SET",
        title="29 features, three types, handled three ways",
        table=dict(
            header=["Type", "Count", "Handling", "Examples"],
            rows=[
                ["Numeric", "12", "median impute → standardise", "livable_surface · bedrooms · build_year · latitude · longitude · energy use"],
                ["Categorical", "7", "\"missing\" category → one-hot", "property_type · province · region · epc · building_state · heating_type"],
                ["Binary", "10", "impute 0 · pass through", "terrace · garden · swimming_pool · elevator · solar_panels · has_parking"],
            ],
        ),
        keyidea="The same 29-feature contract is shared by every model and both markets.",
        narration=(
            "This is the feature set — the twenty-nine pieces of information every model gets to see, identical across both markets. And the elegant idea here is that features fall into three natural types, each handled in the way that suits it. "
            "There are twelve numeric features — things like livable surface, number of bedrooms, build year, and the property's latitude and longitude. For these, missing values are filled in with the median, and then every column is standardised to a common scale. "
            "There are seven categorical features — the property type, the province, the region, the energy label, the building's condition. For these, a missing value becomes its own 'missing' category, and then they're one-hot encoded — turned into simple yes-or-no columns the model can read. "
            "And there are ten binary amenity flags — terrace, garden, swimming pool, elevator, solar panels, parking. These are already zero or one; a missing one is treated as a zero. "
            "Twelve plus seven plus ten — twenty-nine features, one shared contract. Every model, sale and rent alike, speaks exactly this language."
        ),
    ),

    # ---------------------------------------------------------------- 13 PREPROCESSOR
    dict(
        kind="content",
        eyebrow="③ PIPELINE · STEP 1 · THE PREPROCESSOR",
        title="One ColumnTransformer routes each column home",
        image="fig_columntransformer.png",
        bullets=[
            ("Right transform, right column", "A ColumnTransformer sends numerics to impute-and-scale, categoricals to impute-and-one-hot, binaries straight through — in one tidy object."),
            ("handle_unknown='ignore'", "If a brand-new property has a category the model never saw in training, it won't break — it's simply ignored."),
            ("Fitted on train only", "Embedded inside every model pipeline, so its statistics are learned from the training fold and never leak."),
        ],
        keyidea="The preprocessor is the reusable spine; every model just bolts an estimator onto it.",
        narration=(
            "So how do those three types get handled all at once? With a single scikit-learn object called a ColumnTransformer. Think of it as a smart sorting machine: it looks at each column and routes it to the right treatment. "
            "The twelve numeric columns go down one path — fill missing values with the median, then standardise. The seven categorical columns go down another — fill missing with a 'missing' label, then one-hot encode. And the ten binary flags pass straight through. "
            "There's one small but crucial setting here: handle-unknown-ignore. It means that if a brand-new property shows up with a category the model never saw during training — some rare heating type, say — the pipeline won't crash. It just quietly ignores it. That's what makes the model robust to the real, unpredictable world. "
            "And critically, this preprocessor is embedded inside every single model pipeline and fitted on the training data only. So it's the reusable spine of the whole project. Every model we're about to meet is simply this same spine, with a different prediction engine bolted onto the end."
        ),
    ),

    # ---------------------------------------------------------------- 14 FOUR FAMILIES
    dict(
        kind="content",
        eyebrow="④ THE MODELS · FOUR FAMILIES",
        title="Four algorithms across the bias–variance spectrum",
        two_col=dict(
            left=[
                ("Linear Regression", "Simple, interpretable baseline — the bar everything else must beat."),
                ("Decision Tree", "A single non-linear tree. Powerful, but a textbook over-fitter."),
            ],
            right=[
                ("Random Forest", "A bagging ensemble — many trees, averaged. Strong and low-variance."),
                ("XGBoost", "Gradient-boosted trees — the usual champion on tabular data."),
            ],
        ),
        keyidea="Each model = the shared preprocessor + one estimator. Only the final engine changes.",
        narration=(
            "Now the models. We build four deliberately different families, chosen to span the whole bias–variance spectrum we saw earlier — from too-simple to richly-flexible. "
            "First, linear regression: a straight-line baseline. It's simple and interpretable, and its real job is to set the bar — the score every fancier model has to beat to justify itself. "
            "Second, a single decision tree: a flowchart of yes-or-no questions. It can capture non-linear patterns a straight line can't, but, left unchecked, it's a textbook over-fitter. "
            "Third, a random forest: instead of one tree, hundreds of them, each slightly different, averaged together. That averaging makes it strong and stable. "
            "And fourth, XGBoost — gradient-boosted trees — which is very often the top performer on exactly this kind of tabular data. "
            "And remember: each of these is just our shared preprocessor with a different engine on the end. Same spine, four different brains. Let's look at how each brain actually thinks."
        ),
    ),

    # ---------------------------------------------------------------- 15 LINEAR + TREE
    dict(
        kind="content",
        eyebrow="④ THE MODELS · BASELINE & SINGLE TREE",
        title="The straight line and the flowchart",
        image="fig_tree.png",
        two_col=dict(
            left=[
                ("Linear regression", "Predicts a weighted sum of the features: each one nudges the price up or down by a fixed amount. Fast, transparent — but the world isn't a straight line."),
                ("Its ceiling", "Price depends on location × size × condition in interacting, non-linear ways a single line simply cannot bend to."),
            ],
            right=[
                ("Decision tree", "Asks a cascade of questions — 'surface > 120 m²?', then 'in Brussels?' — carving the data into rectangles. Each leaf predicts the average price of the homes that land there."),
                ("The catch", "Left to grow freely, it splits until each leaf holds one house — memorising the training set perfectly, then stumbling on new homes."),
            ],
        ),
        keyidea="A single deep tree can score ~1.00 on training data yet collapse on the test set.",
        narration=(
            "Let's meet the two simplest engines. "
            "Linear regression predicts a weighted sum of the features. Each feature gets a coefficient — a fixed number of euros it adds or subtracts — and you sum them up. It's beautifully transparent, and wonderfully fast. But its weakness is right there in the name: it's linear. And property prices are not. Price depends on location and size and condition all interacting together, in bends and kinks a single straight line just can't follow. "
            "A decision tree works completely differently. It asks a cascade of yes-or-no questions — is the surface bigger than a hundred and twenty square metres? Is it in Brussels? Does it have a garden? — and each question carves the data into smaller boxes. When you reach the bottom, a leaf, the prediction is simply the average price of the training homes that landed in that box. "
            "That flexibility is a double-edged sword. Left to grow without limits, a tree will keep splitting until every leaf holds just one house — perfectly memorising the training data. It scores almost a perfect one-point-zero on data it's seen, then stumbles badly on new homes. That's overfitting made visible, and it's exactly why we don't stop at a single tree."
        ),
    ),

    # ---------------------------------------------------------------- 16 RANDOM FOREST
    dict(
        kind="content",
        eyebrow="④ THE MODELS · RANDOM FOREST · BAGGING",
        title="A forest: the wisdom of many trees",
        image="fig_bagging.png",
        bullets=[
            ("Bagging = bootstrap + aggregate", "Train hundreds of trees, each on a random resample of the data, then average their predictions. Independent errors cancel out."),
            ("The random twist", "At each split, each tree may only consider a random subset of features — so the trees disagree, and averaging disagreement is what cuts variance."),
            ("This project", "300 trees, max depth 22, at least 2 homes per leaf. A strong, low-variance workhorse."),
        ],
        keyidea="One tree is jumpy; a forest of de-correlated trees is steady.",
        narration=(
            "A single tree is jumpy — change the data a little, and it changes a lot. The random forest fixes that with a beautifully simple idea: don't trust one tree, poll a whole crowd of them. "
            "The technique is called bagging — short for bootstrap aggregating. You train hundreds of trees, but each one on a different random resample of the training data. Because each tree sees a slightly different world, they make different mistakes — and when you average them all together, those independent errors largely cancel out, leaving the real signal. "
            "A random forest adds one more clever twist. At each question, each tree is only allowed to consider a random handful of the features — not all of them. This stops every tree from leaning on the same one or two dominant features, so the trees genuinely disagree with each other. And it turns out averaging a crowd that disagrees is exactly what drives the variance down. "
            "In this project the forest uses three hundred trees, each up to twenty-two questions deep, with at least two homes in every leaf. The result is a strong, stable, low-variance model — and, as we'll see, a serious contender."
        ),
    ),

    # ---------------------------------------------------------------- 17 XGBOOST
    dict(
        kind="content",
        eyebrow="④ THE MODELS · XGBOOST · GRADIENT BOOSTING",
        title="Boosting: learning from your own mistakes",
        image="fig_boosting.png",
        bullets=[
            ("Sequential, not parallel", "Start with a rough guess — the average price — then look at the errors. Each new tree is trained to predict what's still wrong, and gets added in."),
            ("Fitting the residuals", "Round by round the ensemble climbs toward the truth: F = F + learning_rate × next_tree. It's gradient descent, in the space of functions."),
            ("This project", "400 trees, a gentle 0.05 learning rate, depth 6, sampling 90% of rows and columns per tree — the classic, careful recipe."),
        ],
        keyidea="A forest averages independent trees; boosting chains dependent trees that fix each other.",
        narration=(
            "XGBoost belongs to a different, and often superior, family: gradient boosting. Where a forest builds all its trees in parallel and averages them, boosting builds its trees one after another — each one learning from the last one's mistakes. "
            "Here's the intuition. Start with the crudest possible guess: just predict the average price for everyone. Now look at how wrong you were on each home — those errors are called the residuals. Train a small tree, not to predict the price, but to predict those leftover errors. Add it in, and your predictions get a little better. Then look at the new, smaller errors, and train another tree on those. Repeat, hundreds of times, and the ensemble creeps steadily toward the truth. "
            "Each new tree contributes only a small, shrunken step — that's the learning rate — so the model improves gradually and doesn't overshoot. Mathematically, it's gradient descent, but performed in the space of functions rather than parameters. "
            "This project uses four hundred trees, a gentle learning rate of zero-point-zero-five, a modest depth of six, and it samples ninety percent of the rows and columns for each tree — the classic, careful boosting recipe that usually tops the tabular leaderboard."
        ),
    ),

    # ---------------------------------------------------------------- 18 TRAIN
    dict(
        kind="content",
        eyebrow="⑤ TRAIN · TUNE · EVALUATE · STEP 3",
        title="Training: fit each pipeline end-to-end",
        bullets=[
            ("Fit the whole pipeline", "Each untrained pipeline learns its preprocessing statistics and its estimator from the training split — in one fit() call."),
            ("A quick sanity check", "An in-sample R² is printed just to confirm the fit ran; the honest score comes later, on the test set."),
            ("Saved efficiently", "Models are stored with compression so even the random forests stay well under GitHub's 100 MB limit."),
        ],
        keyidea="Fit on the training data only — the preprocessor and estimator learn together, leak-free.",
        narration=(
            "Training is almost anticlimactic, and that's the point — all the careful design we've done means fitting is a single, clean step. "
            "For each of the eight models, we take the untrained pipeline, hand it the training data, and call fit. In that one call, the preprocessor learns its imputation medians and its scaling and encoding, and then the estimator — the linear model, the tree, the forest, the booster — learns from those transformed features. Everything is fitted on the training split only, so there's no leakage. "
            "The script prints a quick in-sample R-squared as a sanity check, just to confirm the fit actually ran — but we deliberately don't trust that number, because it's measured on the data the model just studied. The honest evaluation comes next, on the held-out test set. "
            "One nice practical detail: the models are saved with compression, so that even the random forests — which can be quite large — stay comfortably under GitHub's hundred-megabyte file limit, and can be shared and versioned like any other code."
        ),
    ),

    # ---------------------------------------------------------------- 19 EVALUATE
    dict(
        kind="content",
        eyebrow="⑤ TRAIN · TUNE · EVALUATE · STEP 4",
        title="Evaluation: the honest scorecard",
        bullets=[
            ("Score on the held-out test set", "Every model is measured on the 20% it never saw — reporting R², MAE, and RMSE in euros."),
            ("Show train R² too", "Printed side by side so over-fitting is obvious — a big train-vs-test gap gives the memorisers away."),
            ("Trained vs tuned, side by side", "The same script runs before and after tuning, so the effect of the search is immediately visible."),
        ],
        keyidea="R² is the head-line; the euro errors and the train–test gap keep it honest.",
        narration=(
            "Now the moment of truth. Evaluation takes each saved model and scores it on the held-out test set — the twenty percent of homes it has never seen. For every model we report the three numbers we discussed: R-squared, and the mean absolute and root-mean-squared errors, both in euros. "
            "But there's a lovely extra touch here. Alongside the test score, the script also prints the training R-squared. Why show a number we said not to trust? Because putting them side by side makes overfitting jump off the page. If a model scores nearly perfect on training data but mediocre on the test set, that gap instantly unmasks it as a memoriser. "
            "And the same evaluation script runs both before and after tuning, printing the trained and tuned results side by side. So you can see, at a glance, exactly what the hyper-parameter search bought you — where it helped a lot, and where it barely moved the needle. Speaking of which — let's look at that search."
        ),
    ),

    # ---------------------------------------------------------------- 20 TUNE
    dict(
        kind="content",
        eyebrow="⑤ TRAIN · TUNE · EVALUATE · STEP 5",
        title="Tuning: a cross-validated search for better dials",
        image="fig_cv.png",
        bullets=[
            ("Cross-validation, not the test set", "A 4-fold search on the training data finds good hyper-parameters without ever touching the test set."),
            ("Search spaces include the defaults", "So tuning can never do worse than the trained model in cross-validation — it can always fall back."),
            ("OLS has nothing to tune", "So its 'tuned' version is a Ridge model — a regularised line whose penalty is searched."),
        ],
        keyidea="Grid search for the linear penalty; randomised search for the trees and boosting.",
        narration=(
            "Every model has dials — a tree's maximum depth, a forest's number of trees, the booster's learning rate. Tuning is the search for the best settings of those dials. And the golden rule is: you do that search without ever touching the test set. "
            "So the project uses cross-validation on the training data. Four-fold cross-validation means it splits the training data into four parts, rotates which part is held out, and averages the scores — a far more stable estimate than a single lucky split. It uses a grid search for the linear model's penalty, and a randomised search — forty candidate settings — for the trees and the boosting. "
            "There's a thoughtful safeguard built in: each search space includes the original default settings. That guarantees the tuned model can never do worse than the trained one in cross-validation — if the defaults were already best, the search simply keeps them. "
            "And a nice detail: ordinary linear regression has no dials to turn at all. So its tuned version is quietly upgraded to a Ridge model — the same straight line, but with a penalty on large coefficients that the search calibrates. Now — the results."
        ),
    ),

    # ---------------------------------------------------------------- 21 RESULTS SALE
    dict(
        kind="image_full",
        eyebrow="⑥ RESULTS · SALE MARKET",
        title="Sale prices: XGBoost explains ~81% of the variance",
        image="fig_results_sale.png",
        keyidea="Ensembles beat the linear baseline by 0.13–0.17 R² — price is deeply non-linear.",
        narration=(
            "Here are the results for the sale market — the head-line R-squared on the held-out test set, for each model, before and after tuning. "
            "The linear baseline explains about sixty-four percent of the variation in sale prices. A single decision tree, once tuned, reaches about seventy-one percent. The random forest jumps to seventy-seven. And the champion, tuned XGBoost, explains about eighty-one percent of all the variation in Belgian sale prices — with a typical miss, the mean absolute error, of around eighty-two thousand euros. "
            "Look at the shape of this leaderboard, because it tells a story. The ensembles — the forest and the booster — beat the simple linear baseline by roughly thirteen to seventeen points of R-squared. That gap is not noise; it's the signal that property price depends on its features in richly non-linear, interacting ways — location times size times condition — that a straight line simply cannot capture, but that trees, and especially boosted trees, can. "
            "If you've seen the course's classic housing example, this is the very same story — linear in the low sixties, a forest in the high seventies, and a boosted model in the low eighties — now playing out on real Belgian data."
        ),
    ),

    # ---------------------------------------------------------------- 22 RESULTS RENT
    dict(
        kind="image_full",
        eyebrow="⑥ RESULTS · RENT MARKET",
        title="Rents: the same ranking, a lower ceiling",
        image="fig_results_rent.png",
        keyidea="Tuned XGBoost leads at R²≈0.63, MAE ≈€254/month — the model prices the bulk of the market well.",
        narration=(
            "The rental market tells the same story, but with a lower ceiling. Again XGBoost leads, explaining about sixty-three percent of the variation in monthly rents, with a typical miss of around two hundred and fifty-four euros a month. The random forest comes next, and the linear baseline and the single decision tree follow close behind — though here, on the rental market, the straight line just edges out the lone tree. "
            "Now, why is the rent R-squared lower than the sale one? It's not that the model is worse — it's that the rental data has very few high-end examples. There are only a handful of luxury rentals in the dataset, and a model can't learn a pattern it barely sees. Those rare, expensive rentals drag the head-line number down. "
            "In fact, if you set aside just the top one-and-a-half percent — the ultra-luxury tail — tuned XGBoost reaches about eighty-three percent on rent, and about eighty-six percent on sales. In other words, the model prices the vast bulk of the ordinary market really rather well; it only struggles where the data itself is thin. That's an honest and important distinction, and it's the next thing worth understanding."
        ),
    ),

    # ---------------------------------------------------------------- 23 WHAT METRICS SAY
    dict(
        kind="content",
        eyebrow="⑥ RESULTS · WHAT THE NUMBERS SAY",
        title="Four lessons hiding in the scorecard",
        image="fig_overfit.png",
        two_col=dict(
            left=[
                ("Overfitting, caught red-handed", "The default decision tree scored ~1.00 on training but ~0.63 on test — textbook memorisation. Tuning its depth lifted test R² from 0.63 to 0.71."),
                ("Ensembles beat the baseline", "By ~0.10–0.17 R² — the clearest evidence the relationship is non-linear."),
            ],
            right=[
                ("Tuning helps the weak most", "Big win for the tree; the already-strong ensembles barely moved on the test set."),
                ("The luxury tail", "A few ultra-expensive homes the model rarely sees are systematically under-priced — the biggest single drag on R²."),
            ],
        ),
        keyidea="The gap between a tree's train R² (~1.00) and test R² (~0.63) is overfitting made visible.",
        narration=(
            "Let's read four lessons hidden in that scorecard. "
            "First, remember the overfitting we predicted? Here it is, caught red-handed. The untuned decision tree scored almost a perfect one-point-zero-zero on the training data, but only about sixty-three percent on the test set. That enormous gap is textbook memorisation — the tree learned the training homes by heart. Tuning, by limiting its depth and leaf size, closed much of that gap, lifting its honest test score from sixty-three to seventy-one percent. "
            "Second, the ensembles beat the linear baseline by ten to seventeen points — the clearest possible evidence that the price relationship is genuinely non-linear. "
            "Third, tuning helped the weak models most. The tree gained a lot; the already-strong forest and booster barely moved on the test set, because they were already near their ceiling. "
            "And fourth, that luxury tail again: a handful of ultra-expensive homes, which the model has too few examples of, get systematically under-priced — and they are the single biggest drag on the head-line R-squared. Every one of these lessons is visible right there in the numbers, if you know where to look."
        ),
    ),

    # ---------------------------------------------------------------- 24 PREDICT
    dict(
        kind="table",
        eyebrow="⑥ RESULTS · PREDICTION · STEP 6",
        title="Pricing twenty homes the model has never seen",
        table=dict(
            header=["Unseen property (tuned XGBoost)", "Estimate"],
            rows=[
                ["Charleroi budget 2-bed flat · 70 m² · EPC E", "€101,400"],
                ["Brussels 2-bed apartment · 85 m² · EPC C", "€340,800"],
                ["Knokke coastal penthouse · 140 m² · EPC B", "€978,600"],
                ["Liège budget 1-bed rental · 55 m² · EPC E", "€665 / mo"],
                ["Hasselt suburban house rental · 140 m²", "€1,228 / mo"],
                ["Brussels luxury furnished penthouse · 150 m²", "€4,146 / mo"],
            ],
        ),
        keyidea="Pricing a new home is one line — pipeline.predict(raw_features) — cleaning, encoding and all.",
        narration=(
            "This is what it was all for. We take twenty brand-new properties — ten to buy, ten to rent — that carry no price at all, and we let the models value them. And because every model is a self-contained pipeline, pricing each one is that single line we promised: pipeline-dot-predict, on the raw features. All the cleaning and encoding happens automatically, inside. "
            "Look how sensible the estimates are. A modest two-bedroom flat in Charleroi comes in around a hundred and one thousand euros; a mid-market Brussels apartment around three hundred and forty thousand; a coastal penthouse in Knokke, close to a million. On the rental side, a budget one-bed in Liège rents for about six hundred and sixty-five euros a month, a suburban Hasselt house for around twelve hundred, and a luxury Brussels penthouse north of four thousand. These line up closely with real Belgian market levels. "
            "And the project is refreshingly honest about its blind spots. It tends to over-price very small studios, and under-price the ultra-luxury tail — precisely because both extremes are rare in the training data. It's a perfect reminder that models extrapolate poorly wherever the data is thin."
        ),
    ),

    # ---------------------------------------------------------------- 25 MARKET CONTEXT
    dict(
        kind="content",
        eyebrow="⑥ RESULTS · GROUNDED IN REALITY",
        title="Sanity-checked against the 2025 Belgian market",
        two_col=dict(
            left=[
                ("Sale levels", "Median 2025 apartments ≈ €250k, detached houses ≈ €385–390k; Brussels detached above €1M — a steep regional gradient."),
                ("Rent levels", "Flanders ≈ €948/mo on average, Brussels ≈ €1,346/mo, Wallonia the cheapest — exactly the spread the model reproduces."),
            ],
            right=[
                ("Energy label moves price", "In Flanders an A-rated home sells ~+13% and an F-rated ~−10% versus an identical D — a real lever the model has learned."),
                ("Why it matters", "The estimates aren't just internally consistent; they track the real market they'll be used in."),
            ],
        ),
        keyidea="A model is only as trustworthy as its agreement with the world outside the dataset.",
        narration=(
            "It's one thing for a model's numbers to be internally consistent; it's another for them to match the real world. So the project grounds its predictions against actual Belgian market figures for twenty-twenty-five. "
            "The median apartment sold for around two hundred and fifty thousand euros, a detached house for close to three hundred and ninety thousand, and detached homes in Brussels topped a million — a steep regional gradient. On rents, Flanders averaged around nine hundred and fifty euros a month, Brussels closer to thirteen hundred and fifty, and Wallonia was the most affordable. The model's estimates reproduce that same geography of price. "
            "There's even a subtle effect it has learned: energy efficiency. In Flanders, an A-rated home sells for around thirteen percent more, and an F-rated one about ten percent less, than an otherwise identical D-rated house. That's a real, money-moving lever — and it's baked right into the feature set. "
            "The lesson is simple but important: a model is only as trustworthy as its agreement with the world outside its own spreadsheet. This one holds up."
        ),
    ),

    # ---------------------------------------------------------------- 26 TAKEAWAYS
    dict(
        kind="content",
        eyebrow="THE BIG PICTURE · WHAT TO REMEMBER",
        title="Five things this project really teaches",
        two_col=dict(
            left=[
                ("Cleaning is the job", "25 of 58 columns were mostly empty. A principled split into imputed numerics, one-hot categoricals, and amenity flags did the heavy lifting."),
                ("Leakage is everywhere", "A feature that is the answer (price ÷ surface); a percentile trim applied too early. Spotting both is what makes the numbers real."),
                ("Reusable pipeline", "Preprocessing lives inside every model — so pricing a new home is a single call."),
            ],
            right=[
                ("Overfitting is real, and visible", "The lone tree memorised; the ensembles generalised — exactly why bagging and boosting win here."),
                ("Honesty over vanity", "Moving the trim to train-only dropped rent R² from 0.80 to 0.63 — worse, but true. That's the whole point."),
            ],
        ),
        keyidea="Good machine learning is mostly good data discipline — with the right model on top.",
        narration=(
            "If you take five things away from this whole project, let them be these. "
            "One: cleaning is the job. With nearly half the columns mostly empty, the real skill was a principled plan — median-imputed numbers, one-hot categories with a 'missing' level, and amenity flags where absent means zero. Get that right, and the modelling is almost easy. "
            "Two: leakage hides everywhere. A feature that secretly is the answer; an innocent-looking outlier trim applied a step too early. Hunting both down is what separates a real model from a flattering illusion. "
            "Three: the reusable pipeline. Because preprocessing lives inside every model, pricing a new home is one clean call — and training and serving can never drift apart. "
            "Four: overfitting is real, and here you could see it — the lone tree memorised, while the ensembles generalised. That is precisely why bagging and boosting win on data like this. "
            "And five, the big one: honesty over vanity. The team chose the truthful sixty-three percent over the flattering eighty. Because good machine learning, in the end, is mostly good data discipline — with the right model sitting on top."
        ),
    ),

    # ---------------------------------------------------------------- 27 CLOSING
    dict(
        kind="closing",
        eyebrow="IMMO ELIZA · MACHINE-LEARNING PRICE PREDICTION",
        title="From raw listings to a trustworthy price",
        subtitle="Clean → preprocess → train → tune → evaluate → predict.\nOne reusable pipeline, four models, two markets, honest numbers.",
        chips=[("R² 0.81", "sale · tuned XGBoost"), ("R² 0.63", "rent · tuned XGBoost"),
               ("1 line", "to price a new home")],
        narration=(
            "So that's the whole journey — from a pile of messy scraped listings, all the way to a model you can actually trust to price a Belgian home. "
            "We cleaned the data and guarded it against leakage. We built one reusable pipeline and bolted four different models onto it. We trained them, tuned them with cross-validation, and evaluated them honestly on data they'd never seen. And we ended with a champion — tuned XGBoost — explaining about eighty-one percent of sale prices and sixty-three percent of rents, able to value a brand-new property in a single line of code. "
            "But if there's one idea to carry with you, it isn't the winning algorithm. It's the discipline around it: split before you touch anything, keep the test set sacred, hunt down every leak, and prefer the honest number to the impressive one. "
            "Get that culture right, and the models almost take care of themselves. Thank you so much for watching."
        ),
    ),
]
