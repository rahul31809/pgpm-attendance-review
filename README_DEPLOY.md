# PGPM Attendance Review: Streamlit wrapper

`streamlit_app.py` embeds the unchanged, self-contained prototype `pgpm_attendance_demo.html` in a Streamlit page. All logic runs in the visitor's browser; the Streamlit server only serves the page. The data is synthetic.

## Files
- `streamlit_app.py`: the wrapper (page config, full-width layout, embeds the HTML)
- `pgpm_attendance_demo.html`: a copy of the prototype. If you change the original in the parent folder, copy it here again.
- `requirements.txt`: pins `streamlit==1.68.0`, the version the smoke test was run on
- `.streamlit/config.toml`: headless mode, usage stats off, purple/orange theme

## Run locally
```
pip install -r requirements.txt
streamlit run streamlit_app.py
```
Opens at http://localhost:8501.

## Deploy on Streamlit Community Cloud (needs your own GitHub and Streamlit accounts)
1. Put the contents of this folder in a GitHub repository (the four files above).
2. On share.streamlit.io choose "New app", pick the repository, and set the main file to `streamlit_app.py`.
3. Choose who can view it (public link or restricted viewers) in the app's sharing settings.
4. Do not put real student data in the repository or the app. Everything here is synthetic.

## What was tested (local run, Chrome, Streamlit 1.68, 10 Dec 2026)
- Page loads and the prototype renders full-width inside the iframe.
- The iframe permits scripts, same-origin storage and downloads.
- Self-checks inside the iframe: 27 of 27 checks, 80 of 80 assertions passed.
- Logging an action works. The saved state survived a full page reload (browser localStorage inside the iframe).
- Export review log reported a started CSV download. The file itself was not opened.

## Not tested
- The deployed Community Cloud link (not created).
- Other browsers; storage behaviour where a browser blocks third-party or embedded storage (the app then falls back to in-memory state and shows its notice).
- Whether the CSV download is saved by every browser from inside an embedded iframe.
- Mobile browsers. The embedded frame has a fixed height of 1000 px and scrolls internally.

## Notes
- Saved review state is per browser, not shared between users. Two people on the same link do not see each other's actions.
- The banner still says "Offline demonstration". It remains accurate that the app has no live ERP connection and sends no data anywhere, but "offline" is less literal when hosted. Edit the banner text in the HTML if you want different wording.

## QA handoff fixes (10 Dec 2026)
- Streamlit is pinned to 1.68.0. `components.html` is deprecated in newer releases; `st.iframe` exists in 1.68 but has not been tested with this app, so the wrapper still uses `components.html`. Test `st.iframe` before switching or loosening the pin.
- The prototype now has 30 self-checks (94 assertions), all passing in Chrome against a local server. Still to do on the live app: guided demo at laptop and phone width, real clipboard copy, opening the downloaded CSV and JSON, and a two-real-tab conflict test.
- Remember to re-copy `pgpm_attendance_demo.html` here after any change to the original.
