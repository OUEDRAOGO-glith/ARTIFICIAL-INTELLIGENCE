import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def analyze_defects_by_phase(df, phase_col='Phase', target_col='Target'):
    """
    Analyse le taux de défauts pour chaque phase de production.
    df: DataFrame contenant la colonne de phase et la cible (0: Bon, 1: Défaut)
    """
    if phase_col not in df.columns or target_col not in df.columns:
        print(f"⚠️ Colonnes {phase_col} ou {target_col} manquantes.")
        return None

    # Calcul du taux de défaut par phase
    phase_stats = df.groupby(phase_col)[target_col].agg(['count', 'sum', 'mean']).reset_index()
    phase_stats.columns = [phase_col, 'Total_Samples', 'Defects_Count', 'Defect_Rate']
    phase_stats = phase_stats.sort_values('Defect_Rate', ascending=False)

    print("\n📊 Statistiques de défauts par phase :")
    print(phase_stats)

    # Visualisation
    plt.figure(figsize=(12, 6))
    sns.barplot(x=phase_col, y='Defect_Rate', data=phase_stats, palette='magma')
    plt.title('Taux de Défauts par Phase de Production', fontweight='bold')
    plt.ylabel('Taux de Défauts (0.0 - 1.0)')
    plt.xlabel('Phase')
    plt.xticks(rotation=45)
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.tight_layout()
    
    return phase_stats

if __name__ == "__main__":
    # Test rapide si lancé directement
    print("Script d'analyse chargé.")
