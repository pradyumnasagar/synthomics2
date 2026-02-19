"""
My Timeline - Health Tracking
=============================
Longitudinal tracking of lifestyle metrics to visualize trends and personalize the simulation.
"""

import streamlit as st
import pandas as pd
import os
import datetime
from io import StringIO

# Try importing Plotly, fallback if missing
try:
    import plotly.express as px
    HAS_PLOTLY = True
except ImportError:
    HAS_PLOTLY = False

# ── Constants ───────────────────────────────────────────────────────────────
DATA_DIR = "data"
CSV_FILE = os.path.join(DATA_DIR, "user_logs.csv")

# Standard column names
COL_DATE = "date"
COL_SLEEP = "sleep_hours"
COL_EXERCISE = "exercise_minutes"
COL_STRESS = "stress_level"
COL_MINDBODY = "mind_body_practice"
COL_BEDTIME = "bed_time"
COL_WAKETIME = "wake_time"

REQUIRED_COLS = [COL_DATE, COL_SLEEP, COL_EXERCISE, COL_STRESS, COL_MINDBODY]

# ── Data Management ─────────────────────────────────────────────────────────

def load_data():
    """Load user logs from CSV, ensuring correct types."""
    if not os.path.exists(CSV_FILE):
        return pd.DataFrame(columns=REQUIRED_COLS + [COL_BEDTIME, COL_WAKETIME])
    
    try:
        df = pd.read_csv(CSV_FILE)
        df[COL_DATE] = pd.to_datetime(df[COL_DATE]).dt.date
        return df
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return pd.DataFrame(columns=REQUIRED_COLS)

def save_entry(entry_dict):
    """Append a new entry to the CSV."""
    df = load_data()
    
    # Check if date already exists, update if so
    date = entry_dict[COL_DATE]
    if not df.empty and date in df[COL_DATE].values:
        # Update existing row
        idx = df.index[df[COL_DATE] == date].tolist()[0]
        for k, v in entry_dict.items():
            df.at[idx, k] = v
        st.toast(f"Updated entry for {date}", icon="📝")
    else:
        # Append new row
        new_row = pd.DataFrame([entry_dict])
        df = pd.concat([df, new_row], ignore_index=True)
        st.toast(f"Saved entry for {date}", icon="✅")
    
    # Sort by date
    df = df.sort_values(COL_DATE, ascending=False).reset_index(drop=True)
    
    # Save
    os.makedirs(DATA_DIR, exist_ok=True)
    df.to_csv(CSV_FILE, index=False)
    return df

def save_dataframe(df):
    """Save a full dataframe (e.g. after import)."""
    os.makedirs(DATA_DIR, exist_ok=True)
    df = df.sort_values(COL_DATE, ascending=False).reset_index(drop=True)
    df.to_csv(CSV_FILE, index=False)

# ── Page Layout ─────────────────────────────────────────────────────────────

st.markdown("## 📅 My Timeline")
st.caption("Track your daily habits to see long-term trends and personalize the SynthOmics simulation.")

with st.expander("ℹ️ Privacy & Disclaimer", expanded=False):
    st.info("""
    **Educational Use Only**: This tool is for tracking trends, not medical diagnosis.
    **Local Data**: Your data is stored locally in the `data/` folder on this machine.
    It is **not** sent to any cloud server. If you are running this in a temporary cloud environment, 
    download your CSV to save your progress.
    """)

# Load data initially
df = load_data()

tab_log, tab_manage, tab_wearable = st.tabs(["📝 Log & View", "💾 Manage Data", "⌚ Wearable Import"])

# ── Tab 1: Log & View ───────────────────────────────────────────────────────
with tab_log:
    col_form, col_viz = st.columns([1, 2])
    
    with col_form:
        st.subheader("Daily Log")
        with st.form("daily_log"):
            date_val = st.date_input("Date", value=datetime.date.today())
            
            # Try to pre-fill if data exists for this date
            defaults = {}
            if not df.empty and date_val in df[COL_DATE].values:
                row = df[df[COL_DATE] == date_val].iloc[0]
                defaults = row.to_dict()
            
            sleep_val = st.number_input("Sleep (hours)", min_value=0.0, max_value=24.0, step=0.5, 
                                      value=float(defaults.get(COL_SLEEP, 7.0)))
            
            ex_val = st.number_input("Exercise (min)", min_value=0, max_value=300, step=5, 
                                   value=int(defaults.get(COL_EXERCISE, 30)))
            
            strs_val = st.slider("Stress (0-10)", 0, 10, 
                               value=int(defaults.get(COL_STRESS, 3)))
            
            mb_val = st.slider("Mind-Body Practice (0-10)", 0, 10, 
                             value=int(defaults.get(COL_MINDBODY, 0)))
            
            submitted = st.form_submit_button("Save Entry")
            
            if submitted:
                entry = {
                    COL_DATE: date_val,
                    COL_SLEEP: sleep_val,
                    COL_EXERCISE: ex_val,
                    COL_STRESS: strs_val,
                    COL_MINDBODY: mb_val
                }
                df = save_entry(entry) # Update local df variable
                st.rerun()

    with col_viz:
        st.subheader("Trends")
        
        if df.empty:
            st.info("No logs yet. Add an entry to see trends!")
        else:
            # Sort for plotting
            plot_df = df.sort_values(COL_DATE)
            
            # Metrics (Weekly Avg)
            st.markdown("##### 7-Day Averages")
            
            # Filter last 7 days from max date in data
            max_date = plot_df[COL_DATE].max()
            start_date = max_date - datetime.timedelta(days=7)
            recent_df = plot_df[plot_df[COL_DATE] > start_date] # Roughly last 7 days of entries
            
            m1, m2, m3, m4 = st.columns(4)
            
            avg_sleep = recent_df[COL_SLEEP].mean()
            avg_ex = recent_df[COL_EXERCISE].mean()
            avg_str = recent_df[COL_STRESS].mean()
            avg_mb = recent_df[COL_MINDBODY].mean()
            
            m1.metric("Sleep", f"{avg_sleep:.1f} h")
            m2.metric("Exercise", f"{avg_ex:.0f} m")
            m3.metric("Stress", f"{avg_str:.1f}")
            m4.metric("Mind-Body", f"{avg_mb:.1f}")
            
            if st.button("Apply Averages to Sidebar Simulation"):
                st.session_state["sleep_hours"] = float(avg_sleep)
                st.session_state["exercise_minutes"] = int(avg_ex)
                st.session_state["stress_level"] = int(avg_str)
                st.session_state["mind_body_practice"] = int(avg_mb)
                st.toast("Updated sidebar settings!", icon="🔄")
            
            # Charts
            if HAS_PLOTLY:
                tab_chart1, tab_chart2, tab_chart3 = st.tabs(["Sleep", "Exercise", "Stress/Mind"])
                
                with tab_chart1:
                    fig_sleep = px.line(plot_df, x=COL_DATE, y=COL_SLEEP, markers=True, 
                                      title="Sleep Duration", template="plotly_dark")
                    fig_sleep.update_layout(yaxis_range=[0, 12])
                    st.plotly_chart(fig_sleep, use_container_width=True)
                    
                with tab_chart2:
                    fig_ex = px.bar(plot_df, x=COL_DATE, y=COL_EXERCISE, 
                                  title="Exercise Minutes", template="plotly_dark")
                    st.plotly_chart(fig_ex, use_container_width=True)
                    
                with tab_chart3:
                    fig_str = px.line(plot_df, x=COL_DATE, y=[COL_STRESS, COL_MINDBODY], markers=True,
                                    title="Stress vs. Mind-Body", template="plotly_dark")
                    st.plotly_chart(fig_str, use_container_width=True)
            else:
                st.markdown("**Sleep Duration**")
                st.line_chart(plot_df.set_index(COL_DATE)[[COL_SLEEP]])
                
                st.markdown("**Exercise Minutes**")
                st.bar_chart(plot_df.set_index(COL_DATE)[[COL_EXERCISE]])
                
                st.markdown("**Stress & Mind-Body**")
                st.line_chart(plot_df.set_index(COL_DATE)[[COL_STRESS, COL_MINDBODY]])

# ── Tab 2: Manage Data ──────────────────────────────────────────────────────
with tab_manage:
    st.subheader("Backup & Restore")
    
    col_dl, col_ul = st.columns(2)
    
    with col_dl:
        if not df.empty:
            csv = df.to_csv(index=False).encode('utf-8')
            st.download_button(
                "⬇️ Download CSV",
                csv,
                "my_synthomics_logs.csv",
                "text/csv",
                key='download-csv'
            )
        else:
            st.warning("No data to download.")

    with col_ul:
        uploaded_file = st.file_uploader("⬆️ Upload CSV (Restores Data)", type="csv")
        if uploaded_file is not None:
            if st.button("Replace Current Data"):
                try:
                    new_df = pd.read_csv(uploaded_file)
                    # Basic validation
                    if not all(col in new_df.columns for col in REQUIRED_COLS):
                        st.error(f"CSV missing required columns: {REQUIRED_COLS}")
                    else:
                        new_df[COL_DATE] = pd.to_datetime(new_df[COL_DATE]).dt.date
                        save_dataframe(new_df)
                        st.success("Data restored successfully!")
                        st.rerun()
                except Exception as e:
                    st.error(f"Error processing file: {e}")

    st.subheader("Raw Data Preview")
    st.dataframe(df, use_container_width=True)

# ── Tab 3: Wearable Import ──────────────────────────────────────────────────
with tab_wearable:
    st.subheader("Import from Wearables")
    st.markdown("""
    Upload a CSV export from **Fitbit, Garmin, Apple Health, or Google Fit**.
    Map the columns below to import your history.
    """)
    
    wear_file = st.file_uploader("Upload Wearable CSV", type="csv", key="wear_up")
    
    if wear_file:
        try:
            w_df = pd.read_csv(wear_file)
            st.success(f"Loaded {len(w_df)} rows. Map the columns below:")
            
            st.dataframe(w_df.head(3))
            
            c1, c2, c3 = st.columns(3)
            with c1:
                col_date_map = st.selectbox("Date Column", w_df.columns)
            with c2:
                col_sleep_map = st.selectbox("Sleep Duration (Hours or Minutes)", [None] + list(w_df.columns))
            with c3:
                col_act_map = st.selectbox("Activity/Steps (Minutes or Steps)", [None] + list(w_df.columns))
            
            sleep_unit = st.radio("Sleep Unit", ["Hours", "Minutes"], horizontal=True)
            act_unit = st.radio("Activity Unit (Steps will be approx. converted: 1000 steps ≈ 10 min)", 
                              ["Minutes", "Steps"], horizontal=True)
            
            if st.button("Import & Merge"):
                # Process Import
                new_entries = []
                for _, row in w_df.iterrows():
                    try:
                        d_val = pd.to_datetime(row[col_date_map]).date()
                        
                        # Sleep
                        s_val = 7.0 
                        if col_sleep_map:
                            raw_s = float(row[col_sleep_map])
                            s_val = raw_s if sleep_unit == "Hours" else raw_s / 60.0
                            
                        # Exercise
                        e_val = 30
                        if col_act_map:
                            raw_a = float(row[col_act_map])
                            if act_unit == "Minutes":
                                e_val = int(raw_a)
                            else:
                                e_val = int(raw_a / 100.0) # Approx 100 steps/min ?? No, 1000 steps ~ 10 min
                        
                        entry = {
                            COL_DATE: d_val,
                            COL_SLEEP: round(s_val, 1),
                            COL_EXERCISE: e_val
                            # Stress/MindBody OMITTED to avoid bad overwrites
                        }
                        new_entries.append(entry)
                    except Exception:
                        continue
                
                # Merge logic
                imported_df = pd.DataFrame(new_entries)
                
                if not imported_df.empty:
                    current_df = load_data()
                    
                    if not current_df.empty:
                        current_df.set_index(COL_DATE, inplace=True)
                        imported_df.set_index(COL_DATE, inplace=True)
                        
                        # 1. Update existing rows with imported sleep/exercise (preserves other cols)
                        current_df.update(imported_df)
                        
                        # 2. Identify new rows
                        new_rows = imported_df[~imported_df.index.isin(current_df.index)].copy()
                        
                        # 3. Add defaults for new rows
                        new_rows[COL_STRESS] = 5
                        new_rows[COL_MINDBODY] = 0
                        
                        final_df = pd.concat([current_df, new_rows])
                        final_df.reset_index(inplace=True)
                    else:
                        final_df = imported_df
                        final_df[COL_STRESS] = 5
                        final_df[COL_MINDBODY] = 0
                    
                    # Ensure Date column exists if it was index
                    if COL_DATE not in final_df.columns and final_df.index.name == COL_DATE:
                        final_df.reset_index(inplace=True)
                    
                    save_dataframe(final_df)
                    st.success(f"Imported {len(new_entries)} entries, merged with existing logs!")
                    st.rerun()
                else:
                    st.warning("No valid entries found.")
                
        except Exception as e:
            st.error(f"Error parsing CSV: {e}")
