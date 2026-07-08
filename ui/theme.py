from pathlib import Path
import streamlit as st


class Theme:
    """
    Loads the global UI theme.
    """

    @staticmethod
    def setup():

        st.set_page_config(
            page_title="Retail AI Agent",
            page_icon="🛍️",
            layout="wide",
            initial_sidebar_state="expanded",
        )

        Theme.load_css()

    @staticmethod
    def load_css():

        css_file = (
            Path(__file__).parent.parent
            / "assets"
            / "style.css"
        )

        if css_file.exists():

            with open(css_file, "r", encoding="utf-8") as f:

                st.markdown(
                    f"<style>{f.read()}</style>",
                    unsafe_allow_html=True,
                )

        Theme.hide_streamlit_style()

    @staticmethod
    def hide_streamlit_style():

        st.markdown(
            """
<style>

/* Hide Streamlit Header */

header{
    visibility:hidden;
}

/* Hide Footer */

footer{
    visibility:hidden;
}

/* Hide Main Menu */

#MainMenu{
    visibility:hidden;
}

/* Remove Top Padding */

.block-container{

    padding-top:1.5rem;

}

/* Chat Width */

[data-testid="stChatMessage"]{

    width:100%;

}

/* Better Button */

.stButton>button{

    transition:.2s;

}

.stButton>button:hover{

    transform:translateY(-2px);

}

/* Rounded Inputs */

input,
textarea{

    border-radius:12px !important;

}

/* Better Scrollbar */

::-webkit-scrollbar{

    width:8px;

}

::-webkit-scrollbar-thumb{

    background:#c6c6c6;

    border-radius:20px;

}

::-webkit-scrollbar-thumb:hover{

    background:#9d9d9d;

}

</style>
            """,
            unsafe_allow_html=True,
        )