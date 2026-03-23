# heartbeat_monitor.py
import time
import pandas as pd
import streamlit as st
from datetime import datetime

# 初始化数据
if "heartbeats" not in st.session_state:
    st.session_state.heartbeats = []
    st.session_state.last_time = time.time()

st.title("无人机心跳监测可视化")

# 模拟心跳包生成
def generate_heartbeat():
    seq = len(st.session_state.heartbeats) + 1
    now = datetime.now()
    st.session_state.heartbeats.append({
        "序号": seq,
        "时间": now,
        "延迟(秒)": time.time() - st.session_state.last_time
    })
    st.session_state.last_time = time.time()

# 定时触发心跳（模拟每秒发送）
if st.button("开始模拟心跳"):
    while True:
        generate_heartbeat()
        time.sleep(1)
        st.experimental_rerun()

# 掉线检测
if len(st.session_state.heartbeats) > 0:
    last_beat_time = st.session_state.heartbeats[-1]["时间"].timestamp()
    current_time = time.time()
    if current_time - last_beat_time > 3:
        st.error("⚠️ 无人机掉线！3秒未收到心跳包！")

# 可视化
df = pd.DataFrame(st.session_state.heartbeats)
if not df.empty:
    st.line_chart(df, x="时间", y="序号", use_container_width=True)
