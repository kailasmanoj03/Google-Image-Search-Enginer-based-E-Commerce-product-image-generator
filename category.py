import pandas as pd
from transformers import pipeline

# ================= CONFIGURATION =================
CSV_FILE = "/Users/retro_logo/Desktop/picky/ecommerce/HD2_LIST copy.csv"
OUTPUT_FILE = "products_with_categories.csv"
PRODUCT_COLUMN = "Item_Name"

# Define your categories
CATEGORIES = [
    "Soft Drinks",
    "Powders",
    "Atta"
    
]

# ✅ Use a valid and accessible model
print("Loading model 'facebook/bart-large-mnli'...")
classifier = pipeline(
    "zero-shot-classification",
    model="facebook/bart-large-mnli"  # Reliable and public
)

# Read CSV
try:
    df = pd.read_csv(CSV_FILE)
except FileNotFoundError:
    raise FileNotFoundError(f"❌ File '{CSV_FILE}' not found. Place it in this folder.")

if PRODUCT_COLUMN not in df.columns:
    raise ValueError(f"❌ Column '{PRODUCT_COLUMN}' not found. Available columns: {list(df.columns)}")

# Classify function
def classify_product(product_name):
    try:
        result = classifier(product_name, CATEGORIES, multi_label=False)
        return result['labels'][0]  # Return top category
    except Exception as e:
        print(f"Error classifying '{product_name}': {e}")
        return "Unknown"

# Apply to all products
print(f"Classifying {len(df)} products...")
df['category'] = df[PRODUCT_COLUMN].apply(classify_product)

# Save result
df.to_csv(OUTPUT_FILE, index=False)
print(f"✅ Done! Saved to '{OUTPUT_FILE}'")

