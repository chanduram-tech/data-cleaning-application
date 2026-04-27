activity_log = []

def log(message):
    activity_log.append(message)

def clean_data(df, remove_nulls=True, remove_duplicates=True, lowercase_text=True):

    global activity_log
    activity_log = []

    log("File uploaded successfully")

    # Handle nulls
    if remove_nulls:
        null_count = df.isnull().sum().sum()
        if null_count > 0:
            df = df.ffill().bfill()
            log(f"Null values handled: {null_count}")

    # Remove duplicates
    if remove_duplicates:
        duplicate_count = df.duplicated().sum()
        if duplicate_count > 0:
            df = df.drop_duplicates()
            log(f"Duplicates removed: {duplicate_count}")

    # Clean text
    if lowercase_text:
        for col in df.select_dtypes(include="object"):
            df[col] = df[col].astype(str).str.lower().str.strip()
        log("Text cleaned")

    log("Data cleaning completed")

    return df, activity_log