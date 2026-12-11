
import pandas as pd
import numpy as np


def clean_data(data):

    # Create a copy of original dataset
    clean = data.copy()


def clean_data(data):
    clean = data.copy()

    # 1. Clean column names
    clean.columns = clean.columns.str.strip().str.lower().str.replace(" ", "_")

    # 2. Clean text columns
    for col in ["name", "department", "gender", "city"]:
        clean[col] = clean[col].astype("string").str.strip()

    clean["name"] = clean["name"].str.title()
    clean["department"] = clean["department"].str.upper()
    clean["gender"] = clean["gender"].str.title()
    clean["city"] = clean["city"].str.title()

    # 3. Fix data types
    for col in ["student_id", "age", "marks"]:
        clean[col] = pd.to_numeric(clean[col], errors="coerce")

    # 4. Parse mixed date formats correctly
    dates = clean["join_date"].astype("string").str.strip()
    iso = dates.str.match(r"^\d{4}-\d{2}-\d{2}$", na=False)

    parsed = pd.Series(pd.NaT, index=clean.index, dtype="datetime64[ns]")
    parsed.loc[iso] = pd.to_datetime(
        dates.loc[iso], format="%Y-%m-%d", errors="coerce"
    )
    parsed.loc[~iso] = pd.to_datetime(
        dates.loc[~iso], format="mixed", dayfirst=True, errors="coerce"
    )
    clean["join_date"] = parsed

    # 5. Remove duplicates
    clean = clean.drop_duplicates()
    clean = clean.drop_duplicates(subset=["student_id"], keep="first")

    # 6. Handle invalid marks
    clean.loc[~clean["marks"].between(0, 100), "marks"] = np.nan

    # 7. Fill missing numerical values
    for col in ["age", "marks"]:
        clean[col] = clean[col].fillna(
            clean.groupby("department")[col].transform("median")
        )
        clean[col] = clean[col].fillna(clean[col].median())

    # 8. Fill missing categorical values
    clean["gender"] = clean["gender"].fillna("Unknown")
    clean["city"] = clean["city"].fillna("Unknown")

    # 9. Convert ID to integer
    clean["student_id"] = clean["student_id"].astype(int)

    return clean.reset_index(drop=True)
