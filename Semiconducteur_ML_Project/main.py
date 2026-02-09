# =============================================================================
# BLOC 1: IMPORTATION DES BIBLIOTHÈQUES
# =============================================================================
print("="*70)
print("BLOC 1: IMPORTATION DES BIBLIOTHÈQUES")
print("="*70)

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
import warnings
warnings.filterwarnings('ignore')

# Configuration de l'affichage
pd.set_option('display.max_columns', 100)
pd.set_option('display.width', 1000)
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

print("✅ Bibliothèques importées avec succès!")
