# 🤖 Iron Man AR Viewer

Web-based Augmented Reality app yang membolehkan model 3D Iron Man berinteraksi dengan tangan secara real-time menggunakan webcam.

## Features

- 📷 **Camera Background** — webcam feed jadi background AR
- ✋ **Tangan Kiri** — Iron Man duduk atas telapak tangan kiri
- 🤚 **Tangan Kanan Terbuka** — Iron Man muncul / hilang
- 🔄 **Tangan Kanan Rotate** — pusing tangan = Iron Man rotate 360°

## Tech Stack

- [Three.js](https://threejs.org/) — 3D rendering
- [MediaPipe Hands](https://developers.google.com/mediapipe/solutions/vision/hand_landmarker) — AI hand tracking
- [Streamlit](https://streamlit.io/) — deployment platform

## Run Locally

```bash
pip install streamlit
streamlit run app.py
```

## Deploy

Deployed via [Streamlit Cloud](https://share.streamlit.io)
