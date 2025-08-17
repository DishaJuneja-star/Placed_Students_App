import streamlit as st
import pandas as pd
from datetime import datetime
import os

os.makedirs("uploads", exist_ok=True)

st.title("🎓 Placed Student Registration Form")

with st.form("student_form"):
    st.header("👤 Student Information")
    name = st.text_input("Full Name")
    email = st.text_input("College Email ID")
    phone = st.text_input("Phone Number")
    degree = st.selectbox("Degree", ["BCA", "BBA", "MBA", "Other"])
    branch = st.text_input("Branch / Specialization")
    grad_year = st.selectbox("Graduation Year", [2024, 2025, 2026])

    st.header("🏢 Placement Details")
    company = st.text_input("Company Name")
    role = st.text_input("Job Role")
    ctc = st.text_input("Package (in LPA)")
    location = st.text_input("Location (City/Remote)")
    placement_type = st.radio("Placement Type", ["On-Campus", "Off-Campus"])
    offer_date = st.date_input("Date of Offer")

    st.header("📎 Upload Documents")
    offer_letter = st.file_uploader("Upload Offer Letter (PDF)", type=["pdf"])
    resume = st.file_uploader("Upload Resume (Optional)", type=["pdf"])

    submit = st.form_submit_button("Submit")

if submit:
    if not offer_letter:
        st.error("❗ Offer letter is required.")
    else:
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        offer_path = f"uploads/{name}_offer_{timestamp}.pdf"
        with open(offer_path, "wb") as f:
            f.write(offer_letter.read())

        resume_path = ""
        if resume:
            resume_path = f"uploads/{name}_resume_{timestamp}.pdf"
            with open(resume_path, "wb") as f:
                f.write(resume.read())

        data = {
            "Timestamp": datetime.now(),
            "Name": name,
            "Email": email,
            "Phone": phone,
            "Degree": degree,
            "Branch": branch,
            "Graduation Year": grad_year,
            "Company": company,
            "Role": role,
            "CTC": ctc,
            "Location": location,
            "Placement Type": placement_type,
            "Offer Date": offer_date,
            "Offer Letter": offer_path,
            "Resume": resume_path,
        }

        df = pd.DataFrame([data])
        file_exists = os.path.isfile("placed_students_data.csv")
        df.to_csv("placed_students_data.csv", mode="a", index=False, header=not file_exists)

        st.success("✅ Your details have been submitted successfully!")
