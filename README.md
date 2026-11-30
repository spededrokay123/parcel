# parcel

Per-region stats, Dice scores and slice viewing for brain segmentations.

parcel is a small Python CLI for working with NIfTI images for my honours work on segmentation for QSM. 

Does not do much at the moment

## Install 

```bash
git clone https://github.com/<your-username>/parcel.git
cd parcel
pip install -r requirements.txt

```

## Project layout

```
parcel/
├── cli.py        command-line parsing
├── commands.py   one function per command
├── io.py         loading NIfTI files and lookup tables
├── metrics.py    Dice, Jaccard, volumes and region stats
└── output.py     table, CSV and JSON output
tests/            later issue
```



