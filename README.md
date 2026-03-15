# CFM56-7B-MONITORING-STATUS
# CFM56-7B Engine Health Monitoring System

## Deskripsi
Aplikasi **Aircraft Engine Health Monitoring System** untuk **CFM56-7B engine** pada **Boeing 737NG**.  
Versi ini mendekati konsep **Airbus Skywise / Boeing AHM** dengan:

- Monitoring fleet pesawat
- Input semua parameter engine (EGT, N1, N2, Oil Pressure, Oil Temp, Vibration, Fuel Flow)
- Status warna berdasarkan limit:
  - 🟢 Normal  
  - 🟡 Approaching Limit  
  - 🔴 Over Limit
- Possible Cause otomatis untuk setiap parameter mendekati limit atau over limit
- Save data ke CSV (`fleet_engine_monitoring_log.csv`)
- Print report dari browser
- Support multiple aircraft (fleet log history)

---

## Batas Limit Engine (CFM56-7B)

| Parameter      | Limit                              |
|----------------|-----------------------------------|
| EGT            | 950 °C                             |
| N1             | 104 %                              |
| N2             | 105 %                              |
| Oil Pressure   | 13 – 60 PSI                        |
| Oil Temp       | 140 °C                              |
| Vibration      | 4.0 units                           |
| Fuel Flow      | 5200 kg/h                           |

---

## Persyaratan

- Python 3.10+  
- Streamlit  
- Pandas  

