import streamlit as st
import requests
import time

# 1. Setup the page layout
st.set_page_config(page_title="Superclaims AI", page_icon="🏥", layout="wide")

# 2. Add a premium header
st.title("🏥 Superclaims: AI Medical Claim Processor")
st.markdown("Upload a scanned claim, ID, or itemized bill to instantly extract structured data using our high-speed OCR and LangGraph AI agents.")
st.divider()

# 3. Create the upload section
col_upload, col_empty = st.columns([1, 1])
with col_upload:
    st.subheader("1. Upload Document")
    claim_id = st.text_input("Enter Claim ID (Optional)", value="CLM-2025-001")
    uploaded_file = st.file_uploader("Upload Scanned PDF", type=["pdf"])
    process_button = st.button("🚀 Process Claim", type="primary", use_container_width=True)

# 4. What happens when you click the button
if process_button:
    if uploaded_file is not None:
        
        # --- THE PREMIUM PROGRESS UI ---
        # This replaces the boring spinner with an interactive status box
        with st.status("🤖 Initializing AI Pipeline...", expanded=True) as status:
            
            st.write("📥 Securely uploading document...")
            time.sleep(0.5) # Tiny pause for visual effect
            
            st.write("🔍 Firing up High-Speed Local OCR Scanner...")
            
            # Package the file
            files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "application/pdf")}
            data = {"claim_id": claim_id}
            
            try:
                st.write("🧠 Sorter Agent is classifying pages...")
                st.write("⚡ Parallel Expert Agents (ID, Discharge, Billing) are extracting data...")
                
                # Knock on the FastAPI door
                response = requests.post("http://127.0.0.1:8000/api/process", files=files, data=data)
                result = response.json()
                
                # Close the status box with a success message!
                status.update(label="✅ AI Extraction Complete!", state="complete", expanded=False)
                
                # Show a premium popup notification
                st.toast("Data successfully extracted and verified!", icon="🎉")
                
                st.divider()
                
                # Safely extract the data
                pat_data = result.get("patient_identity") or {}
                disc_data = result.get("discharge_summary") or {}
                bill_data = result.get("billing_details") or {}
                
                # 5. Display the results in a beautiful, human-readable format!
                st.subheader("📊 Extraction Results")
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.markdown("### 👤 Patient Identity")
                    if pat_data:
                        st.markdown(f"**Name:** {pat_data.get('patient_name', 'N/A')}")
                        st.markdown(f"**Date of Birth:** {pat_data.get('dob', 'N/A')}")
                        st.markdown(f"**ID Number:** {pat_data.get('id_number', 'N/A')}")
                        st.markdown(f"**Policy Number:** {pat_data.get('policy_number', 'N/A')}")
                    else:
                        st.info("No patient identity data found on these pages.")
                        
                with col2:
                    st.markdown("### 🩺 Discharge Summary")
                    if disc_data:
                        st.markdown(f"**Diagnosis:** {disc_data.get('diagnosis', 'N/A')}")
                        st.markdown(f"**Admit Date:** {disc_data.get('admit_date', 'N/A')}")
                        st.markdown(f"**Discharge Date:** {disc_data.get('discharge_date', 'N/A')}")
                        st.markdown(f"**Attending Physician:** {disc_data.get('physician_details', 'N/A')}")
                    else:
                        st.info("No discharge summary data found on these pages.")
                        
                with col3:
                    st.markdown("### 💰 Billing Details")
                    if bill_data:
                        # Massive, premium-looking total metric
                        total = bill_data.get("total_amount", "$0.00")
                        st.metric(label="Total Claim Amount", value=total)
                        
                        # Display the list of items as a clean, interactive table
                        items = bill_data.get("items", [])
                        if items:
                            st.markdown("**Itemized Charges:**")
                            st.dataframe(items, use_container_width=True, hide_index=True)
                    else:
                        st.metric(label="Total Claim Amount", value="$0.00")
                        st.info("No billing data found on these pages.")
                        
            except Exception as e:
                status.update(label="🚨 Pipeline Failed!", state="error", expanded=True)
                st.error("Could not connect to the backend. Make sure `python main.py` is running in your other terminal!")
    else:
        st.error("Please upload a PDF file first!")