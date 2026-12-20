import streamlit as st

PALETTES = {
    'Light': dict(bg='#EFF4FA', sidebar='#E9F0FA', surface='#FFFFFF', active='#D5E5FB', text='#142237', muted='#586A80', border='#D7E2EF', accent='#155BD4', hover='#1049B1'),
    'Dark': dict(bg='#111B29', sidebar='#172538', surface='#1C2B3E', active='#263F60', text='#E8EFF9', muted='#B1C1D6', border='#34465D', accent='#79ACFF', hover='#A1C5FF')
}

def appearance(mode):
    p = PALETTES[mode]
    css = '''
    .stApp {background:linear-gradient(145deg,VAR_bg 0%,VAR_sidebar 100%);color:VAR_text;font-family:"Segoe UI",system-ui,sans-serif;}
    .stApp, .stApp p, .stApp label, .stApp input, .stApp button {font-family:"Segoe UI",system-ui,sans-serif;font-size:14px;}
    [data-testid="stHeader"] {background:transparent;}
    [data-testid="stSidebar"] {background:VAR_sidebar;border-right:1px solid VAR_border;}
    [data-testid="stSidebar"] {background-image:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%20300%20160%22%20preserveAspectRatio%3D%22none%22%3E%3Cpath%20d%3D%22M0%2038%20C105%2048%20205%2096%20300%20160%20H0Z%22%20fill%3D%22%2375A8E8%22%20opacity%3D%220.24%22%2F%3E%3Cpath%20d%3D%22M0%2076%20C110%2066%20220%20132%20300%20160%20H0Z%22%20fill%3D%22%234388D8%22%20opacity%3D%220.16%22%2F%3E%3C%2Fsvg%3E");background-repeat:no-repeat;background-position:left bottom;background-size:100% 160px;}
    [data-testid="stSidebar"] > div:first-child {background:transparent;}
    [data-testid="stSidebarContent"] {background:transparent;}
    [data-testid="stSidebar"] [role="radiogroup"] {gap:4px;}
    [data-testid="stSidebar"] [role="radiogroup"] label {padding:9px 12px;border-radius:8px;margin:0;min-height:40px;transition:background .15s;}
    [data-testid="stSidebar"] [role="radiogroup"] label:hover {background:VAR_border;}
    [data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {background:VAR_active;box-shadow:inset 3px 0 VAR_accent;font-weight:600;}
    [data-testid="stSidebar"] [role="radiogroup"] label > div:first-child {display:none;}
    [data-testid="stMainBlockContainer"] {max-width:1440px;padding:2.8rem 3rem 3rem;}
    .stApp h1 {font-size:32px;font-weight:600;letter-spacing:-.7px;color:VAR_text;}
    .stApp h2,.stApp h3 {font-size:19px;font-weight:600;color:VAR_text;}
    .stApp p,.stApp label,.stApp [data-testid="stMarkdownContainer"] {color:VAR_text;}
    [data-testid="stCaptionContainer"] p,.breadcrumb,.brand-sub {color:VAR_muted!important;font-size:13px;}
    .brand {font-size:17px;font-weight:600;line-height:1.4;color:VAR_text;}
    .brand-mark {display:inline-grid;place-items:center;width:34px;height:34px;background:#155BD4;color:white;border-radius:9px;margin-bottom:12px;}
    .breadcrumb {margin-bottom:8px;}
    [data-testid="stMetric"] {background:VAR_surface;border:1px solid VAR_border;border-radius:12px;padding:16px 18px;box-shadow:0 2px 8px #14223708;}
    [data-testid="stMetricValue"] {font-size:26px;color:VAR_text;}
    [data-testid="stMetricLabel"] p {color:VAR_muted;}
    [data-testid="stPlotlyChart"], [data-testid="stDataFrame"], [data-testid="stExpander"] {border:1px solid VAR_border;border-radius:12px;overflow:hidden;background:VAR_surface;}
    .stDownloadButton button,.stButton button {background:VAR_surface;color:VAR_text;border:1px solid VAR_border;border-radius:8px;min-height:36px;transition:background .15s;}
    .stDownloadButton button:hover,.stButton button:hover {background:VAR_active;color:VAR_accent;border-color:VAR_accent;}
    .stDownloadButton button[kind="primary"],.stButton button[kind="primary"] {background:#155BD4;color:white;border-color:#155BD4;}
    .stDownloadButton button[kind="primary"]:hover {background:#1049B1;color:white;}
    .stApp a {color:VAR_accent;}
    .stApp button:focus-visible,.stApp input:focus-visible,.stApp label:focus-within {outline:2px solid VAR_accent;outline-offset:2px;}
    [data-baseweb="input"], [data-baseweb="select"] > div {background:VAR_surface;color:VAR_text;border-color:VAR_border;}
    [data-testid="stExpander"] summary {color:VAR_text;}
    @media(max-width:800px){[data-testid="stMainBlockContainer"]{padding:2.5rem 1rem 2rem;}.stApp h1{font-size:27px;}[data-testid="stHorizontalBlock"]{flex-wrap:wrap;}[data-testid="stHorizontalBlock"] > [data-testid="stColumn"]{min-width:140px;flex:1 1 42%;}}
    '''
    css += """
    .stApp [data-testid="stAlert"] p, .stApp [data-testid="stAlert"] [data-testid="stMarkdownContainer"] {color:#142237!important;}
    .stApp [data-testid="stTextInput"] input {background:VAR_surface!important;color:VAR_text!important;caret-color:VAR_text;}
    .stApp [data-testid="stTextInput"] input::placeholder {color:VAR_muted!important;}
    .stApp [data-testid="stCaptionContainer"] p {opacity:1!important;}
    """
    for k,v in p.items(): css=css.replace('VAR_'+k,v)
    st.markdown('<style>'+css+'</style>',unsafe_allow_html=True)
    return p
