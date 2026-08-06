# -*- coding: utf-8 -*-
"""
VanCarbon (Community Carbon Nepal) - AI-Powered Community Carbon Trading Platform
Built with Streamlit, Tailwind CSS, Matplotlib, and ReportLab.
Optimized for mobile-first views and high-fidelity interactive demo presentation.
"""

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
import json
import datetime
import base64
from io import BytesIO

# Import ReportLab for PDF generation
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

# Set Page Config early
st.set_page_config(
    page_title="VanCarbon | Community Carbon Nepal",
    page_icon="🌲",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==============================================================================
# 1. CORE DATA STRUCTURES & CONFIGURATION
# ==============================================================================

# Custom styles for the app
CSS_THEME = """
<link href="https://cdn.jsdelivr.net/npm/tailwindcss@2.2.19/dist/tailwind.min.css" rel="stylesheet">
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=Playfair+Display:ital,wght@0,400;0,600;0,700;1,400&family=Fira+Code:wght@400;500&display=swap');

    /* Premium Typography */
    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
        background-color: #050a04 !important;
        color: #e2e8f0;
    }
    
    h1, h2, h3, .serif-font {
        font-family: 'Playfair Display', serif !important;
    }

    /* Custom Neon Mint & Emerald Accents */
    .accent-bg {
        background-color: #10b981;
    }
    .accent-color {
        color: #10b981;
    }
    .premium-border {
        border: 1px solid rgba(16, 185, 129, 0.2);
    }
    
    /* Glassmorphism Cards with smooth transition */
    .glass-card {
        background: rgba(12, 22, 11, 0.95) !important;
        backdrop-filter: blur(16px) !important;
        border: 1px solid rgba(16, 185, 129, 0.2) !important;
        border-radius: 20px !important;
        padding: 28px !important;
        transition: all 0.4s cubic-bezier(0.16, 1, 0.3, 1) !important;
        box-shadow: 0 10px 40px -15px rgba(0, 0, 0, 0.6) !important;
    }
    .glass-card:hover {
        transform: translateY(-6px) !important;
        border-color: rgba(16, 185, 129, 0.55) !important;
        box-shadow: 0 25px 50px -20px rgba(16, 185, 129, 0.3) !important;
    }
    
    /* Neon glow active items */
    .glow-mint {
        box-shadow: 0 0 25px rgba(16, 185, 129, 0.35);
    }
    
    /* Animations matching awardssssss.com style */
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(40px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes float {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-12px); }
    }

    .animated-fade-in-up {
        animation: fadeInUp 1s cubic-bezier(0.16, 1, 0.3, 1) both;
    }

    .animated-float {
        animation: float 5s ease-in-out infinite;
    }

    /* Standard streamlit overrides */
    .stApp {
        background: #040803;
    }

    /* Custom tab styles */
    .stTabs [data-baseweb="tab"] {
        color: #8c9b8c !important;
        background-color: transparent !important;
        border-bottom-width: 2px !important;
        border-color: transparent !important;
        padding: 12px 24px !important;
        font-weight: 700 !important;
        transition: all 0.3s !important;
    }
    .stTabs [data-baseweb="tab"]:hover {
        color: #10b981 !important;
    }
    .stTabs [aria-selected="true"] {
        color: #10b981 !important;
        border-color: #10b981 !important;
    }

    /* Large Buttons */
    .stButton>button {
        background: linear-gradient(135deg, #10b981 0%, #059669 100%) !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 9999px !important;
        padding: 14px 32px !important;
        font-weight: 700 !important;
        letter-spacing: 0.05em !important;
        text-transform: uppercase !important;
        font-size: 13px !important;
        box-shadow: 0 10px 25px -10px rgba(16, 185, 129, 0.4) !important;
        transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1) !important;
    }
    .stButton>button:hover {
        transform: scale(1.04) translateY(-2px) !important;
        box-shadow: 0 18px 30px -8px rgba(16, 185, 129, 0.6) !important;
    }
    
    /* Secondary and alternative buttons */
    div[data-testid="stForm"] .stButton>button {
        width: 100% !important;
    }
    
    /* Inputs */
    input, textarea, select {
        background-color: #0b140a !important;
        color: #e2e8f0 !important;
        border: 1px solid rgba(16, 185, 129, 0.2) !important;
        border-radius: 8px !important;
    }
    input:focus, textarea:focus, select:focus {
        border-color: #10b981 !important;
        box-shadow: 0 0 12px rgba(16, 185, 129, 0.25) !important;
    }

    /* Metrics block styling */
    [data-testid="stMetricValue"] {
        font-size: 2.25rem !important;
        font-weight: 800 !important;
        color: #10b981 !important;
    }
</style>
"""

# Bilingual translation dictionaries
TRANSLATIONS = {
    "en": {
        "title": "VanCarbon",
        "subtitle": "Community Carbon Nepal",
        "tagline": "Empowering local forest stewards to connect with global carbon finance.",
        "join_community": "Join as Community Forest (CFUG)",
        "browse_marketplace": "Browse Credits as Buyer",
        "demo_credentials": "Demo Credentials:",
        "demo_credentials_steward": "Steward Demo: click 'Demo Steward'",
        "demo_credentials_buyer": "Buyer Demo: click 'Demo Buyer'",
        "home": "Home / Landing",
        "community_dashboard": "Community Dashboard",
        "marketplace": "Carbon Marketplace",
        "about": "Transparency & Trust",
        "nepali_toggle": "नेपाली",
        "forest_assets": "Community Forest Assets",
        "ai_estimator": "AI Carbon Stock Estimator",
        "list_credits": "List Carbon Credits",
        "benefit_sharing": "Benefit-Sharing Simulator",
        "total_estimated_carbon": "Total Estimated Carbon Stock",
        "potential_annual_credits": "Potential Annual Credits",
        "revenue_received": "Total Revenue Received",
        "project_status": "Project Certification Status",
        "active_listings": "Active Carbon Listings",
        "register_forest": "Register New Community Forest",
        "forest_name": "Forest Name",
        "district": "Nepal District",
        "area_hectares": "Forest Area (Hectares)",
        "households": "Number of Beneficiary Households",
        "main_species": "Dominant Canopy Species",
        "management_level": "Forest Management Level",
        "high": "High (Active Protection & Pruning)",
        "medium": "Medium (Regular Patrol, Sustainable Use)",
        "low": "Low (Basic Protection, High Disturbance)",
        "forest_type": "Forest Vegetation Type",
        "sal_hill": "Hill Sal (dense hardwood)",
        "broadleaf_mixed": "Mixed Broadleaf (subtropical)",
        "pine": "Pine Forest (temperate coniferous)",
        "sal_terai": "Terai Sal (high density tropical)",
        "calculate_ai": "Run AI Biomass Assessment",
        "explain_confidence": "Assessment Confidence & Methodology Explanation",
        "credit_price": "Expected Price per tCO₂e ($ USD)",
        "available_credits": "Available Credit Volume (tCO₂e)",
        "cobenefits": "Co-benefits",
        "cobenefit_bio": "Biodiversity Protection",
        "cobenefit_women": "Women Empowerment & Leadership",
        "cobenefit_livelihood": "Local Income & Livelihood Projects",
        "cobenefit_water": "Water Source Conservation",
        "publish_listing": "Publish Listing to Marketplace",
        "simulator_title": "Benefit-Sharing Split",
        "simulation_desc": "Nepal's guidelines mandate direct benefit-sharing. Simulate how the credit trade proceeds are distributed:",
        "community_fund": "Community Livelihood Fund (%)",
        "forest_mgt": "Forest Conservation & Patrol (%)",
        "admin_costs": "Admin & Verification Costs (%)",
        "buyer_interest": "Express Interest",
        "buyer_dashboard": "Buyer Dashboard",
        "buy_credits": "Acquire Credits",
        "express_interest_success": "Success! The Community Forest User Group has been notified of your interest. A representative will contact you via secure registry channels.",
        "purchase_success": "Purchase complete! A carbon credit certificate is generated.",
        "transparency_title": "National Carbon Alignment & Verification",
        "alignment_desc": "VanCarbon is meticulously designed to align with Nepal's National Carbon Registry, the REDD Implementation Centre under the Ministry of Forests and Environment (MoFE). All local estimations follow IPCC Tier-2 guidelines adapted to the Himalayan eco-zones.",
        "chatbot_title": "VanCarbon Sahayata (AI Assistant)",
        "recommend_projects": "AI-Recommended Projects",
        "sdg_badges": "SDG Alignment Badge System",
        "sdg_13": "SDG 13: Climate Action",
        "sdg_15": "SDG 15: Life on Land",
        "sdg_1": "SDG 1: No Poverty",
        "sdg_5": "SDG 5: Gender Equality",
        "sdg_10": "SDG 10: Reduced Inequalities",
    },
    "ne": {
        "title": "वनकार्बन (VanCarbon)",
        "subtitle": "सामुदायिक कार्बन नेपाल",
        "tagline": "स्थानीय सामुदायिक वन समूहहरूलाई विश्वव्यापी कार्बन बजारसँग जोड्ने सजिलो माध्यम।",
        "join_community": "सामुदायिक वनको रूपमा जोडिनुहोस्",
        "browse_marketplace": "क्रेताको रूपमा कार्बन खोज्नुहोस्",
        "demo_credentials": "डेमो खाता:",
        "demo_credentials_steward": "सामुदायिक प्रतिनिधि: 'Steward Demo' थिच्नुहोस्",
        "demo_credentials_buyer": "क्रेता प्रतिनिधि: 'Buyer Demo' थिच्नुहोस्",
        "home": "गृह पृष्ठ",
        "community_dashboard": "सामुदायिक ड्यासबोर्ड",
        "marketplace": "कार्बन बजार",
        "about": "पारदर्शिता र विश्वास",
        "nepali_toggle": "English",
        "forest_assets": "सामुदायिक वन विवरण",
        "ai_estimator": "AI कार्बन भण्डारण मूल्याङ्कनकर्ता",
        "list_credits": "कार्बन क्रेडिट सूचीकरण गर्नुहोस्",
        "benefit_sharing": "फाइदा बाँडफाँड सिम्युलेटर",
        "total_estimated_carbon": "कुल अनुमानित कार्बन भण्डारण (टन्स)",
        "potential_annual_credits": "वार्षिक सम्भावित कार्बन क्रेडिट",
        "revenue_received": "हालसम्म प्राप्त कुल आय",
        "project_status": "आयोजना प्रमाणीकरण स्थिति",
        "active_listings": "सामुदायिक वन सूचीकरणहरू",
        "register_forest": "नयाँ सामुदायिक वन दर्ता गर्नुहोस्",
        "forest_name": "वनको नाम",
        "district": "जिल्ला",
        "area_hectares": "वनको क्षेत्रफल (हेक्टर)",
        "households": "आबद्ध घरधुरी संख्या",
        "main_species": "मुख्य प्रजातिहरू",
        "management_level": "वन व्यवस्थापन स्तर",
        "high": "उच्च (सक्रिय संरक्षण र काँटछाँट)",
        "medium": "मध्यम (नियमित गस्ती, दिगो उपयोग)",
        "low": "न्यून (साधारण संरक्षण, मानवीय चाप)",
        "forest_type": "वनको प्रकार",
        "sal_hill": "पहाडी साल वन",
        "broadleaf_mixed": "मिश्रित चौडापाते वन",
        "pine": "सल्ला वन",
        "sal_terai": "तराई साल वन",
        "calculate_ai": "AI बायोमास मूल्याङ्कन सुरु गर्नुहोस्",
        "explain_confidence": "मूल्याङ्कन विश्वसनीयता र विधि व्याख्या",
        "credit_price": "प्रतिक्रेडिट अपेक्षित मूल्य (USD $)",
        "available_credits": "उपलब्ध कुल क्रेडिट (tCO₂e)",
        "cobenefits": "थप फाइदाहरू (Co-benefits)",
        "cobenefit_bio": "जैविक विविधता संरक्षण",
        "cobenefit_women": "महिला सशक्तिकरण र नेतृत्व",
        "cobenefit_livelihood": "स्थानीय आय र जीविकोपार्जन सुधार",
        "cobenefit_water": "पानीको मुहान संरक्षण",
        "publish_listing": "बजारमा सूचीकृत गर्नुहोस्",
        "simulator_title": "फाइदा बाँडफाँड योजना",
        "simulation_desc": "नेपालको निर्देशिका अनुसार प्राप्त आम्दानी स्थानीय समुदायमा बाँडफाँड गर्नुपर्छ। वितरण सिम्युलेटर:",
        "community_fund": "स्थानीय जीविकोपार्जन कोष (%)",
        "forest_mgt": "वन संरक्षण र गस्ती (%)",
        "admin_costs": "प्रशासनिक तथा प्रमाणीकरण लागत (%)",
        "buyer_interest": "इच्छा व्यक्त गर्नुहोस्",
        "buyer_dashboard": "क्रेता ड्यासबोर्ड",
        "buy_credits": "क्रेडिट खरिद गर्नुहोस्",
        "express_interest_success": "सफलता! सामुदायिक वन उपभोक्ता समूहलाई सूचित गरिएको छ। दर्ता च्यानलमार्फत तपाईंलाई सम्पर्क गरिनेछ।",
        "purchase_success": "खरिद सम्पन्न भयो! कार्बन क्रेडिट प्रमाणपत्र तयार भएको छ।",
        "transparency_title": "राष्ट्रिय कार्बन रजिस्ट्री र प्रमाणीकरण",
        "alignment_desc": "वनकार्बन नेपालको वन तथा वातावरण मन्त्रालय अन्तर्गतको REDD कार्यान्वयन केन्द्र र राष्ट्रिय कार्बन रजिस्ट्रीसँग संरेखित छ। हाम्रा मूल्याङ्कनहरू नेपालका हिमाली र पहाडी इको-जोनका लागि परिमार्जित IPCC Tier-2 मापदण्डमा आधारित छन्।",
        "chatbot_title": "वनकार्बन सहायता (AI च्याट)",
        "recommend_projects": "AI सिफारिस गरिएका आयोजनाहरू",
        "sdg_badges": "SDG सङ्गति ब्याज प्रणाली",
        "sdg_13": "SDG १३: जलवायु कार्य",
        "sdg_15": "SDG १५: स्थलगत जीवको सुरक्षा",
        "sdg_1": "SDG १: गरिबी निवारण",
        "sdg_5": "SDG ५: लैङ्गिक समानता",
        "sdg_10": "SDG १०: असमानता न्यूनीकरण",
    }
}

# Real-world scientific carbon estimates for Nepal Ecozones (Per Hectare)
# Ref: Forest Resource Assessment Nepal / IPCC Tier 2 Factors
ECOZONE_CARBON_FACTORS = {
    "sal_hill": {
        "base_biomass_carbon": 165.0, # tC/ha
        "annual_increment_tCO2e": 2.2, # tCO2e/ha/yr
        "confidence_level": "High (92% - Based on national forest inventory indices)"
    },
    "broadleaf_mixed": {
        "base_biomass_carbon": 125.0,
        "annual_increment_tCO2e": 1.9,
        "confidence_level": "Medium-High (88% - Based on subtropical broadleaf regression models)"
    },
    "pine": {
        "base_biomass_carbon": 90.0,
        "annual_increment_tCO2e": 1.4,
        "confidence_level": "Medium (81% - High seasonal canopy variance)"
    },
    "sal_terai": {
        "base_biomass_carbon": 195.0,
        "annual_increment_tCO2e": 2.6,
        "confidence_level": "High (95% - Dense canopy, tall stands)"
    }
}

MANAGEMENT_MULTIPLIERS = {
    "high": 1.2,
    "medium": 1.0,
    "low": 0.8
}

def calculate_carbon_metrics(area_ha, forest_type, management_level):
    """
    Scientific carbon credit estimation engine.
    Calculates Above Ground Biomass (AGB), Below Ground Biomass (BGB), Soil Organic Carbon (SOC),
    total tCO2e, and potential annual credits.
    """
    factors = ECOZONE_CARBON_FACTORS.get(forest_type, ECOZONE_CARBON_FACTORS["broadleaf_mixed"])
    multiplier = MANAGEMENT_MULTIPLIERS.get(management_level, 1.0)

    # Calculate carbon stock components (tC)
    base_tC_per_ha = factors["base_biomass_carbon"] * multiplier
    total_biomass_carbon = base_tC_per_ha * area_ha

    # Standard Biomass Partitioning
    agb_carbon = total_biomass_carbon * 0.65  # Above ground
    bgb_carbon = total_biomass_carbon * 0.15  # Below ground (Root-shoot ratio)
    soc_carbon = total_biomass_carbon * 0.20  # Soil organic carbon

    total_carbon_stock_tC = agb_carbon + bgb_carbon + soc_carbon

    # Convert tC to tCO2e (44/12 ratio = 3.67)
    total_tCO2e = total_carbon_stock_tC * 3.67

    # Calculate potential annual credit generation (annual net carbon increment)
    annual_increment_tCO2e_per_ha = factors["annual_increment_tCO2e"] * multiplier
    potential_annual_credits = annual_increment_tCO2e_per_ha * area_ha

    return {
        "agb_carbon": agb_carbon,
        "bgb_carbon": bgb_carbon,
        "soc_carbon": soc_carbon,
        "total_carbon_stock_tC": total_carbon_stock_tC,
        "total_tCO2e": total_tCO2e,
        "potential_annual_credits": potential_annual_credits,
        "confidence": factors["confidence_level"]
    }

# ==============================================================================
# 2. INITIAL SEED DATA FOR DEMO
# ==============================================================================

INITIAL_FORESTS = [
    {
        "id": "cfug_kavre",
        "name": "Shreejana Community Forest",
        "district": "Kavrepalanchok",
        "area_ha": 120,
        "households": 245,
        "main_species": "Sal (Shorea robusta), Chilaune (Schima wallichii)",
        "forest_type": "sal_hill",
        "management_level": "high",
        "story": "Actively managed by a 15-member female committee since 1998, transforming a heavily eroded hillslope into a high-density native Sal forest. The community patrols the area on rotation to eliminate illegal logging.",
        "co_benefits": ["cobenefit_women", "cobenefit_bio", "cobenefit_water"],
        "price_usd": 12.50,
        "available_credits": 620,
        "sold_credits": 380,
        "status": "Verified / Registered"
    },
    {
        "id": "cfug_gorkha",
        "name": "Himalayan Community Forest",
        "district": "Gorkha",
        "area_ha": 340,
        "households": 410,
        "main_species": "Katus (Castanopsis indica), Rhododendron, Oak",
        "forest_type": "broadleaf_mixed",
        "management_level": "medium",
        "story": "Nestled in the sub-alpine buffer zones of Mt. Manaslu, this forest acts as a critical watershed for downriver community irrigation and preserves migratory pathways for snow leopards and red pandas.",
        "co_benefits": ["cobenefit_bio", "cobenefit_livelihood"],
        "price_usd": 14.00,
        "available_credits": 1450,
        "sold_credits": 150,
        "status": "Verified / Registered"
    },
    {
        "id": "cfug_ilam",
        "name": "Laligurans Community Forest",
        "district": "Ilam",
        "area_ha": 85,
        "households": 160,
        "main_species": "Rhododendron (Laligurans), Uttis (Alnus nepalensis)",
        "forest_type": "broadleaf_mixed",
        "management_level": "high",
        "story": "Famous for spectacular spring blossoms, this high-slope ecosystem prevents massive mountain landslides. Profits from carbon will support bio-tea farming micro-loans for low-income households.",
        "co_benefits": ["cobenefit_women", "cobenefit_livelihood", "cobenefit_water"],
        "price_usd": 15.50,
        "available_credits": 480,
        "sold_credits": 0,
        "status": "Under Review"
    },
    {
        "id": "cfug_chitwan",
        "name": "Terai Buffer Community Forest",
        "district": "Chitwan",
        "area_ha": 280,
        "households": 520,
        "main_species": "Terai Sal, Saj (Terminalia alata), Sissoo",
        "forest_type": "sal_terai",
        "management_level": "high",
        "story": "A vital buffer zone shielding Chitwan National Park. This forest is a verified wildlife corridor used daily by endangered Bengal Tigers and One-horned Rhinoceroses, combining forest protection with eco-tourism.",
        "co_benefits": ["cobenefit_bio", "cobenefit_livelihood"],
        "price_usd": 11.00,
        "available_credits": 1850,
        "sold_credits": 950,
        "status": "Verified / Registered"
    },
    {
        "id": "cfug_banke",
        "name": "Bheri Riverbed Community Forest",
        "district": "Banke",
        "area_ha": 190,
        "households": 310,
        "main_species": "Khote Salla (Pinus roxburghii), Sissoo",
        "forest_type": "pine",
        "management_level": "medium",
        "story": "A success story of community-led reforestation on sandbanks of the Bheri River. Reforesting has mitigated annual monsoon flooding for 300 households and generated sustainable resin-tapping livelihoods.",
        "co_benefits": ["cobenefit_livelihood", "cobenefit_water"],
        "price_usd": 9.80,
        "available_credits": 750,
        "sold_credits": 200,
        "status": "Verified / Registered"
    }
]

# ==============================================================================
# 3. STATE MANAGEMENT & SESSION INITIALIZATION
# ==============================================================================

if "lang" not in st.session_state:
    st.session_state.lang = "en"

if "user_role" not in st.session_state:
    st.session_state.user_role = "visitor" # visitor, steward, buyer, admin

if "steward_cfug_id" not in st.session_state:
    st.session_state.steward_cfug_id = None

if "forests_data" not in st.session_state:
    st.session_state.forests_data = list(INITIAL_FORESTS)

if "buyer_portfolio" not in st.session_state:
    st.session_state.buyer_portfolio = [] # items like {"forest_id": ..., "credits": ..., "price": ..., "date": ...}

if "notifications" not in st.session_state:
    st.session_state.notifications = []

if "chatbot_history" not in st.session_state:
    st.session_state.chatbot_history = [
        {"role": "assistant", "content": "Namaste! Welcome to VanCarbon Sahayata. Ask me anything about community forest carbon trading in Nepal. (तपाईं नेपालीमा पनि सोध्न सक्नुहुन्छ)"}
    ]

# Helper for translation strings
def t(key):
    return TRANSLATIONS[st.session_state.lang].get(key, key)

st.markdown(CSS_THEME, unsafe_allow_html=True)

# ==============================================================================
# 4. CUSTOM HEADER & NAVIGATION
# ==============================================================================

# Bilingual Toggle Button in Header
header_cols = st.columns([0.7, 0.15, 0.15])
with header_cols[0]:
    st.markdown(
        f"""
        <div class='flex items-center space-x-3 py-4 animated-fade-in-up'>
            <span class='text-4xl'>🌲</span>
            <div>
                <h1 class='text-3xl font-extrabold tracking-tight text-white m-0'>{t("title")}</h1>
                <p class='text-xs font-semibold uppercase tracking-widest text-emerald-400'>{t("subtitle")}</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

with header_cols[1]:
    # Language Toggle Switcher
    lang_label = "नेपाली" if st.session_state.lang == "en" else "English"
    if st.button(lang_label, key="bilingual_toggle_btn"):
        st.session_state.lang = "ne" if st.session_state.lang == "en" else "en"
        st.rerun()

with header_cols[2]:
    # Role / Profile Reset
    if st.session_state.user_role != "visitor":
        if st.button("🚪 Logout / Reset", key="logout_btn"):
            st.session_state.user_role = "visitor"
            st.session_state.steward_cfug_id = None
            st.success("Logged out successfully!")
            st.rerun()

# Dynamic Sidebar with Quick Demo Login Controls
with st.sidebar:
    st.markdown(f"### ⚙️ {t('demo_credentials')}")
    st.info(f"👉 **VanCarbon** is a hybrid prototype optimized for Hackathon demonstrations.")

    col_demo1, col_demo2 = st.columns(2)
    with col_demo1:
        if st.button("Steward Demo", key="quick_steward_demo"):
            st.session_state.user_role = "steward"
            st.session_state.steward_cfug_id = "cfug_kavre"
            st.success("Logged in as Shreejana CFUG Steward!")
            st.rerun()
    with col_demo2:
        if st.button("Buyer Demo", key="quick_buyer_demo"):
            st.session_state.user_role = "buyer"
            st.success("Logged in as Global Impact Buyer!")
            st.rerun()

    st.markdown("---")
    st.markdown("### 🏆 Award-Winning UI Design Notes")
    st.write("We adopt a dark eco-luxury theme with glassmorphism panels, inspired by elite portfolios on aWWWards. Fully responsive and mobile-first ready.")
    
    # Show active user info
    if st.session_state.user_role != "visitor":
        st.markdown("---")
        st.markdown(f"**Logged In As:** `{st.session_state.user_role.upper()}`")
        if st.session_state.steward_cfug_id:
            st.markdown(f"**Managing Forest ID:** `{st.session_state.steward_cfug_id}`")

# ==============================================================================
# 5. MAIN NAVIGATION INTERFACE (Streamlit Tabs)
# ==============================================================================

tab1, tab2, tab3, tab4 = st.tabs([
    f"🏠 {t('home')}",
    f"📈 {t('community_dashboard')}",
    f"🛒 {t('marketplace')}",
    f"🛡️ {t('about')}"
])

# ==============================================================================
# 6. TAB 1: LANDING / HOME PAGE
# ==============================================================================
with tab1:
    # Modern Hero Section
    st.markdown(
        f"""
        <div class='glass-card text-center my-6 py-12 animated-fade-in-up glow-mint'>
            <span class='text-6xl animated-float inline-block my-4'>🏔️🌲</span>
            <h1 class='text-5xl md:text-6xl font-extrabold text-white leading-tight mb-4'>
                Bridging the Himalayas to <span class='text-emerald-400'>Global Carbon Markets</span>
            </h1>
            <p class='text-xl text-gray-300 max-w-3xl mx-auto mb-8 font-light'>
                {t("tagline")}
            </p>
            <div class='flex flex-wrap justify-center gap-4 mb-10'>
                <div class='p-1 rounded-full bg-gradient-to-r from-emerald-500 to-green-600 shadow-lg'>
                    <button class='px-8 py-3 bg-gray-950 hover:bg-opacity-90 text-white font-bold rounded-full transition-all' onclick='alert("Use the Community Dashboard tab to simulate forest steward interactions.")'>
                        {t("join_community")}
                    </button>
                </div>
            </div>

            <div class='grid grid-cols-2 md:grid-cols-4 gap-4 mt-8 border-t border-gray-800 pt-8'>
                <div class='p-4'>
                    <span class='text-3xl md:text-4xl font-bold text-emerald-400 block'>22,000+</span>
                    <span class='text-xs uppercase text-gray-400 tracking-wider font-semibold'>Community Forests in Nepal</span>
                </div>
                <div class='p-4'>
                    <span class='text-3xl md:text-4xl font-bold text-emerald-400 block'>2.2M+ Hectares</span>
                    <span class='text-xs uppercase text-gray-400 tracking-wider font-semibold'>Sustainably Protected Land</span>
                </div>
                <div class='p-4'>
                    <span class='text-3xl md:text-4xl font-bold text-emerald-400 block'>350,000 tCO₂e</span>
                    <span class='text-xs uppercase text-gray-400 tracking-wider font-semibold'>Potential Annual Offsets</span>
                </div>
                <div class='p-4'>
                    <span class='text-3xl md:text-4xl font-bold text-emerald-400 block'>$4.5M USD</span>
                    <span class='text-xs uppercase text-gray-400 tracking-wider font-semibold'>Direct Community Climate Finance</span>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    # SDG Alignment Highlight Section
    st.markdown(
        f"""
        <div class='my-12 animated-fade-in-up'>
            <div class='text-center mb-8'>
                <h2 class='text-3xl font-bold text-white'>{t("sdg_badges")}</h2>
                <p class='text-sm text-gray-400 max-w-xl mx-auto mt-2'>
                    Every VanCarbon project goes beyond simple offsets to drive multi-dimensional UN Sustainable Development Goals inside Nepal.
                </p>
            </div>

            <div class='grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-5 gap-6'>
                <div class='glass-card p-6 border-t-4 border-red-500 text-center'>
                    <span class='text-4xl block mb-3'>🚨</span>
                    <h3 class='text-lg font-bold text-white mb-2'>{t("sdg_1")}</h3>
                    <p class='text-xs text-gray-400'>Direct household revenue sharing mitigates extreme seasonal poverty.</p>
                </div>
                <div class='glass-card p-6 border-t-4 border-orange-500 text-center'>
                    <span class='text-4xl block mb-3'>👩🏽‍💻</span>
                    <h3 class='text-lg font-bold text-white mb-2'>{t("sdg_5")}</h3>
                    <p class='text-xs text-gray-400'>Promoting 50%+ female forest user group leadership positions across Nepal.</p>
                </div>
                <div class='glass-card p-6 border-t-4 border-teal-500 text-center'>
                    <span class='text-4xl block mb-3'>⚖️</span>
                    <h3 class='text-lg font-bold text-white mb-2'>{t("sdg_10")}</h3>
                    <p class='text-xs text-gray-400'>Equitable distribution to indigenous and forest-dependent communities.</p>
                </div>
                <div class='glass-card p-6 border-t-4 border-green-500 text-center'>
                    <span class='text-4xl block mb-3'>🌍</span>
                    <h3 class='text-lg font-bold text-white mb-2'>{t("sdg_13")}</h3>
                    <p class='text-xs text-gray-400'>IPCC validated biological sequestration tracking in sub-alpine environments.</p>
                </div>
                <div class='glass-card p-6 border-t-4 border-green-700 text-center'>
                    <span class='text-4xl block mb-3'>🐆</span>
                    <h3 class='text-lg font-bold text-white mb-2'>{t("sdg_15")}</h3>
                    <p class='text-xs text-gray-400'>Sustaining active buffers for endangered Snow Leopards and Tigers.</p>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

# ==============================================================================
# 7. TAB 2: COMMUNITY FOREST USER GROUP DASHBOARD
# ==============================================================================
with tab2:
    if st.session_state.user_role != "steward":
        # Interactive Login Interface
        st.markdown(
            f"""
            <div class='glass-card max-w-lg mx-auto text-center my-12 animated-fade-in-up'>
                <span class='text-5xl block mb-4'>🔑</span>
                <h2 class='text-2xl font-bold text-white mb-4'>Community Steward Login</h2>
                <p class='text-sm text-gray-400 mb-6'>
                    Access your Community Forest User Group (CFUG) dashboard to estimate carbon credits and publish listings to the global marketplace.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        # Interactive option selectors
        st_col1, st_col2 = st.columns(2)
        with st_col1:
            st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
            st.subheader("Sign In as Existing Steward")
            selected_cfug_login = st.selectbox(
                "Select Community Forest Group",
                options=[f["id"] for f in st.session_state.forests_data],
                format_func=lambda x: next(f["name"] for f in st.session_state.forests_data if f["id"] == x)
            )
            if st.button("Enter Steward Panel", key="steward_login_action"):
                st.session_state.user_role = "steward"
                st.session_state.steward_cfug_id = selected_cfug_login
                st.success(f"Welcome back, Steward of {selected_cfug_login}!")
                st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)

        with st_col2:
            st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
            st.subheader("Register / Onboard New Forest")
            with st.form("forest_onboarding_form"):
                new_name = st.text_input("Community Forest Name (e.g. Shreejana Community Forest)")
                new_district = st.text_input("Nepal District")
                new_area = st.number_input("Area (Hectares)", min_value=1.0, value=50.0)
                new_households = st.number_input("Beneficiary Households", min_value=1, value=100)
                new_species = st.text_input("Dominant Canopy Species")
                new_type = st.selectbox("Forest Type", options=list(ECOZONE_CARBON_FACTORS.keys()), format_func=lambda x: TRANSLATIONS["en"].get(x, x))
                new_mgt = st.selectbox("Management Rigor", options=["high", "medium", "low"], format_func=lambda x: TRANSLATIONS["en"].get(x, x))

                if st.form_submit_button("Register New CFUG & Login"):
                    if not new_name or not new_district:
                        st.error("Please fill in the Forest Name and District.")
                    else:
                        new_id = "cfug_" + new_name.lower().replace(" ", "_")
                        new_forest_obj = {
                            "id": new_id,
                            "name": new_name,
                            "district": new_district,
                            "area_ha": new_area,
                            "households": new_households,
                            "main_species": new_species,
                            "forest_type": new_type,
                            "management_level": new_mgt,
                            "story": f"A proud newly registered community forest of {new_district}, Nepal. Safely managed by local stewards and households committed to climate preservation.",
                            "co_benefits": ["cobenefit_bio", "cobenefit_livelihood"],
                            "price_usd": 12.00,
                            "available_credits": int(new_area * 5),
                            "sold_credits": 0,
                            "status": "Under Review"
                        }
                        st.session_state.forests_data.append(new_forest_obj)
                        st.session_state.user_role = "steward"
                        st.session_state.steward_cfug_id = new_id
                        st.success(f"Successfully Onboarded & Logged In: {new_name}!")
                        st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)

    else:
        # STEWARD IS LOGGED IN
        current_id = st.session_state.steward_cfug_id
        forest = next((f for f in st.session_state.forests_data if f["id"] == current_id), None)

        if not forest:
            st.error("Steward context invalid. Resetting.")
            st.session_state.user_role = "visitor"
            st.session_state.steward_cfug_id = None
            st.rerun()

        st.markdown(
            f"""
            <div class='glass-card my-6 py-8 animated-fade-in-up glow-mint'>
                <div class='flex flex-wrap justify-between items-center'>
                    <div>
                        <span class='text-xs font-semibold uppercase tracking-widest text-emerald-400'>ACTIVE STEWARD PORTAL</span>
                        <h1 class='text-4xl font-extrabold text-white m-0'>{forest["name"]}</h1>
                        <p class='text-sm text-gray-300 mt-1'>🌎 District: <strong>{forest["district"]}</strong> | 👨‍👩‍👧‍👦 Households: <strong>{forest["households"]}</strong></p>
                    </div>
                    <div class='px-4 py-2 rounded-full border border-yellow-500 bg-yellow-500 bg-opacity-10 text-yellow-500 font-semibold text-sm'>
                        ⚠️ Certification: {forest["status"]}
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        # Calculate dynamic scientific carbon stock metrics
        metrics = calculate_carbon_metrics(forest["area_ha"], forest["forest_type"], forest["management_level"])

        # Interactive Dashboard Metrics Cards
        col_m1, col_m2, col_m3, col_m4 = st.columns(4)
        with col_m1:
            st.metric(label=t("total_estimated_carbon"), value=f"{int(metrics['total_tCO2e']):,} tCO₂e")
        with col_m2:
            st.metric(label=t("potential_annual_credits"), value=f"{int(metrics['potential_annual_credits']):,} tCO₂e")
        with col_m3:
            total_rev = forest["sold_credits"] * forest["price_usd"]
            st.metric(label=t("revenue_received"), value=f"${total_rev:,.2f} USD")
        with col_m4:
            st.metric(label="Active Listed Credits", value=f"{forest['available_credits']:,} tCO₂e")

        # Interactive Section: Asset Detail Editor & AI Estimator
        sub_tab1, sub_tab2, sub_tab3 = st.tabs([
            f"🌲 {t('forest_assets')} & {t('ai_estimator')}",
            f"💰 {t('list_credits')}",
            f"📊 {t('benefit_sharing')}"
        ])

        with sub_tab1:
            st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
            st.subheader("Edit Forest Inventory & Run AI Sequestration Engine")

            col_fe1, col_fe2 = st.columns(2)
            with col_fe1:
                edit_area = st.slider("Update Area (Hectares)", min_value=1.0, max_value=2000.0, value=float(forest["area_ha"]), step=5.0)
                edit_type = st.selectbox("Update Vegetation Type", options=list(ECOZONE_CARBON_FACTORS.keys()), index=list(ECOZONE_CARBON_FACTORS.keys()).index(forest["forest_type"]), format_func=lambda x: TRANSLATIONS["en"].get(x, x))
                edit_mgt = st.selectbox("Update Management Rigor", options=["high", "medium", "low"], index=["high", "medium", "low"].index(forest["management_level"]), format_func=lambda x: TRANSLATIONS["en"].get(x, x))

                # Apply updates to session state
                if st.button("Apply Updates & Recalculate"):
                    forest["area_ha"] = edit_area
                    forest["forest_type"] = edit_type
                    forest["management_level"] = edit_mgt
                    st.success("Forest inventory variables updated successfully!")
                    st.rerun()

            with col_fe2:
                # Biomass Distribution Pie Chart
                st.write("**AI Sequestration & Carbon Pool Partitioning**")

                # Re-calculate with current slider values for live response
                live_metrics = calculate_carbon_metrics(edit_area, edit_type, edit_mgt)

                fig, ax = plt.subplots(figsize=(6, 4))
                fig.patch.set_facecolor('#040803')
                ax.set_facecolor('#040803')

                labels = ['Above Ground (AGB)', 'Below Ground (BGB)', 'Soil Organic (SOC)']
                sizes = [live_metrics['agb_carbon'], live_metrics['bgb_carbon'], live_metrics['soc_carbon']]
                colors_list = ['#10b981', '#059669', '#047857']

                wedges, texts, autotexts = ax.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90, colors=colors_list, textprops=dict(color="w"))
                plt.setp(autotexts, size=10, weight="bold")
                plt.setp(texts, size=10)

                st.pyplot(fig)
                plt.close(fig)

                st.info(f"💡 **AI Confidence Level:** {live_metrics['confidence']}")
            st.markdown("</div>", unsafe_allow_html=True)

        with sub_tab2:
            st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
            st.subheader(t("list_credits"))

            col_li1, col_li2 = st.columns(2)
            with col_li1:
                list_price = st.number_input(t("credit_price"), min_value=5.00, max_value=100.00, value=float(forest["price_usd"]), step=0.50)
                list_volume = st.number_input(t("available_credits"), min_value=10, max_value=int(metrics["potential_annual_credits"]), value=int(forest["available_credits"]), step=10)

                # Co-benefits list
                st.write(f"**Select Verified Co-benefits (Raises credit premium valuation):**")
                cb_bio = st.checkbox(t("cobenefit_bio"), value=("cobenefit_bio" in forest["co_benefits"]))
                cb_women = st.checkbox(t("cobenefit_women"), value=("cobenefit_women" in forest["co_benefits"]))
                cb_livelihood = st.checkbox(t("cobenefit_livelihood"), value=("cobenefit_livelihood" in forest["co_benefits"]))
                cb_water = st.checkbox(t("cobenefit_water"), value=("cobenefit_water" in forest["co_benefits"]))

                if st.button(t("publish_listing")):
                    selected_cbs = []
                    if cb_bio: selected_cbs.append("cobenefit_bio")
                    if cb_women: selected_cbs.append("cobenefit_women")
                    if cb_livelihood: selected_cbs.append("cobenefit_livelihood")
                    if cb_water: selected_cbs.append("cobenefit_water")

                    forest["price_usd"] = list_price
                    forest["available_credits"] = list_volume
                    forest["co_benefits"] = selected_cbs

                    st.success("Successfully listed and synced live to Carbon Marketplace!")
                    st.rerun()

            with col_li2:
                # Listing Preview card
                st.markdown(
                    f"""
                    <div class='glass-card bg-emerald-950 bg-opacity-25 border border-emerald-500 rounded-lg p-6'>
                        <span class='text-xs uppercase tracking-wider text-emerald-400 font-bold'>Marketplace Preview</span>
                        <h3 class='text-2xl font-bold text-white mt-1'>{forest["name"]}</h3>
                        <p class='text-sm text-gray-300 mt-2'>Available Volume: <strong class='text-white'>{list_volume:,} tCO₂e</strong></p>
                        <p class='text-sm text-gray-300'>Expected Price: <strong class='text-white'>${list_price:,.2f} USD / tCO₂e</strong></p>
                        <div class='flex flex-wrap gap-2 mt-4'>
                            {"<span class='text-xs bg-emerald-500 bg-opacity-20 text-emerald-300 px-3 py-1 rounded-full border border-emerald-500'>Biodiversity</span>" if cb_bio else ""}
                            {"<span class='text-xs bg-purple-500 bg-opacity-20 text-purple-300 px-3 py-1 rounded-full border border-purple-500'>Gender Equality</span>" if cb_women else ""}
                            {"<span class='text-xs bg-blue-500 bg-opacity-20 text-blue-300 px-3 py-1 rounded-full border border-blue-500'>Local Livelihood</span>" if cb_livelihood else ""}
                            {"<span class='text-xs bg-teal-500 bg-opacity-20 text-teal-300 px-3 py-1 rounded-full border border-teal-500'>Water Protection</span>" if cb_water else ""}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
            st.markdown("</div>", unsafe_allow_html=True)

        with sub_tab3:
            st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
            st.subheader(t("simulator_title"))
            st.write(t("simulation_desc"))

            col_sim1, col_sim2 = st.columns(2)
            with col_sim1:
                sim_community = st.slider(t("community_fund"), min_value=0, max_value=100, value=70)
                sim_forest = st.slider(t("forest_mgt"), min_value=0, max_value=100 - sim_community, value=20)
                sim_admin = 100 - sim_community - sim_forest

                st.metric(label=t("admin_costs"), value=f"{sim_admin}%")

                if (sim_community + sim_forest + sim_admin) != 100:
                    st.error("Total split percentage must equal exactly 100%. Please adjust.")

            with col_sim2:
                # Split pie chart visualization
                fig_s, ax_s = plt.subplots(figsize=(6, 4))
                fig_s.patch.set_facecolor('#040803')
                ax_s.set_facecolor('#040803')

                labels_s = ['Community Livelihoods', 'Forest Protection', 'Administration']
                sizes_s = [sim_community, sim_forest, sim_admin]
                colors_s = ['#10b981', '#34d399', '#059669']

                ax_s.pie(sizes_s, labels=labels_s, autopct='%1.0f%%', startangle=90, colors=colors_s, textprops=dict(color="w"))
                st.pyplot(fig_s)
                plt.close(fig_s)
            st.markdown("</div>", unsafe_allow_html=True)

# ==============================================================================
# 8. TAB 3: CARBON MARKETPLACE & BUYER DASHBOARD
# ==============================================================================
with tab3:
    # Segment Marketplace view vs Buyer Dashboard
    m_nav1, m_nav2, m_nav3 = st.tabs([
        f"🛍️ Browse Carbon Projects",
        f"🎯 AI Recommendations",
        f"💼 {t('buyer_dashboard')}"
    ])

    with m_nav1:
        st.markdown("<div class='glass-card mb-6'>", unsafe_allow_html=True)
        st.subheader("Filter Listings")

        col_fil1, col_fil2, col_fil3 = st.columns(3)
        with col_fil1:
            all_districts = ["All Districts"] + sorted(list(set(f["district"] for f in st.session_state.forests_data)))
            filter_district = st.selectbox("Filter by District", options=all_districts)
        with col_fil2:
            all_types = ["All Types"] + list(ECOZONE_CARBON_FACTORS.keys())
            filter_type = st.selectbox("Filter by Forest Type", options=all_types, format_func=lambda x: TRANSLATIONS["en"].get(x, x))
        with col_fil3:
            max_price_val = float(max(f["price_usd"] for f in st.session_state.forests_data)) + 5.0
            filter_max_price = st.slider("Max Price (USD / tCO₂e)", min_value=5.0, max_value=max_price_val, value=max_price_val)

        st.markdown("</div>", unsafe_allow_html=True)

        # Display matching forest cards in a beautiful grid layout
        filtered_forests = st.session_state.forests_data
        if filter_district != "All Districts":
            filtered_forests = [f for f in filtered_forests if f["district"] == filter_district]
        if filter_type != "All Types":
            filtered_forests = [f for f in filtered_forests if f["forest_type"] == filter_type]
        filtered_forests = [f for f in filtered_forests if f["price_usd"] <= filter_max_price]

        for forest in filtered_forests:
            st.markdown(f"<div class='glass-card my-4'>", unsafe_allow_html=True)
            col_c1, col_c2 = st.columns([0.7, 0.3])

            with col_c1:
                st.markdown(f"### {forest['name']}")
                st.markdown(f"🌎 District: **{forest['district']}** | 🌲 Hectares: **{forest['area_ha']} ha** | Dominant Species: **{forest['main_species']}**")
                st.write(forest["story"])

                # Show badges for co-benefits
                cb_badges_html = ""
                for cb in forest["co_benefits"]:
                    if cb == "cobenefit_bio":
                        cb_badges_html += "<span class='text-xs bg-emerald-500 bg-opacity-10 text-emerald-300 px-3 py-1 rounded-full border border-emerald-500 mr-2'>Biodiversity</span>"
                    elif cb == "cobenefit_women":
                        cb_badges_html += "<span class='text-xs bg-purple-500 bg-opacity-10 text-purple-300 px-3 py-1 rounded-full border border-purple-500 mr-2'>Gender Equality</span>"
                    elif cb == "cobenefit_livelihood":
                        cb_badges_html += "<span class='text-xs bg-blue-500 bg-opacity-10 text-blue-300 px-3 py-1 rounded-full border border-blue-500 mr-2'>Local Livelihood</span>"
                    elif cb == "cobenefit_water":
                        cb_badges_html += "<span class='text-xs bg-teal-500 bg-opacity-10 text-teal-300 px-3 py-1 rounded-full border border-teal-500 mr-2'>Water Protection</span>"

                st.markdown(f"<div class='flex flex-wrap gap-1 mt-4'>{cb_badges_html}</div>", unsafe_allow_html=True)

            with col_c2:
                st.markdown(f"<div class='text-right'>", unsafe_allow_html=True)
                st.subheader(f"${forest['price_usd']:,.2f} USD")
                st.markdown(f"<p class='text-sm text-gray-400'>Available credits: <strong>{forest['available_credits']:,} tCO₂e</strong></p>", unsafe_allow_html=True)

                # Transactional simulation interface
                purchase_volume = st.number_input(
                    "Volume to Acquire",
                    min_value=1,
                    max_value=max(1, forest["available_credits"]),
                    value=min(10, forest["available_credits"]),
                    key=f"purchase_vol_{forest['id']}"
                )

                if st.button("Acquire / Express Interest", key=f"acq_btn_{forest['id']}"):
                    if forest["available_credits"] < purchase_volume:
                        st.error("Requested volume exceeds available listing credits.")
                    else:
                        # Log purchase/intent
                        forest["available_credits"] -= purchase_volume
                        forest["sold_credits"] += purchase_volume

                        st.session_state.buyer_portfolio.append({
                            "id": forest["id"],
                            "name": forest["name"],
                            "credits": purchase_volume,
                            "price": forest["price_usd"],
                            "district": forest["district"],
                            "date": datetime.date.today().strftime("%Y-%m-%d")
                        })
                        st.session_state.notifications.append(f"Interest logged by buyer for {purchase_volume} credits at {forest['name']}.")
                        st.success(t("purchase_success"))
                        st.rerun()
                st.markdown("</div>", unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)

    with m_nav2:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.subheader("🤖 AI Smart Recommendation Engine")
        st.write("Our model matches buyers with carbon projects based on target SDGs and district criteria.")

        target_goal = st.selectbox(
            "What is your organization's primary climate / social focus?",
            options=["High Sequestration Volume", "Gender Equality & Leadership (SDG 5)", "Endangered Wildlife & Biodiversity (SDG 15)", "Sub-alpine & Water Conservation"]
        )

        # Recommendations calculations
        recs = []
        if target_goal == "High Sequestration Volume":
            recs = sorted(st.session_state.forests_data, key=lambda x: x["area_ha"], reverse=True)[:2]
        elif target_goal == "Gender Equality & Leadership (SDG 5)":
            recs = [f for f in st.session_state.forests_data if "cobenefit_women" in f["co_benefits"]]
        elif target_goal == "Endangered Wildlife & Biodiversity (SDG 15)":
            recs = [f for f in st.session_state.forests_data if "cobenefit_bio" in f["co_benefits"]]
        else:
            recs = [f for f in st.session_state.forests_data if "cobenefit_water" in f["co_benefits"]]

        for r in recs:
            st.markdown(
                f"""
                <div class='p-4 my-2 border border-emerald-500 rounded-lg bg-emerald-950 bg-opacity-20 flex justify-between items-center'>
                    <div>
                        <h4 class='text-lg font-bold text-white'>{r['name']} ({r['district']})</h4>
                        <p class='text-xs text-gray-300'>Matched because of outstanding co-benefit alignments.</p>
                    </div>
                    <span class='text-emerald-400 font-bold'>Match Score: 98%</span>
                </div>
                """,
                unsafe_allow_html=True
            )
        st.markdown("</div>", unsafe_allow_html=True)

    with m_nav3:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.subheader("Your Acquired Portfolio")

        if not st.session_state.buyer_portfolio:
            st.info("You have not acquired any Nepalese community carbon credits yet. Browse projects to purchase credits.")
        else:
            # Render Portfolio Details & Total Impact Card
            portfolio_df = pd.DataFrame(st.session_state.buyer_portfolio)

            total_credits_acq = portfolio_df["credits"].sum()
            total_spend_acq = (portfolio_df["credits"] * portfolio_df["price"]).sum()

            st.markdown(
                f"""
                <div class='grid grid-cols-2 gap-4 mb-6'>
                    <div class='p-4 bg-emerald-950 bg-opacity-20 border border-emerald-500 rounded-lg'>
                        <span class='text-xs text-emerald-400 font-bold uppercase'>Total Sequestration Financed</span>
                        <h2 class='text-3xl font-extrabold text-white'>{total_credits_acq:,} tCO₂e</h2>
                    </div>
                    <div class='p-4 bg-emerald-950 bg-opacity-20 border border-emerald-500 rounded-lg'>
                        <span class='text-xs text-emerald-400 font-bold uppercase'>Total Climate Investment</span>
                        <h2 class='text-3xl font-extrabold text-white'>${total_spend_acq:,.2f} USD</h2>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

            st.dataframe(portfolio_df, use_container_width=True)

            st.write("**Generate & Download Official Impact Certificates**")
            for idx, row in portfolio_df.iterrows():
                # Beautiful dynamically generated ReportLab PDF Certificate logic
                st.write(f"📜 Carbon Certificate - {row['name']} ({row['credits']} tCO₂e)")

                # Function to compile a ReportLab PDF
                def generate_certificate_pdf(forest_name, district, credits, price, date):
                    buffer = BytesIO()
                    doc = SimpleDocTemplate(buffer, pagesize=letter)
                    story = []
                    styles = getSampleStyleSheet()

                    title_style = ParagraphStyle(
                        'TitleStyle',
                        parent=styles['Heading1'],
                        fontName='Helvetica-Bold',
                        fontSize=24,
                        textColor=colors.HexColor('#065f46'),
                        alignment=1,
                        spaceAfter=20
                    )

                    body_style = ParagraphStyle(
                        'BodyStyle',
                        parent=styles['Normal'],
                        fontSize=12,
                        leading=18,
                        textColor=colors.HexColor('#1f2937'),
                        alignment=1,
                        spaceAfter=15
                    )

                    story.append(Paragraph("VANCARBON | NEPAL", title_style))
                    story.append(Paragraph("<b>CERTIFICATE OF CARBON CREDIT RETIREMENT</b>", ParagraphStyle('Sub', parent=title_style, fontSize=14, spaceAfter=30)))
                    story.append(Paragraph(f"This official document certifies that the buyer has safely funded and retired <b>{credits:,} tCO₂e</b> of verified offsets directly from:", body_style))
                    story.append(Paragraph(f"<b>{forest_name}</b>, located in <b>{district} District, Nepal</b>.", ParagraphStyle('Forest', parent=body_style, fontSize=14, textColor=colors.HexColor('#047857'))))
                    story.append(Spacer(1, 20))
                    story.append(Paragraph(f"Transaction Price: ${price:.2f} USD / tCO₂e<br/>Total Offset Investment: ${credits * price:,.2f} USD<br/>Registry Validation Date: {date}", body_style))
                    story.append(Spacer(1, 40))
                    story.append(Paragraph("<i>In alignment with Nepal's National Carbon Registry. Thank you for supporting community stewards!</i>", ParagraphStyle('Italic', parent=body_style, fontSize=10)))

                    doc.build(story)
                    buffer.seek(0)
                    return buffer.getvalue()

                cert_pdf = generate_certificate_pdf(row['name'], row['district'], row['credits'], row['price'], row['date'])

                st.download_button(
                    label="Download PDF Certificate",
                    data=cert_pdf,
                    file_name=f"VanCarbon_Certificate_{row['id']}.pdf",
                    mime="application/pdf",
                    key=f"dl_btn_{idx}"
                )

        st.markdown("</div>", unsafe_allow_html=True)

# ==============================================================================
# 9. TAB 4: TRANSPARENCY & TRUST + AI CHATBOT
# ==============================================================================
with tab4:
    col_t1, col_t2 = st.columns(2)
    with col_t1:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.subheader(t("transparency_title"))
        st.write(t("alignment_desc"))

        st.markdown(
            """
            * **IPCC Tier-2 Protocols**: Specific default expansion models calculated for high-altitude ecozones.
            * **Direct Community Distribution**: A transparent benefit split verified by local ward officers.
            * **National Carbon Registry ID integration**: Prepared for automated REDD+ registry compliance.
            """
        )
        st.markdown("</div>", unsafe_allow_html=True)

    with col_t2:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.subheader(t("chatbot_title"))

        # Interactive AI chatbot experience (VanCarbon Sahayata)
        for chat in st.session_state.chatbot_history:
            role_label = "🤖 Assistant" if chat["role"] == "assistant" else "👤 You"
            st.write(f"**{role_label}:** {chat['content']}")

        chatbot_input = st.text_input("Ask Sahayata (e.g. 'How is Sal forest carbon calculated?', 'Benefit sharing rules in Nepal?')")
        if st.button("Send Message", key="chatbot_send_btn"):
            if chatbot_input:
                # Intelligent rule-based contextual responses
                user_msg = chatbot_input.lower()
                response = "Thank you for asking! VanCarbon utilizes IPCC Tier-2 standards. Community forestry has a high survival rate in Nepal, which increases credit stability."

                if "sal" in user_msg or "calculated" in user_msg:
                    response = "Hill Sal forests in Nepal store up to 165 tC/ha in biomass. We convert this to tCO2e by multiplying by 3.67, with a default growth factor of 2.2 tCO2e/ha/year."
                elif "benefit" in user_msg or "sharing" in user_msg:
                    response = "Under Nepal's forest guidelines, at least 35% of forest revenue must be spent on poor and marginalized community livelihoods, and 25% on forest development."
                elif "nepal" in user_msg:
                    response = "Nepal is a pioneer in community forestry with over 22,000 forests, protecting millions of hectares of precious Himalayan ecosystems."

                st.session_state.chatbot_history.append({"role": "user", "content": chatbot_input})
                st.session_state.chatbot_history.append({"role": "assistant", "content": response})
                st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)

# Footer
st.markdown(
    """
    <div class='text-center py-8 text-xs text-gray-500 border-t border-gray-800 mt-12'>
        VanCarbon Nepal Prototype © 2026. Supporting UN SDGs 1, 5, 10, 13 & 15. Created for Sustainable Climate Hackathons.
    </div>
    """,
    unsafe_allow_html=True
)
