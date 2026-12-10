"""Show measured evaluation runs only; do not imply benchmark results."""
import json

import streamlit as st

from database.db import Database


def render(db: Database) -> None:
    st.title("Đánh giá")
    with db.connect() as connection:
        runs = connection.execute("SELECT * FROM evaluation_runs ORDER BY created_at DESC").fetchall()
    if not runs:
        st.info("No measured evaluation results available.")
        return
    for run in runs:
        st.subheader(f"{run['dataset_name']} · {run['created_at']}")
        try:
            st.json(json.loads(run["metrics"]))
            st.caption(f"Model: {run['model_name'] or 'không ghi nhận'}")
        except (ValueError, TypeError):
            st.warning("Bản ghi metric không phải JSON hợp lệ.")
