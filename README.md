# CSV Merger

Merges many CSV files into one. Files may have different columns.

Built with AI assistance (local and cloud models), then tested by me.

## How to run

1. Install Python 3.
2. Put your `.csv` files in a folder, for example `sample_data`.
3. Run:

```
python merge_csvs.py sample_data merged.csv
```

## What you get

- All rows from all files in one `merged.csv`
- All columns from all files (empty where a file didn't have that column)
- A `source_file` column showing which file each row came from

## Example

`sales_jan.csv` has no `discount` column, `sales_feb.csv` does.
The merged result keeps both, see `merged.csv` in this repo.

## Need something like this?

I build small Python tools. Contact me through my GitHub profile.
