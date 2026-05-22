from pathlib import Path

import pandas as pd

ROOT_DIR = Path(__file__).resolve().parents[1]
# En este caso ROOT_DIR = "data-science-para-ecommerce"

MASTER_DIR = ROOT_DIR / "data" / "masters" / "order_master.csv"
# En este caso MASTER_DIR = "data-science-para-ecommerce/data/masters/order_master.csv"

RFM_DIR = ROOT_DIR / "data" / "masters" / "customer_rfm.csv"

SEGMENTS_DIR = ROOT_DIR / "data" / "models" / "customer_segments.csv"

# Cargar el maestro de ordenes
def load_order_master():
    order_master = pd.read_csv(
        MASTER_DIR,
        parse_dates=["order_purchase_timestamp"],
    )
    return order_master

# Cargar el maestro de RFM
def load_customer_rfm() -> pd.DataFrame:
    return pd.read_csv(RFM_DIR)

# Cargar el maestro de segmentos
def load_customer_segments() -> pd.DataFrame:
    segments = pd.read_csv(SEGMENTS_DIR)
    return segments