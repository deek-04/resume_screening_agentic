import streamlit as st
import requests
import json
import re

st.title("Resume Screening App")

uploaded_file = st.file_uploader(
    "Upload a resume (PDF)",
    type="pdf"
)

if uploaded_file is not None:

    st.success(
        f"File uploaded successfully: {uploaded_file.name}"
    )

    if st.button("Process Resume"):

        response = requests.post(
            "http://localhost:8001/screening/",
            files={
                "resume": uploaded_file
            }
        )

        if response.status_code == 200:

            response_data = response.json()

            print(response_data)

            # Handle string response
            if isinstance(response_data, str):

                json_match = re.search(
                    r'\{.*?\}',
                    response_data,
                    re.DOTALL
                )

                if json_match:

                    response_data = json.loads(
                        json_match.group()
                    )

                else:

                    st.error(
                        "Could not parse response"
                    )

                    st.stop()

            st.success(
                "Resume processed successfully!"
            )

            st.write(
                "### Candidate Status:"
            )

            st.write(
                response_data.get(
                    "candidate_status",
                    "Unknown"
                )
            )

            st.write(
                "### Feedback:"
            )

            st.write(
                response_data.get(
                    "reason",
                    "Not Available"
                )
            )

            st.write(
                "### Skills Matched:"
            )

            st.write(
                f"{response_data.get('skill_match_percentage',0)}%"
            )

        else:

            st.error(
                response.text
            )