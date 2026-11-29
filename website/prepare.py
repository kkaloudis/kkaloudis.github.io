from pathlib import Path
from shutil import copy2

site = Path(__file__).resolve().parent
root = site.parent

# Copy profile photograph
(site / 'images').mkdir(parents=True, exist_ok=True)
copy2(root / 'images/kk_prof.jpg', site / 'images/kk_prof.jpg')
