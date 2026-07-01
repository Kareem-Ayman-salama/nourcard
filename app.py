"""Streamlit landing page for the breast cancer graduation project."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

import streamlit as st


@dataclass(frozen=True)
class AppConfig:
    """Application configuration loaded from environment variables.

    Attributes:
        project_url: Public URL for the interactive Streamlit demo.
        poster_path: Local path to the graduation project poster image.
    """

    project_url: str
    poster_path: Path


def load_config() -> AppConfig:
    """Load app configuration.

    Returns:
        AppConfig: Runtime configuration for the Streamlit app.
    """

    return AppConfig(
        project_url=os.getenv(
            "PROJECT_URL",
            "https://gradution-project-9j3q8ayxmecbxctz2breiy.streamlit.app/",
        ),
        poster_path=Path("assets") / "breast-cancer-project-poster.png",
    )


def configure_page() -> None:
    """Configure the Streamlit page metadata."""

    st.set_page_config(
        page_title="Breast Cancer AI Decision Support System",
        page_icon=":ribbon:",
        layout="centered",
        initial_sidebar_state="collapsed",
    )


def render_header() -> None:
    """Render the project header."""

    st.title("Breast Cancer AI Decision Support System")
    st.caption("Graduation Project 2026 | Biomedical Engineering")


def render_project_summary() -> None:
    """Render a concise project summary."""

    st.markdown(
        """
        An explainable AI decision support system for breast cancer that helps
        with risk assessment, survival prediction, subtype prediction,
        recurrence prediction, and therapeutic support using clinical and gene
        expression data.
        """
    )


def render_poster(config: AppConfig) -> None:
    """Render the project poster.

    Args:
        config: Runtime application configuration.
    """

    if config.poster_path.exists():
        st.image(str(config.poster_path), use_container_width=True)
        return

    st.warning("Project poster image is not available.")


def render_call_to_action(config: AppConfig) -> None:
    """Render the interactive demo link.

    Args:
        config: Runtime application configuration.
    """

    st.link_button(
        "Try the Interactive System",
        config.project_url,
        use_container_width=True,
    )
    st.markdown(f"[Open demo directly]({config.project_url})")


def main() -> None:
    """Run the Streamlit application."""

    config = load_config()
    configure_page()
    render_header()
    render_project_summary()
    render_poster(config)
    render_call_to_action(config)


if __name__ == "__main__":
    main()
