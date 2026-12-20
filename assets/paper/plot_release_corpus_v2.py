"""Reuses history-wvs/slides/plot_release_corpus.py (20 Oct 2026); only the cutoff labels change.

Fix (20 Dec 2026): the old labels had opaque white boxes that hid the bar tops for
about 1893-1923. The cutoff lines now carry a legend in the empty upper-left area.
Same input file, same bins, same colours and same figure size as the paper panel.
Run: python plot_release_corpus_v2.py
Output: source/figures_tables/release_v01/tokens_by_year_v2.png
"""
from pathlib import Path
import os
import hashlib

os.environ.setdefault('MPLCONFIGDIR', '/tmp/ranke-release-mpl')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'training_figures/data_composition'
OUT = ROOT / 'source/figures_tables/release_v01'
OUT.mkdir(parents=True, exist_ok=True)
annual_path = DATA / 'year_1929/tokens_by_year.csv'
assert hashlib.sha256(annual_path.read_bytes()).hexdigest() == \
    '785eb15bfa48d2cd5d8f0dba659cdec62adc4e6155d26b3a208909347482b7c4'
annual = pd.read_csv(annual_path)
assert annual.year.tolist() == list(range(1300, 1930))
assert (annual.estimated_tokens >= 0).all()
assert np.isclose(annual.estimated_tokens.sum(), 132932574488.61133)
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10,
                     'axes.spines.top': False, 'axes.spines.right': False})

fig, ax = plt.subplots(figsize=(6.3, 3.9))
fig.subplots_adjust(left=.12, right=.98, bottom=.38, top=.98)
ax.bar(annual.year, annual.estimated_tokens / 1e9, width=1,
       color='#286b9c', linewidth=0)
for year, color in [(1900, '#286b9c'), (1913, '#bb8a17'), (1929, '#269178')]:
    ax.axvline(year, color=color, linestyle='--', linewidth=.9, label=str(year))
ax.legend(title='Checkpoint cutoff', loc='upper left', frameon=False,
          fontsize=9, title_fontsize=9, handlelength=2.2)
ax.set(xlim=(1299, 1930), ylim=(0, None), xlabel='Publication year',
       ylabel='Estimated tokens (billions)')
ax.set_xticks([1300, 1400, 1500, 1600, 1700, 1800, 1900])
ax.grid(axis='y', color='#e9edf0')
ax.set_axisbelow(True)
fig.savefig(OUT / 'tokens_by_year_v2.png', dpi=300)
plt.close(fig)
print('Saved', OUT / 'tokens_by_year_v2.png')
