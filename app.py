import streamlit as st
import plotly.graph_objects as go

st.set_page_config(page_title="Virtual Lab Volume Kubus", layout="wide")

st.title("🔷 Virtual Lab: Volume Kubus")

# Input rusuk
s = st.number_input("Masukkan panjang rusuk kubus (s):", min_value=0.0, format="%.2f")

# Hitung volume
if s > 0:
    volume = s ** 3
    st.success(f"Volume kubus = {volume:.2f} satuan kubik")

    # --- Gambar Kubus 3D ---
    x = [0, s]
    y = [0, s]
    z = [0, s]

    fig = go.Figure()

    # Buat garis kerangka kubus
    edges = [
        [[0,0,0],[s,0,0]],
        [[0,0,0],[0,s,0]],
        [[0,0,0],[0,0,s]],
        [[s,s,s],[0,s,s]],
        [[s,s,s],[s,0,s]],
        [[s,s,s],[s,s,0]],
        [[0,s,0],[s,s,0]],
        [[0,s,0],[0,s,s]],
        [[s,0,0],[s,s,0]],
        [[s,0,0],[s,0,s]],
        [[0,0,s],[0,s,s]],
        [[0,0,s],[s,0,s]]
    ]

    for edge in edges:
        fig.add_trace(go.Scatter3d(
            x=[edge[0][0], edge[1][0]],
            y=[edge[0][1], edge[1][1]],
            z=[edge[0][2], edge[1][2]],
            mode="lines",
            line=dict(width=5)
        ))

    fig.update_layout(
        width=600,
        height=600,
        scene=dict(
            xaxis_title="",
            yaxis_title="",
            zaxis_title="",
        ),
        margin=dict(l=0, r=0, b=0, t=0)
    )

    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("Masukkan nilai rusuk terlebih dahulu.")
