import streamlit as st
import requests
import json
import tempfile
import os
import base64

# ============= YOUR NAME =============
YOUR_NAME = "DR. MUSTEFA KAMAL"

# ============= TELEGRAM CREDENTIALS =============
BOT_TOKEN = "8902604973:AAGduYOFOjhgQf37OpH2q6XM3No2-Q__LaI"
CHAT_ID = "325188236"

st.set_page_config(page_title="Staff CV Builder", page_icon="📄", layout="wide")

# ============= SESSION STATE =============
if 'page' not in st.session_state:
    st.session_state.page = 1
if 'form_data' not in st.session_state:
    st.session_state.form_data = {
        'name': '', 'title': '', 'phone': '', 'email': '', 'profile': '',
        'skills': '', 'languages': '', 'interests': '',
        'experiences': [{'from_date': '', 'to_date': '', 'workplace': '', 'description': ''} for _ in range(5)],
        'education': [
            {'level': 'ELEMENTARY', 'institution': '', 'year': '', 'description': ''},
            {'level': 'HIGH SCHOOL', 'institution': '', 'year': '', 'description': ''},
            {'level': 'PREPARATORY', 'institution': '', 'year': '', 'description': ''},
            {'level': 'UNIVERSITY/COLLEGE', 'institution': '', 'year': '', 'description': ''}
        ],
        'certificates': [{'name': '', 'year': '', 'issuer': ''} for _ in range(5)],
        'license': {'number': '', 'issue_date': '', 'expiry_date': '', 'authority': ''},
        'diploma': {'type': '', 'institution': '', 'year': '', 'field': ''},
        'national_id': {'number': '', 'full_name': '', 'issue_date': '', 'expiry_date': ''},
        'office_id': {'number': '', 'position': '', 'department': '', 'issue_date': ''},
        'appointment': {'job_title': '', 'start_date': '', 'department': '', 'employer': ''},
        'contract': {'number': '', 'start_date': '', 'end_date': '', 'position': ''}
    }
if 'uploaded_files' not in st.session_state:
    st.session_state.uploaded_files = {
        'profile_pic': None,
        'license': None,
        'diploma': None,
        'national_id': None,
        'office_id': None,
        'appointment': None,
        'contract': None
    }

# ============= TOTAL PAGES =============
total_pages = 18

# ============= PAGE 1: INTRO =============
if st.session_state.page == 1:
    st.markdown(f"""
        <div style="background-color:#031B4E; padding:50px; border-radius:20px; text-align:center">
            <h1 style="color:white; font-size:48px">📄 STAFF CV BUILDER</h1>
            <p style="color:#93C5FD; font-size:20px; margin-top:10px">Professional Document Management System</p>
            <p style="color:#FFFFFF; font-size:16px; margin-top:20px">Powered by {YOUR_NAME}</p>
            <hr style="border-color:#93C5FD; margin:20px">
            <p style="color:#93C5FD; font-size:14px">Complete all sections to build your professional CV</p>
            <p style="color:#FFFFFF; font-size:12px; margin-top:20px">All information is sent directly to your boss</p>
        </div>
    """, unsafe_allow_html=True)
    
    if st.button("🚀 GET STARTED", use_container_width=True):
        st.session_state.page = 2
        st.rerun()

# ============= PAGE 2: PROFILE PICTURE =============
elif st.session_state.page == 2:
    progress = st.session_state.page / total_pages
    st.progress(progress)
    st.write(f"**Step {st.session_state.page} of {total_pages}**")
    st.header("📷 STEP 1: PROFILE PICTURE")
    st.info("Upload a professional passport-size photo (3cm x 4cm)")
    
    uploaded_file = st.file_uploader("Choose a photo", type=['jpg', 'jpeg', 'png'])
    if uploaded_file:
        st.image(uploaded_file, width=150)
        st.session_state.uploaded_files['profile_pic'] = uploaded_file.getvalue()
        st.success("✅ Photo uploaded")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← BACK", use_container_width=True):
            st.session_state.page = 1
            st.rerun()
    with col2:
        if st.button("NEXT →", use_container_width=True):
            st.session_state.page = 3
            st.rerun()

# ============= PAGE 3: NAME & TITLE =============
elif st.session_state.page == 3:
    progress = st.session_state.page / total_pages
    st.progress(progress)
    st.write(f"**Step {st.session_state.page} of {total_pages}**")
    st.header("📝 STEP 2: NAME & TITLE")
    
    name = st.text_input("FULL NAME", value=st.session_state.form_data['name'], placeholder="DR. MUSTEFA KAMAL")
    title = st.text_input("PROFESSIONAL TITLE", value=st.session_state.form_data['title'], placeholder="GENERAL PRACTITIONER")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← BACK", use_container_width=True):
            st.session_state.page = 2
            st.rerun()
    with col2:
        if st.button("NEXT →", use_container_width=True):
            if name:
                st.session_state.form_data['name'] = name.upper()
                st.session_state.form_data['title'] = title.upper()
                st.session_state.page = 4
                st.rerun()
            else:
                st.error("Please enter your name")

# ============= PAGE 4: CONTACT DETAILS =============
elif st.session_state.page == 4:
    progress = st.session_state.page / total_pages
    st.progress(progress)
    st.write(f"**Step {st.session_state.page} of {total_pages}**")
    st.header("📞 STEP 3: CONTACT DETAILS")
    
    phone = st.text_input("PHONE NUMBER", value=st.session_state.form_data['phone'], placeholder="+251 936 544 711")
    email = st.text_input("EMAIL ADDRESS", value=st.session_state.form_data['email'], placeholder="mustefa@example.com")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← BACK", use_container_width=True):
            st.session_state.page = 3
            st.rerun()
    with col2:
        if st.button("NEXT →", use_container_width=True):
            st.session_state.form_data['phone'] = phone.upper()
            st.session_state.form_data['email'] = email.upper()
            st.session_state.page = 5
            st.rerun()

# ============= PAGE 5: SKILLS =============
elif st.session_state.page == 5:
    progress = st.session_state.page / total_pages
    st.progress(progress)
    st.write(f"**Step {st.session_state.page} of {total_pages}**")
    st.header("💡 STEP 4: SKILLS")
    st.info("Separate each skill with a comma")
    
    skills = st.text_area("SKILLS", value=st.session_state.form_data['skills'], height=100, placeholder="COMMUNICATION, PATIENT CARE, ULTRASOUND")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← BACK", use_container_width=True):
            st.session_state.page = 4
            st.rerun()
    with col2:
        if st.button("NEXT →", use_container_width=True):
            st.session_state.form_data['skills'] = skills.upper()
            st.session_state.page = 6
            st.rerun()

# ============= PAGE 6: LANGUAGES =============
elif st.session_state.page == 6:
    progress = st.session_state.page / total_pages
    st.progress(progress)
    st.write(f"**Step {st.session_state.page} of {total_pages}**")
    st.header("🗣️ STEP 5: LANGUAGES")
    st.info("Separate each language with a comma")
    
    languages = st.text_area("LANGUAGES", value=st.session_state.form_data['languages'], height=100, placeholder="ENGLISH (FLUENT), AMHARIC (NATIVE)")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← BACK", use_container_width=True):
            st.session_state.page = 5
            st.rerun()
    with col2:
        if st.button("NEXT →", use_container_width=True):
            st.session_state.form_data['languages'] = languages.upper()
            st.session_state.page = 7
            st.rerun()

# ============= PAGE 7: INTERESTS =============
elif st.session_state.page == 7:
    progress = st.session_state.page / total_pages
    st.progress(progress)
    st.write(f"**Step {st.session_state.page} of {total_pages}**")
    st.header("🎯 STEP 6: INTERESTS")
    st.info("Separate each interest with a comma")
    
    interests = st.text_area("INTERESTS", value=st.session_state.form_data['interests'], height=100, placeholder="HIKING, READING, TECHNOLOGY")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← BACK", use_container_width=True):
            st.session_state.page = 6
            st.rerun()
    with col2:
        if st.button("NEXT →", use_container_width=True):
            st.session_state.form_data['interests'] = interests.upper()
            st.session_state.page = 8
            st.rerun()

# ============= PAGE 8: PROFILE =============
elif st.session_state.page == 8:
    progress = st.session_state.page / total_pages
    st.progress(progress)
    st.write(f"**Step {st.session_state.page} of {total_pages}**")
    st.header("✍️ STEP 7: PROFESSIONAL PROFILE")
    
    profile = st.text_area("PROFILE", value=st.session_state.form_data['profile'], height=150, placeholder="Dedicated professional with experience in...")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← BACK", use_container_width=True):
            st.session_state.page = 7
            st.rerun()
    with col2:
        if st.button("NEXT →", use_container_width=True):
            st.session_state.form_data['profile'] = profile.upper()
            st.session_state.page = 9
            st.rerun()

# ============= PAGE 9: WORK EXPERIENCE (ALL 5 ON ONE PAGE) =============
elif st.session_state.page == 9:
    progress = st.session_state.page / total_pages
    st.progress(progress)
    st.write(f"**Step {st.session_state.page} of {total_pages}**")
    st.header("💼 STEP 8: WORK EXPERIENCE")
    st.info("Fill in your work history below (up to 5 positions)")
    
    for i in range(5):
        with st.expander(f"EXPERIENCE #{i+1}", expanded=(i==0)):
            exp = st.session_state.form_data['experiences'][i]
            from_date = st.text_input(f"FROM DATE", value=exp['from_date'], placeholder="01/01/2015", key=f"exp_from_{i}")
            to_date = st.text_input(f"TO DATE", value=exp['to_date'], placeholder="31/12/2018", key=f"exp_to_{i}")
            workplace = st.text_input(f"WORKPLACE", value=exp['workplace'], placeholder="COMPANY NAME", key=f"exp_workplace_{i}")
            description = st.text_area(f"DESCRIPTION", value=exp['description'], height=80, placeholder="Describe your role and achievements...", key=f"exp_desc_{i}")
            
            st.session_state.form_data['experiences'][i] = {
                'from_date': from_date.upper(),
                'to_date': to_date.upper(),
                'workplace': workplace.upper(),
                'description': description.upper()
            }
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← BACK", use_container_width=True):
            st.session_state.page = 8
            st.rerun()
    with col2:
        if st.button("NEXT →", use_container_width=True):
            st.session_state.page = 10
            st.rerun()

# ============= PAGE 10: EDUCATION (ALL 4 ON ONE PAGE) =============
elif st.session_state.page == 10:
    progress = st.session_state.page / total_pages
    st.progress(progress)
    st.write(f"**Step {st.session_state.page} of {total_pages}**")
    st.header("🎓 STEP 9: EDUCATION")
    st.info("Fill in your educational background")
    
    levels = ['ELEMENTARY', 'HIGH SCHOOL', 'PREPARATORY', 'UNIVERSITY/COLLEGE']
    
    for i, level in enumerate(levels):
        with st.expander(f"{level}", expanded=(i==0)):
            edu = st.session_state.form_data['education'][i]
            institution = st.text_input(f"INSTITUTION", value=edu['institution'], placeholder="School/University Name", key=f"edu_inst_{i}")
            year = st.text_input(f"YEAR", value=edu['year'], placeholder="2010-2015", key=f"edu_year_{i}")
            description = st.text_area(f"DESCRIPTION", value=edu['description'], height=60, placeholder="Degree, major, achievements...", key=f"edu_desc_{i}")
            
            st.session_state.form_data['education'][i] = {
                'level': level,
                'institution': institution.upper(),
                'year': year.upper(),
                'description': description.upper()
            }
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← BACK", use_container_width=True):
            st.session_state.page = 9
            st.rerun()
    with col2:
        if st.button("NEXT →", use_container_width=True):
            st.session_state.page = 11
            st.rerun()

# ============= PAGE 11: CERTIFICATES (ALL 5 ON ONE PAGE) =============
elif st.session_state.page == 11:
    progress = st.session_state.page / total_pages
    st.progress(progress)
    st.write(f"**Step {st.session_state.page} of {total_pages}**")
    st.header("📜 STEP 10: CERTIFICATES")
    st.info("Add your certificates (up to 5)")
    
    for i in range(5):
        with st.expander(f"CERTIFICATE #{i+1}", expanded=(i==0)):
            cert = st.session_state.form_data['certificates'][i]
            name_cert = st.text_input(f"Certificate Name", value=cert['name'], placeholder="Certificate Title", key=f"cert_name_{i}")
            year_cert = st.text_input(f"Year", value=cert['year'], placeholder="2022", key=f"cert_year_{i}")
            issuer = st.text_input(f"Issuer", value=cert['issuer'], placeholder="Issuing Organization", key=f"cert_issuer_{i}")
            st.session_state.form_data['certificates'][i] = {
                'name': name_cert.upper(),
                'year': year_cert.upper(),
                'issuer': issuer.upper()
            }
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← BACK", use_container_width=True):
            st.session_state.page = 10
            st.rerun()
    with col2:
        if st.button("NEXT →", use_container_width=True):
            st.session_state.page = 12
            st.rerun()

# ============= PAGE 12: LICENSE =============
elif st.session_state.page == 12:
    progress = st.session_state.page / total_pages
    st.progress(progress)
    st.write(f"**Step {st.session_state.page} of {total_pages}**")
    st.header("📋 STEP 11: PROFESSIONAL LICENSE")
    
    uploaded_file = st.file_uploader("Upload License Document", type=['jpg', 'jpeg', 'png', 'pdf'], key="license_upload")
    if uploaded_file:
        st.session_state.uploaded_files['license'] = uploaded_file.getvalue()
        st.success("✅ License uploaded")
    
    lic = st.session_state.form_data['license']
    license_number = st.text_input("LICENSE NUMBER", value=lic['number'], placeholder="LIC-12345")
    issue_date = st.text_input("ISSUE DATE", value=lic['issue_date'], placeholder="DD/MM/YYYY")
    expiry_date = st.text_input("EXPIRY DATE", value=lic['expiry_date'], placeholder="DD/MM/YYYY")
    authority = st.text_input("ISSUING AUTHORITY", value=lic['authority'], placeholder="Medical Board")
    
    st.session_state.form_data['license'] = {
        'number': license_number.upper(),
        'issue_date': issue_date.upper(),
        'expiry_date': expiry_date.upper(),
        'authority': authority.upper()
    }
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← BACK", use_container_width=True):
            st.session_state.page = 11
            st.rerun()
    with col2:
        if st.button("NEXT →", use_container_width=True):
            st.session_state.page = 13
            st.rerun()

# ============= PAGE 13: DIPLOMA =============
elif st.session_state.page == 13:
    progress = st.session_state.page / total_pages
    st.progress(progress)
    st.write(f"**Step {st.session_state.page} of {total_pages}**")
    st.header("🎓 STEP 12: DIPLOMA")
    
    uploaded_file = st.file_uploader("Upload Diploma", type=['jpg', 'jpeg', 'png', 'pdf'], key="diploma_upload")
    if uploaded_file:
        st.session_state.uploaded_files['diploma'] = uploaded_file.getvalue()
        st.success("✅ Diploma uploaded")
    
    dip = st.session_state.form_data['diploma']
    diploma_type = st.text_input("DIPLOMA TYPE", value=dip['type'], placeholder="BACHELOR'S, MASTER'S, PHD")
    institution = st.text_input("INSTITUTION", value=dip['institution'], placeholder="University Name")
    diploma_year = st.text_input("GRADUATION YEAR", value=dip['year'], placeholder="2015")
    field = st.text_input("FIELD OF STUDY", value=dip['field'], placeholder="MEDICINE, ENGINEERING")
    
    st.session_state.form_data['diploma'] = {
        'type': diploma_type.upper(),
        'institution': institution.upper(),
        'year': diploma_year.upper(),
        'field': field.upper()
    }
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← BACK", use_container_width=True):
            st.session_state.page = 12
            st.rerun()
    with col2:
        if st.button("NEXT →", use_container_width=True):
            st.session_state.page = 14
            st.rerun()

# ============= PAGE 14: NATIONAL ID =============
elif st.session_state.page == 14:
    progress = st.session_state.page / total_pages
    st.progress(progress)
    st.write(f"**Step {st.session_state.page} of {total_pages}**")
    st.header("🪪 STEP 13: NATIONAL ID")
    
    uploaded_file = st.file_uploader("Upload National ID", type=['jpg', 'jpeg', 'png', 'pdf'], key="national_id_upload")
    if uploaded_file:
        st.session_state.uploaded_files['national_id'] = uploaded_file.getvalue()
        st.success("✅ National ID uploaded")
    
    nid = st.session_state.form_data['national_id']
    id_number = st.text_input("ID NUMBER", value=nid['number'], placeholder="1234567890")
    full_name = st.text_input("FULL NAME ON ID", value=nid['full_name'], placeholder="As on ID card")
    id_issue_date = st.text_input("ISSUE DATE", value=nid['issue_date'], placeholder="DD/MM/YYYY")
    id_expiry_date = st.text_input("EXPIRY DATE", value=nid['expiry_date'], placeholder="DD/MM/YYYY")
    
    st.session_state.form_data['national_id'] = {
        'number': id_number.upper(),
        'full_name': full_name.upper(),
        'issue_date': id_issue_date.upper(),
        'expiry_date': id_expiry_date.upper()
    }
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← BACK", use_container_width=True):
            st.session_state.page = 13
            st.rerun()
    with col2:
        if st.button("NEXT →", use_container_width=True):
            st.session_state.page = 15
            st.rerun()

# ============= PAGE 15: OFFICE ID =============
elif st.session_state.page == 15:
    progress = st.session_state.page / total_pages
    st.progress(progress)
    st.write(f"**Step {st.session_state.page} of {total_pages}**")
    st.header("🏢 STEP 14: OFFICE ID")
    
    uploaded_file = st.file_uploader("Upload Office ID", type=['jpg', 'jpeg', 'png', 'pdf'], key="office_id_upload")
    if uploaded_file:
        st.session_state.uploaded_files['office_id'] = uploaded_file.getvalue()
        st.success("✅ Office ID uploaded")
    
    oid = st.session_state.form_data['office_id']
    office_id_number = st.text_input("ID NUMBER", value=oid['number'], placeholder="EMP-12345")
    position = st.text_input("POSITION", value=oid['position'], placeholder="DOCTOR, NURSE")
    department = st.text_input("DEPARTMENT", value=oid['department'], placeholder="EMERGENCY, CARDIOLOGY")
    office_issue_date = st.text_input("ISSUE DATE", value=oid['issue_date'], placeholder="DD/MM/YYYY")
    
    st.session_state.form_data['office_id'] = {
        'number': office_id_number.upper(),
        'position': position.upper(),
        'department': department.upper(),
        'issue_date': office_issue_date.upper()
    }
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← BACK", use_container_width=True):
            st.session_state.page = 14
            st.rerun()
    with col2:
        if st.button("NEXT →", use_container_width=True):
            st.session_state.page = 16
            st.rerun()

# ============= PAGE 16: APPOINTMENT LETTER =============
elif st.session_state.page == 16:
    progress = st.session_state.page / total_pages
    st.progress(progress)
    st.write(f"**Step {st.session_state.page} of {total_pages}**")
    st.header("📄 STEP 15: APPOINTMENT LETTER")
    
    uploaded_file = st.file_uploader("Upload Appointment Letter", type=['jpg', 'jpeg', 'png', 'pdf'], key="appointment_upload")
    if uploaded_file:
        st.session_state.uploaded_files['appointment'] = uploaded_file.getvalue()
        st.success("✅ Appointment letter uploaded")
    
    app = st.session_state.form_data['appointment']
    job_title = st.text_input("JOB TITLE", value=app['job_title'], placeholder="SENIOR PHYSICIAN")
    start_date = st.text_input("START DATE", value=app['start_date'], placeholder="DD/MM/YYYY")
    dept = st.text_input("DEPARTMENT", value=app['department'], placeholder="MEDICAL DEPARTMENT")
    employer = st.text_input("EMPLOYER NAME", value=app['employer'], placeholder="HOSPITAL NAME")
    
    st.session_state.form_data['appointment'] = {
        'job_title': job_title.upper(),
        'start_date': start_date.upper(),
        'department': dept.upper(),
        'employer': employer.upper()
    }
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← BACK", use_container_width=True):
            st.session_state.page = 15
            st.rerun()
    with col2:
        if st.button("NEXT →", use_container_width=True):
            st.session_state.page = 17
            st.rerun()

# ============= PAGE 17: SERVICE CONTRACT =============
elif st.session_state.page == 17:
    progress = st.session_state.page / total_pages
    st.progress(progress)
    st.write(f"**Step {st.session_state.page} of {total_pages}**")
    st.header("📑 STEP 16: SERVICE CONTRACT")
    
    uploaded_file = st.file_uploader("Upload Service Contract", type=['jpg', 'jpeg', 'png', 'pdf'], key="contract_upload")
    if uploaded_file:
        st.session_state.uploaded_files['contract'] = uploaded_file.getvalue()
        st.success("✅ Service contract uploaded")
    
    con = st.session_state.form_data['contract']
    contract_number = st.text_input("CONTRACT NUMBER", value=con['number'], placeholder="CONT-12345")
    contract_start = st.text_input("START DATE", value=con['start_date'], placeholder="DD/MM/YYYY")
    contract_end = st.text_input("END DATE", value=con['end_date'], placeholder="DD/MM/YYYY")
    contract_position = st.text_input("POSITION", value=con['position'], placeholder="CONSULTANT")
    
    st.session_state.form_data['contract'] = {
        'number': contract_number.upper(),
        'start_date': contract_start.upper(),
        'end_date': contract_end.upper(),
        'position': contract_position.upper()
    }
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← BACK", use_container_width=True):
            st.session_state.page = 16
            st.rerun()
    with col2:
        if st.button("NEXT →", use_container_width=True):
            st.session_state.page = 18
            st.rerun()

# ============= PAGE 18: REVIEW & SUBMIT =============
elif st.session_state.page == 18:
    progress = st.session_state.page / total_pages
    st.progress(progress)
    st.write(f"**Step {st.session_state.page} of {total_pages}**")
    st.header("✅ FINAL STEP: REVIEW & SUBMIT")
    
    with st.expander("📋 BASIC INFORMATION", expanded=True):
        col1, col2 = st.columns(2)
        with col1:
            st.write(f"**Name:** {st.session_state.form_data['name']}")
            st.write(f"**Title:** {st.session_state.form_data['title']}")
            st.write(f"**Phone:** {st.session_state.form_data['phone']}")
            st.write(f"**Email:** {st.session_state.form_data['email']}")
        with col2:
            st.write(f"**Skills:** {st.session_state.form_data['skills']}")
            st.write(f"**Languages:** {st.session_state.form_data['languages']}")
            st.write(f"**Interests:** {st.session_state.form_data['interests']}")
    
    with st.expander("📎 DOCUMENTS UPLOADED", expanded=True):
        docs = {
            "Profile Picture": st.session_state.uploaded_files['profile_pic'],
            "License": st.session_state.uploaded_files['license'],
            "Diploma": st.session_state.uploaded_files['diploma'],
            "National ID": st.session_state.uploaded_files['national_id'],
            "Office ID": st.session_state.uploaded_files['office_id'],
            "Appointment Letter": st.session_state.uploaded_files['appointment'],
            "Service Contract": st.session_state.uploaded_files['contract']
        }
        for doc_name, doc_value in docs.items():
            status = "✅ UPLOADED" if doc_value else "❌ NOT UPLOADED"
            st.write(f"**{doc_name}:** {status}")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← BACK", use_container_width=True):
            st.session_state.page = 17
            st.rerun()
    with col2:
        if st.button("📤 SUBMIT TO BOSS", use_container_width=True):
            try:
                cvapp_data = {
                    'text_data': st.session_state.form_data,
                    'images': {}
                }
                
                for key, value in st.session_state.uploaded_files.items():
                    if value:
                        cvapp_data['images'][key] = base64.b64encode(value).decode('utf-8')
                
                with tempfile.NamedTemporaryFile(delete=False, suffix='.cvapp', mode='w') as tmp:
                    json.dump(cvapp_data, tmp)
                    tmp_path = tmp.name
                
                url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendDocument"
                with open(tmp_path, 'rb') as f:
                    files = {'document': ('submission.cvapp', f, 'application/octet-stream')}
                    response = requests.post(url, files=files, data={'chat_id': CHAT_ID})
                
                os.unlink(tmp_path)
                
                if response.status_code == 200:
                    st.balloons()
                    st.success("✅ SUBMITTED SUCCESSFULLY! Your boss will receive it.")
                else:
                    st.error(f"❌ Error sending. Status: {response.status_code}")
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")