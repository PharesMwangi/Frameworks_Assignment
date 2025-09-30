import os
import sys
import pandas as pd

# Locate metadata.csv relative to this script so running from any CWD works
HERE = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(HERE, "metadata_sample1.csv")
SAMPLE_OUT = os.path.join(HERE, "metadata_sample2.csv")

try:
	# Read first 300 rows only
	df = pd.read_csv(CSV_PATH, nrows=300)

	# Save a smaller sample
	df.to_csv(SAMPLE_OUT, index=False)
	print(f"Wrote sample to {SAMPLE_OUT} (rows={len(df)})")
except FileNotFoundError:
	print(f"Error: could not find 'metadata.csv' at {CSV_PATH}")
	print("Place the file in the same folder as this script, or provide an absolute path.")
	sys.exit(2)
except Exception as e:
	print("An error occurred while reading the CSV:", str(e))
	sys.exit(1)
