import streamlit as st
import pandas as pd

from src.google_loaders import (
    load_google_doc_as_text,
    load_google_sheet_as_dataframe
)
from src.email_agents import generate_team_email


st.set_page_config(
    page_title="AI Team Email Agent",
    page_icon="✉️",
    layout="wide"
)

st.title("✉️ AI Team Email Agent")

st.write(
    "Generate one collective email from a Google Docs template, "
    "a Google Sheet team list, and a referenced quote."
)


doc_url = st.text_input("Google Docs template URL")
sheet_url = st.text_input("Google Sheets team URL")

quote = st.text_area("Quote to include in the email", height=120)
book_title = st.text_input("Book title")
book_page = st.text_input("Book page")

email_column = st.text_input(
    "Name of the email column in the sheet",
    value="email"
)


if st.button("Load template and team"):
    try:
        template = load_google_doc_as_text(doc_url)
        df = load_google_sheet_as_dataframe(sheet_url)

        st.session_state["template"] = template
        st.session_state["team_df"] = df

        st.success("Template and team data loaded successfully.")

        st.subheader("Template preview")
        st.text_area("Loaded template", template, height=250)

        st.subheader("Team data preview")
        st.dataframe(df.head())

    except Exception as e:
        st.error(f"Error while loading template or team data: {e}")


if "template" in st.session_state and "team_df" in st.session_state:
    df = st.session_state["team_df"]

    if email_column not in df.columns:
        st.error(f"Column '{email_column}' not found in the sheet.")

    else:
        recipients = (
            df[email_column]
            .dropna()
            .astype(str)
            .unique()
            .tolist()
        )

        recipients_string = ", ".join(recipients)

        st.subheader("Recipients")
        st.text_area("To", recipients_string, height=100)

        if st.button("Generate one team email"):
            try:
                team_data = df.to_dict(orient="records")

                with st.spinner("Generating team email..."):
                    email = generate_team_email(
                        template=st.session_state["template"],
                        team_data=team_data,
                        quote=quote,
                        book_title=book_title,
                        book_page=book_page,
                    )

                st.session_state["generated_email"] = email
                st.session_state["recipients_string"] = recipients_string

                st.success("Email generated successfully.")

            except Exception as e:
                st.error(f"Error while generating email: {e}")


if "generated_email" in st.session_state:
    email = st.session_state["generated_email"]
    recipients_string = st.session_state.get("recipients_string", "")

    st.subheader("Generated email")

    subject = st.text_input(
        "Subject",
        value=email.get("subject", "")
    )

    body = st.text_area(
        "Body",
        value=email.get("body", ""),
        height=400
    )

    output = pd.DataFrame([{
        "to": recipients_string,
        "subject": subject,
        "body": body,
        "recipients_summary": email.get("recipients_summary", "")
    }])

    csv = output.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download final email as CSV",
        data=csv,
        file_name="team_email.csv",
        mime="text/csv"
    )