from mon_imports import *
def charger_df():
    df = pd.read_csv(r'/home/ziyad/Desktop/IA_DATA_2026_2027/05_PORTFOLIO_ET_PROJETS/Mini_Projets_GitHub/morocco-unemployment-analysis/data/i_imt_txch_02_data.xlsx' , skiprows=1)
    return df