import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(page_title="CFM56-7B Engine Health Monitoring", layout="wide")

st.title("Aircraft Engine Health Monitoring System")
st.subheader("CFM56-7B Fleet Monitoring – Boeing 737NG")

st.markdown("---")

# ==============================
# ENGINE LIMITS
# ==============================

EGT_LIMIT = 950
N1_LIMIT = 104
N2_LIMIT = 105
OIL_PRESS_MIN = 13
OIL_PRESS_MAX = 60
OIL_TEMP_LIMIT = 140
VIB_LIMIT = 4.0
FUEL_FLOW_LIMIT = 5200

# ==============================
# STATUS FUNCTION
# ==============================

def check_high_limit(value, limit):

    if value > limit:
        return "🔴 OVER LIMIT"

    elif value >= limit * 0.9:
        return "🟡 APPROACHING LIMIT"

    else:
        return "🟢 NORMAL"


def check_range(value, low, high):

    if value < low or value > high:
        return "🔴 OVER LIMIT"

    elif value < low * 1.2 or value > high * 0.9:
        return "🟡 APPROACHING LIMIT"

    else:
        return "🟢 NORMAL"


# ==============================
# POSSIBLE CAUSE
# ==============================

def cause(parameter):

    causes = {

    "EGT":
    "Hot section deterioration, fuel nozzle clogging, compressor efficiency loss.",

    "N1":
    "Fan imbalance, inlet distortion, FADEC control issue.",

    "N2":
    "Core compressor wear or turbine efficiency loss.",

    "Oil Pressure":
    "Oil pump degradation, oil filter blockage, bearing wear.",

    "Oil Temp":
    "Oil cooling system degradation, bearing friction increase.",

    "Vibration":
    "Fan blade damage, rotor imbalance, bearing degradation.",

    "Fuel Flow":
    "Fuel nozzle malfunction, combustion inefficiency, FADEC scheduling issue."

    }

    return causes.get(parameter,"")

# ==============================
# INPUT PANEL
# ==============================

st.header("Aircraft Data Input")

col1, col2, col3, col4 = st.columns(4)

with col1:
    monitoring_date = st.date_input("Date", date.today())
    aircraft = st.text_input("Aircraft Registration","PK-ABC")

with col2:
    egt = st.number_input("EGT °C",0.0,1200.0,650.0)
    n1 = st.number_input("N1 %",0.0,120.0,97.0)

with col3:
    n2 = st.number_input("N2 %",0.0,120.0,98.0)
    oil_pressure = st.number_input("Oil Pressure PSI",0.0,100.0,45.0)

with col4:
    oil_temp = st.number_input("Oil Temp °C",0.0,200.0,120.0)
    vibration = st.number_input("Vibration",0.0,10.0,1.5)

fuel_flow = st.number_input("Fuel Flow kg/h",0.0,8000.0,4500.0)

st.markdown("---")

# ==============================
# ENGINE HEALTH ANALYSIS
# ==============================

egt_status = check_high_limit(egt,EGT_LIMIT)
n1_status = check_high_limit(n1,N1_LIMIT)
n2_status = check_high_limit(n2,N2_LIMIT)
oil_temp_status = check_high_limit(oil_temp,OIL_TEMP_LIMIT)
vib_status = check_high_limit(vibration,VIB_LIMIT)
fuel_status = check_high_limit(fuel_flow,FUEL_FLOW_LIMIT)

oil_press_status = check_range(oil_pressure,OIL_PRESS_MIN,OIL_PRESS_MAX)

# ==============================
# RESULT TABLE
# ==============================

st.header("Engine Health Status")

data = {

"Parameter":[
"EGT",
"N1",
"N2",
"Oil Pressure",
"Oil Temperature",
"Vibration",
"Fuel Flow"
],

"Value":[
egt,
n1,
n2,
oil_pressure,
oil_temp,
vibration,
fuel_flow
],

"Status":[
egt_status,
n1_status,
n2_status,
oil_press_status,
oil_temp_status,
vib_status,
fuel_status
]

}

df = pd.DataFrame(data)

st.table(df)

# ==============================
# POSSIBLE CAUSE
# ==============================

st.markdown("---")
st.header("Possible Cause Analysis")

if "APPROACHING" in egt_status or "OVER" in egt_status:
    st.warning("EGT : " + cause("EGT"))

if "APPROACHING" in n1_status or "OVER" in n1_status:
    st.warning("N1 : " + cause("N1"))

if "APPROACHING" in n2_status or "OVER" in n2_status:
    st.warning("N2 : " + cause("N2"))

if "APPROACHING" in oil_press_status or "OVER" in oil_press_status:
    st.warning("Oil Pressure : " + cause("Oil Pressure"))

if "APPROACHING" in oil_temp_status or "OVER" in oil_temp_status:
    st.warning("Oil Temp : " + cause("Oil Temp"))

if "APPROACHING" in vib_status or "OVER" in vib_status:
    st.warning("Vibration : " + cause("Vibration"))

if "APPROACHING" in fuel_status or "OVER" in fuel_status:
    st.warning("Fuel Flow : " + cause("Fuel Flow"))

# ==============================
# SAVE DATA (FLEET LOG)
# ==============================

st.markdown("---")

if st.button("SAVE DATA"):

    fleet_data = pd.DataFrame([{

    "Date": monitoring_date,
    "Aircraft": aircraft,
    "EGT": egt,
    "N1": n1,
    "N2": n2,
    "Oil Pressure": oil_pressure,
    "Oil Temp": oil_temp,
    "Vibration": vibration,
    "Fuel Flow": fuel_flow

    }])

    fleet_data.to_csv("fleet_engine_monitoring_log.csv",
                      mode="a",
                      index=False,
                      header=False)

    st.success("Data saved to fleet_engine_monitoring_log.csv")

# ==============================
# PRINT REPORT
# ==============================

if st.button("PRINT REPORT"):

    st.info("Press CTRL + P to print this report")