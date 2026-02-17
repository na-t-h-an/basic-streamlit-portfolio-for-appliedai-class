import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Nathan Xander Lada | Portfolio",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- HEADER SECTION ---
_, header_col, _ = st.columns([0.1, 0.8, 0.1])
with header_col:
    st.title("Nathan Xander Lada")
    st.subheader("Information Technology Graduate | Aspiring Quality Assurance Associate")
    st.write("Cebu Institute of Technology – University | Class of 2025 - 2026")
    st.divider()

# --- SIDEBAR ---
with st.sidebar:
    st.header("Contact Information")
    st.write("Location: Cebu City, Philippines")
    st.write("Email: nathanxanderlada@gmail.com")
    st.write("---")
    st.write("Education")
    st.caption("BS in Information Technology")
    st.caption("CIT - University")
    st.write("---")
    st.info("Currently seeking opportunities in Quality Assurance and Software Testing starting June 2026.")

# --- MAIN CONTENT LAYOUT ---
_, main_col, _ = st.columns([0.1, 0.8, 0.1])

with main_col:
    tab_bio, tab_portfolio, tab_skills, tab_contact = st.tabs([
        "Biography", 
        "Development Portfolio", 
        "Technical Inventory",
        "Contact" 
    ])

    # --- BIOGRAPHY TAB ---
    with tab_bio:
        with st.container(border=True):
            col1, col2 = st.columns([1, 2], gap="large")
            with col1:
                st.image("profile.png", caption="Nathan - Candidate for Graduation", use_container_width=True)
            with col2:
                st.header("Summary")
                st.write("""
                As a graduating Information Technology student from Cebu Institute of Technology – University, 
                I have developed a strong foundation in software development and systems analysis. 
                While my academic training involved full-stack development, my professional goal is 
                to pivot into Quality Assurance (QA).
                
                I am driven by a commitment to software excellence, bug-free deployment, and 
                user-centric design. My experience as a Project Leader and Backend Lead 
                for complex systems has given me the 'developer's eye' necessary to identify 
                critical edge cases and vulnerabilities.
                """)

        st.write("---")
        st.header("Interests & Disciplines")
        st.write("My endurance hobbies translate directly to the discipline and focus required for QA roles.")
        
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Running", "Stamina")
        m2.metric("Cycling", "Consistency")
        m3.metric("Swimming", "Precision")
        m4.metric("Touring", "Navigation")

    # --- PORTFOLIO TAB ---
    with tab_portfolio:
        st.header("Academic & Technical Projects")
        
        # --- CAPSTONE HIGHLIGHT (STDE) ---
        with st.container(border=True):
            st.subheader("Capstone: Software Testing Document Evaluator (STDE)")
            st.write("**Role: Project Leader | Backend & Architecture Lead**")
            st.info("**Technical Specialization: AI Integration and Token Optimization**")
            
            c_col1, c_col2 = st.columns(2)
            with c_col1:
                st.markdown("**AI Integration**")
                st.write("""
                Implemented advanced AI models to analyze testing documentation 
                consistency, ensuring test cases accurately reflect requirements.
                """)
            with c_col2:
                st.markdown("**Token Optimization**")
                st.write("""
                Developed logic to optimize prompt tokens, reducing computational 
                overhead and API costs by approximately 30%.
                """)
            st.link_button("View STDE Repository", "https://github.com/Shanta413/STDE")

        # --- BLOCKNOTES HIGHLIGHT (Blockchain) ---
        with st.container(border=True):
            st.subheader("BlockNotes: Blockchain Notes Application")
            st.write("**Role: Backend Lead**")
            st.info("**Technical Specialization: Full Wallet Functionality and ADA Transactions**")
            
            b_col1, b_col2 = st.columns(2)
            with b_col1:
                st.markdown("**ADA Transactions**")
                st.write("""
                Successfully implemented end-to-end sending and receiving of ADA 
                on the Cardano Testnet (Preprod) using the Blockfrost API.
                """)
            with b_col2:
                st.markdown("**Wallet Integration**")
                st.write("""
                Responsible for core wallet functions and Lace integration, 
                managing secure transaction signing and balance synchronization.
                """)
            st.link_button("View BlockNotes Project", "https://github.com/Lumity-13/notes-application-blockchain")

        # --- BUSMATE HIGHLIGHT (Ticketing & Payments) ---
        with st.container(border=True):
            st.subheader("BusMate: Online Ticketing System")
            st.write("**Role: Backend Lead | Payment & Ticketing Specialist**")
            st.info("**Technical Specialization: Payment Integration and Automated Ticket Generation**")
            
            p_col1, p_col2 = st.columns(2)
            with p_col1:
                st.markdown("**Secure Payments**")
                st.write("""
                Engineered the backend logic for secure payment processing, ensuring 
                transaction reliability across the ticketing lifecycle.
                """)
            with p_col2:
                st.markdown("**Digital Ticketing**")
                st.write("""
                Developed the automated ticket generator, including unique QR code 
                creation and dynamic PDF generation for user confirmations.
                """)
            st.link_button("View BusMate Repository", "https://github.com/moshiverse/BusMate-OnlineTicketingSystem-IT342-G01-Group6")

        st.write("---")
        
        # --- FOUNDATIONAL MINI PROJECT ---
        with st.container(border=True):
            st.subheader("Foundational Project: School Event Calendar")
            st.caption("Mini Project | Kickstarted Full-stack Journey")
            st.write("""
            A foundational project that introduced me to the interaction between backend 
            and frontend development. This application focuses primarily on robust API 
            connections to manage and sync real-time educational event data.
            """)
            st.link_button("View GitHub", "https://github.com/na-t-h-an/schooleventcalendar")

    # --- SKILLS TAB ---
    with tab_skills:
        with st.container(border=True):
            st.header("Technical Inventory")
            col_lang, col_tools = st.columns(2)
            with col_lang:
                st.subheader("Programming Languages")
                st.write("C / C++")
                st.progress(40)
                st.write("Java")
                st.progress(80)
                st.write("JavaScript")
                st.progress(80)
            with col_tools:
                st.subheader("Web & Databases")
                st.write("ReactJS")
                st.progress(70)
                st.write("MySQL")
                st.progress(60)
                st.write("Streamlit Framework")
                st.progress(30)

    # --- CONTACT TAB ---
    with tab_contact:
        st.header("Inquiry")
        with st.form("contact"):
            name = st.text_input("Name")
            msg = st.text_area("Message")
            btn = st.form_submit_button("Submit")
            if btn:
                st.balloons()
                st.success("Form submitted (Demo only).")            

        st.divider()
        st.subheader("QA Philosophy")
        st.write("""
        My approach to Quality Assurance is rooted in the 'Shift Left' mentality—testing 
        early and often. I am proficient in manual testing and am currently 
        expanding my knowledge in automated testing frameworks.
        """)