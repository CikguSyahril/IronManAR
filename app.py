import streamlit as st
import base64
import pathlib

st.set_page_config(
    page_title="Iron Man AR Viewer",
    page_icon="🤖",
    layout="wide"
)

# Load GLB file dan convert ke base64
glb_path = pathlib.Path(__file__).parent / "iron_man.glb"
with open(glb_path, "rb") as f:
    glb_b64 = base64.b64encode(f.read()).decode("utf-8")

# Load HTML viewer
html_path = pathlib.Path(__file__).parent / "ironman_viewer.html"
html_content = html_path.read_text(encoding="utf-8")

# Replace path GLB dengan base64 data URL
html_content = html_content.replace(
    "'iron_man.glb'",
    f"'data:model/gltf-binary;base64,{glb_b64}'"
)

# Serve dalam Streamlit
st.components.v1.html(html_content, height=800, scrolling=False)
