import streamlit as st

# Set page configuration
st.set_page_config(
    page_title="Orion AI | Enterprise Training & Upskilling",
    page_icon="🚀",
    layout="wide",
)

# Custom Styling
st.markdown(
    """
    <style>
    .main-title { font-size: 42px; font-weight: bold; color: #1E3A8A; text-align: center; margin-bottom: 10px; }
    .sub-title { font-size: 20px; color: #4B5563; text-align: center; margin-bottom: 40px; }
    .section-header { font-size: 28px; font-weight: bold; color: #1E3A8A; margin-top: 20px; }
    .pitch-text { font-size: 16px; font-style: italic; color: #059669; margin-bottom: 15px; }
    .footer { background-color: #F3F4F6; padding: 30px; border-radius: 10px; margin-top: 50px; }
    </style>
""",
    unsafe_allow_html=True,
)

# Header Section
st.markdown('<div class="main-title">Orion AI</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="sub-title">Empowering Workforces with Next-Gen AI, Data, and Sales Capabilities</div>',
    unsafe_allow_html=True,
)

# --- NAVIGATION TABS ---
tab_home, tab_programs, tab_qa, tab_enroll = st.tabs(
    [
        "🏢 Client Pitch & Overview",
        "📚 Training Domains",
        "❓ FAQs & Doubts",
        "📝 Registration & Feedback",
    ]
)

# ==========================================
# TAB 1: CLIENT PITCH & OVERVIEW
# ==========================================
with tab_home:
    st.markdown("## Why Partner with Orion AI?")
    st.write(
        """
    In the rapidly evolving digital-first economy, traditional upskilling methods fall short. 
    Orion AI bridges the execution gap by delivering tailored, high-impact enterprise training programs 
    designed to drive immediate operational efficiency, scale revenue, and cultivate a data-driven corporate culture.
    """
    )

    st.markdown("### Our Value Proposition to Corporate Clients:")
    st.write(
        """
    * **Immediate ROI:** Our workshops focus on practical, day-one application—doubling daily productivity through targeted AI adoption.
    * **Comprehensive Ecosystem:** From baseline data literacy for every department to elite AI mastery for core teams, we cover the entire enterprise spectrum.
    * **Turnkey Infrastructure:** We don't just train; we deploy a fully branded, white-label Learning Management System (LMS) to track corporate progress in real-time.
    """
    )

    st.info(
        "💡 *Use the navigation tabs above to explore our specific training modules, register your team, or review our frequently asked questions.*"
    )


# ==========================================
# TAB 2: TRAINING DOMAINS
# ==========================================
with tab_programs:
    st.markdown("## Our Core Training Verticals")
    st.write(
        "Click through the sections below to review our enterprise training pillars and the pitch architecture for your stakeholders."
    )

    # Sub-tabs for each program domain
    dom1, dom2, dom3, dom4, dom5 = st.tabs(
        [
            "AI Mastery",
            "Data Literacy",
            "Modern Sales",
            "Custom LMS",
            "Digital Marketing",
        ]
    )

    with dom1:
        st.markdown("### 🤖 AI Mastery Program")
        st.subheader("AI-Ready in 30 Days.")
        st.write(
            "**Program Details:** ChatGPT, Copilot & custom AI tools — workshops that double daily productivity fast."
        )
        st.markdown('<p class="pitch-text">🎯 <b>Client Pitch:</b> "This program eliminates administrative drag. We transform your employees from baseline users into prompt engineers and workflow automation architects, freeing up 10-15 hours per week per employee within a single month."</p>', unsafe_allow_html=True)

    with dom2:
        st.markdown("### 📊 Data Literacy")
        st.subheader("Everyone Reads Data.")
        st.write(
            "**Program Details:** From basic Excel to Power BI — every employee speaks the language of numbers in 8 weeks."
        )
        st.markdown('<p class="pitch-text">🎯 <b>Client Pitch:</b> "Data shouldn\'t belong hidden away in the IT department. We democratize data interpretation across your organization, allowing managers, HR, and operations to build actionable dashboards and make unified, evidence-based business choices."</p>', unsafe_allow_html=True)

    with dom3:
        st.markdown("### 💼 Modern Sales Training")
        st.subheader("High Close Rate.")
        st.write(
            "**Program Details:** Advanced sales techniques for the digital-first economy — objection handling & AI-assisted closing."
        )
        st.markdown('<p class="pitch-text">🎯 <b>Client Pitch:</b> "Traditional sales funnels are broken. This module equips your sales engine with AI intelligence pipelines to research leads instantly, handle complex objections, and leverage data to hit higher close rates faster."</p>', unsafe_allow_html=True)

    with dom4:
        st.markdown("### 🌐 Custom LMS")
        st.subheader("Your Academy. Branded.")
        st.write(
            "**Program Details:** White-label learning platform with your courses, certifications & real-time progress tracking."
        )
        st.markdown('<p class="pitch-text">🎯 <b>Client Pitch:</b> "Retain your corporate knowledge permanently. We deploy a completely bespoke, white-labeled portal that serves as your central repository for upskilling, compliance tracking, and internal certifications."</p>', unsafe_allow_html=True)

    with dom5:
        st.markdown("### 📈 Digital Marketing")
        st.subheader("Grow Your Own Team.")
        st.write(
            "**Program Details:** SEO, paid ads & content strategy — grow your in-house marketing muscle with certified trainers."
        )
        st.markdown('<p class="pitch-text">🎯 <b>Client Pitch:</b> "Stop outsourcing high margins to expensive digital marketing agencies. We upskill your internal content and growth teams to execute elite SEO and performance ad campaigns directly in-house."</p>', unsafe_allow_html=True)


# ==========================================
# TAB 3: Q&A & PRE-CREATED FAQs
# ==========================================
with tab_qa:
    st.markdown("## Knowledge Base & Live Inquiries")

    st.subheader("Frequently Asked Questions")
    with st.expander("Q1: Can these training modules be customized for specific industry niches?"):
        st.write(
            "**Ans:** Absolutely. While our core structural framework remains consistent, all case studies, tools, and sandbox environments are tailored directly to match your enterprise domain (e.g., FinTech, Healthcare, Manufacturing)."
        )

    with st.expander("Q2: How do you measure the practical success of the upskilling modules?"):
        st.write(
            "**Ans:** Through our Custom LMS tracking dashboard. We measure baseline metrics prior to training and contrast them against benchmark assessments, practical project submissions, and post-program milestones."
        )

    with st.expander("Q3: What is the optimal cohort size for team training?"):
        st.write(
            "**Ans:** To maintain a high teacher-to-student dynamic, we suggest cohort clusters of 20 to 35 individuals per interactive session."
        )

    st.divider()

    st.subheader("💬 Ask a New Question")
    user_query = st.text_area(
        "Have a custom question regarding our project frameworks or timelines? Drop it below:"
    )
    if st.button("Submit Question"):
        if user_query.strip():
            st.success(
                "Thank you for reaching out! Our team has received your query and will reply via email within 24 business hours."
            )
        else:
            st.warning("Please type a valid question before clicking submit.")


# ==========================================
# TAB 4: REGISTRATION & FEEDBACK FORM
# ==========================================
with tab_enroll:
    # Check if form submitted to show thank you page state
    if "submitted" not in st.session_state:
        st.session_state.submitted = False

    if not st.session_state.submitted:
        st.markdown("## Connect with Orion AI")
        st.write(
            "Please provide your information below to register interest or leave professional feedback."
        )

        with st.form("user_info_form"):
            col1, col2 = st.columns(2)
            with col1:
                first_name = st.text_input("First Name *")
                email_id = st.text_input("Email ID *")
                qualification = st.text_input("Highest Qualification")
            with col2:
                last_name = st.text_input("Last Name *")
                status = st.selectbox(
                    "Current Professional Status",
                    ["Working Professional", "Student", "Other"],
                )

            feedback = st.text_area(
                "Feedback: How do you find our program models and website design?"
            )

            submit_form = st.form_submit_button("Submit Details")

            if submit_form:
                if not first_name or not last_name or not email_id:
                    st.error("Please fill out all required fields (*).")
                else:
                    st.session_state.submitted = True
                    st.rerun()
    else:
        # --- THANK YOU PAGE STATE ---
        st.balloons()
        st.success("🎉 Submission Received Successfully!")
        st.markdown("### Thank You for Connecting with Orion AI!")
        st.write(
            "We deeply appreciate your feedback and interest in our programs. A corporate training consultant will reach out to you shortly to map your custom upskilling roadmap."
        )
        if st.button("Fill Another Form"):
            st.session_state.submitted = False
            st.rerun()


# ==========================================
# FOOTER: CONTACT DETAILS & ADDRESS
# ==========================================
st.markdown('<div class="footer">', unsafe_allow_html=True)
f_col1, f_col2, f_col3 = st.columns([2, 1, 1])

with f_col1:
    st.markdown("### 📍 Location")
    st.write(
        "32B, Padma Street, Shanthi Nagar,<br>VGN Shanthi Nagar, Ambattur,<br>Chennai, Tamil Nadu 600058",
        unsafe_allow_html=True,
    )

with f_col2:
    st.markdown("### 📞 Contact Numbers")
    st.write("• 9363197584<br>• 9025384508", unsafe_allow_html=True)

with f_col3:
    st.markdown("### ✉️ Email Correspondence")
    st.write("info@orionai.co.in")

st.divider()
st.markdown(
    "<h3 style='text-align: center; color: #1E3A8A;'>Orion AI: Transforming Potential into Performance, One Skill at a Time.</h3>",
    unsafe_allow_html=True,
)
st.markdown("</div>", unsafe_allow_html=True)