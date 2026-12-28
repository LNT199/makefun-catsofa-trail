from pathlib import Path
from shutil import copyfile

print("A trail of stuffing pawprints ends at an innocent cat.")

output_path = Path("/output/entry.png")
try:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    copyfile(Path(__file__).resolve().with_name("entry.jpg"), output_path)
except OSError as error:
    print(f"Could not copy the entry: {error}")
