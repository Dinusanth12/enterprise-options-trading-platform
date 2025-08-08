"""
Enterprise CSS Styling for Options Trading Platform.

This module provides professional styling inspired by 
trading platforms used by HRT, Citadel, and other elite quantitative firms.
"""

def get_enterprise_css():
    """Return enterprise-grade CSS styling."""
    return """
    <style>
    /* Enterprise Color Palette */
    :root {
        --primary-blue: #1e3c72;
        --secondary-blue: #2a5298;
        --accent-blue: #1f77b4;
        --success-green: #00ff88;
        --warning-orange: #ffa726;
        --danger-red: #ff6b6b;
        --dark-gray: #2c3e50;
        --medium-gray: #34495e;
        --light-gray: #f8f9fa;
        --white: #ffffff;
        --black: #000000;
    }
    
    /* Global Text Color Fixes - Prevent Bleeding */
    .stMarkdown, .stText, .stMarkdown * {
        color: inherit !important;
    }
    
    /* Force dark text on light backgrounds */
    .metric-card, .portfolio-metric-card, .risk-metric-card, 
    .performance-metric-card, .compliance-metric-card,
    .market-overview-card, .strategy-metrics,
    .activity-row, .stress-test-row, .report-row,
    .market-data-row, .depth-row {
        color: var(--dark-gray) !important;
    }
    
    /* Force white text on dark backgrounds */
    .enterprise-header, .enterprise-header *,
    .market-item, .status-item,
    .dataframe th {
        color: var(--white) !important;
    }
    
    /* Global Styles - Clean White Background */
    .main {
        background: var(--white);
        min-height: 100vh;
    }
    
    /* Header Styling */
    .enterprise-header {
        background: linear-gradient(135deg, var(--primary-blue) 0%, var(--secondary-blue) 100%);
        color: var(--white) !important;
        padding: 1.5rem;
        border-radius: 12px;
        margin-bottom: 2rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    .enterprise-header * {
        color: var(--white) !important;
    }
    
    .header-main {
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 1rem;
    }
    
    .logo-section {
        display: flex;
        align-items: center;
        gap: 1rem;
    }
    
    .platform-title {
        color: var(--white) !important;
        margin: 0;
        font-size: 2.2rem;
        font-weight: 700;
        text-shadow: 0 2px 4px rgba(0, 0, 0, 0.3);
    }
    
    .status-indicator {
        background: var(--success-green);
        color: var(--black) !important;
        padding: 0.5rem 1rem;
        border-radius: 6px;
        font-size: 0.9rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
    }
    
    .market-data {
        display: flex;
        gap: 2rem;
        flex-wrap: wrap;
    }
    
    .market-item {
        text-align: center;
        background: rgba(255, 255, 255, 0.1);
        padding: 1rem;
        border-radius: 8px;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.2);
        color: var(--white) !important;
    }
    
    .market-item * {
        color: var(--white) !important;
    }
    
    .market-item .label {
        font-size: 0.8rem;
        opacity: 0.8;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        color: var(--white) !important;
    }
    
    .market-item .value {
        font-size: 1.4rem;
        font-weight: 700;
        display: block;
        margin: 0.5rem 0;
        color: var(--white) !important;
    }
    
    .market-item .change {
        font-size: 0.9rem;
        font-weight: 500;
        color: var(--white) !important;
    }
    
    .positive { color: var(--success-green) !important; }
    .negative { color: var(--danger-red) !important; }
    
    .system-status {
        display: flex;
        gap: 1.5rem;
        flex-wrap: wrap;
    }
    
    .status-item {
        text-align: center;
        background: rgba(255, 255, 255, 0.1);
        padding: 0.75rem 1rem;
        border-radius: 6px;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.2);
        color: var(--white) !important;
    }
    
    .status-item * {
        color: var(--white) !important;
    }
    
    .status-label {
        font-size: 0.7rem;
        opacity: 0.8;
        display: block;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        color: var(--white) !important;
    }
    
    .status-value {
        font-size: 1rem;
        font-weight: 700;
        margin-top: 0.25rem;
        color: var(--white) !important;
    }
    
    .good { color: var(--success-green) !important; }
    .warning { color: var(--warning-orange) !important; }
    .danger { color: var(--danger-red) !important; }
    
    /* Section Titles */
    .section-title {
        color: var(--dark-gray) !important;
        margin-bottom: 1.5rem;
        font-size: 2rem;
        font-weight: 700;
        text-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
    }
    
    .subsection-title {
        color: var(--medium-gray) !important;
        margin-bottom: 1rem;
        font-size: 1.4rem;
        font-weight: 600;
    }
    
    /* Metric Cards - Clean White Background */
    .portfolio-metric-card,
    .risk-metric-card,
    .performance-metric-card,
    .compliance-metric-card {
        background: var(--white);
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        border: 1px solid rgba(0, 0, 0, 0.05);
        text-align: center;
        transition: transform 0.2s ease, box-shadow 0.2s ease;
        color: var(--dark-gray) !important;
    }
    
    .portfolio-metric-card *,
    .risk-metric-card *,
    .performance-metric-card *,
    .compliance-metric-card * {
        color: var(--dark-gray) !important;
    }
    
    .portfolio-metric-card:hover,
    .risk-metric-card:hover,
    .performance-metric-card:hover,
    .compliance-metric-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(0, 0, 0, 0.15);
    }
    
    .metric-title {
        font-size: 0.9rem;
        font-weight: 600;
        color: var(--medium-gray) !important;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-bottom: 0.5rem;
    }
    
    .metric-value {
        font-size: 2rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
        color: var(--dark-gray) !important;
    }
    
    .metric-change {
        font-size: 0.8rem;
        font-weight: 500;
        color: var(--dark-gray) !important;
    }
    
    .metric-subtitle {
        font-size: 0.8rem;
        color: var(--medium-gray) !important;
        opacity: 0.8;
    }
    
    /* Alerts */
    .alert {
        padding: 1rem;
        border-radius: 8px;
        margin-bottom: 0.75rem;
        display: flex;
        justify-content: space-between;
        align-items: center;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
        border-left: 4px solid;
    }
    
    .alert-warning {
        background: #fff3cd;
        color: #856404 !important;
        border-left-color: var(--warning-orange);
    }
    
    .alert-warning * {
        color: #856404 !important;
    }
    
    .alert-info {
        background: #d1ecf1;
        color: #0c5460 !important;
        border-left-color: var(--accent-blue);
    }
    
    .alert-info * {
        color: #0c5460 !important;
    }
    
    .alert-success {
        background: #d4edda;
        color: #155724 !important;
        border-left-color: var(--success-green);
    }
    
    .alert-success * {
        color: #155724 !important;
    }
    
    .alert-error {
        background: #f8d7da;
        color: #721c24 !important;
        border-left-color: var(--danger-red);
    }
    
    .alert-error * {
        color: #721c24 !important;
    }
    
    .alert-time {
        font-size: 0.8rem;
        opacity: 0.7;
        font-weight: 500;
    }
    
    .alert-message {
        font-weight: 600;
    }
    
    /* Activity Rows */
    .activity-row {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 0.75rem 1rem;
        background: var(--white);
        border-radius: 6px;
        margin-bottom: 0.5rem;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
        border-left: 3px solid var(--accent-blue);
        color: var(--dark-gray) !important;
    }
    
    .activity-row * {
        color: var(--dark-gray) !important;
    }
    
    .activity-time {
        font-size: 0.8rem;
        color: var(--medium-gray) !important;
        font-weight: 500;
    }
    
    .activity-action {
        font-weight: 600;
        color: var(--dark-gray) !important;
    }
    
    .activity-quantity {
        font-weight: 600;
        color: var(--accent-blue) !important;
    }
    
    .activity-price {
        font-weight: 600;
        color: var(--dark-gray) !important;
    }
    
    .activity-pnl {
        font-weight: 700;
        font-size: 1.1rem;
        color: var(--dark-gray) !important;
    }
    
    /* Market Data Rows */
    .market-data-row {
        display: grid;
        grid-template-columns: 1fr 1fr 1fr 1fr 1fr;
        gap: 1rem;
        padding: 0.75rem 1rem;
        background: var(--white);
        border-radius: 6px;
        margin-bottom: 0.5rem;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
        align-items: center;
        color: var(--dark-gray) !important;
    }
    
    .market-data-row * {
        color: var(--dark-gray) !important;
    }
    
    .symbol {
        font-weight: 700;
        color: var(--dark-gray) !important;
    }
    
    .bid, .ask, .last {
        font-weight: 600;
        text-align: center;
        color: var(--dark-gray) !important;
    }
    
    .volume {
        font-weight: 500;
        color: var(--medium-gray) !important;
        text-align: center;
    }
    
    /* Market Overview Cards - Clean White */
    .market-overview-card {
        background: var(--white);
        padding: 1rem;
        border-radius: 8px;
        text-align: center;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
        border: 1px solid rgba(0, 0, 0, 0.05);
        color: var(--dark-gray) !important;
    }
    
    .market-overview-card * {
        color: var(--dark-gray) !important;
    }
    
    .market-symbol {
        font-size: 0.9rem;
        font-weight: 600;
        color: var(--medium-gray) !important;
        margin-bottom: 0.5rem;
    }
    
    .market-price {
        font-size: 1.4rem;
        font-weight: 700;
        color: var(--dark-gray) !important;
        margin-bottom: 0.25rem;
    }
    
    .market-change {
        font-size: 0.8rem;
        font-weight: 600;
        color: var(--dark-gray) !important;
    }
    
    /* Depth Rows */
    .depth-row {
        display: grid;
        grid-template-columns: 1fr 1fr 1fr;
        gap: 1rem;
        padding: 0.5rem 1rem;
        border-radius: 4px;
        margin-bottom: 0.25rem;
        font-weight: 600;
        text-align: center;
    }
    
    .depth-row.bid {
        background: #d4edda;
        color: #155724 !important;
    }
    
    .depth-row.bid * {
        color: #155724 !important;
    }
    
    .depth-row.ask {
        background: #f8d7da;
        color: #721c24 !important;
    }
    
    .depth-row.ask * {
        color: #721c24 !important;
    }
    
    .depth-price {
        font-weight: 700;
    }
    
    .depth-size, .depth-total {
        font-weight: 600;
    }
    
    /* Strategy Metrics */
    .strategy-metrics {
        background: var(--white);
        padding: 1rem;
        border-radius: 8px;
        margin-bottom: 1rem;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
        border: 1px solid rgba(0, 0, 0, 0.05);
        color: var(--dark-gray) !important;
    }
    
    .strategy-metrics * {
        color: var(--dark-gray) !important;
    }
    
    .strategy-metrics h5 {
        color: var(--dark-gray) !important;
        margin-bottom: 0.75rem;
        font-weight: 700;
    }
    
    .metrics-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
        gap: 0.75rem;
    }
    
    .metric {
        font-size: 0.9rem;
        font-weight: 500;
        color: var(--medium-gray) !important;
    }
    
    /* Stress Test Rows */
    .stress-test-row {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 0.75rem 1rem;
        background: var(--white);
        border-radius: 6px;
        margin-bottom: 0.5rem;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
        color: var(--dark-gray) !important;
    }
    
    .stress-test-row * {
        color: var(--dark-gray) !important;
    }
    
    .scenario {
        font-weight: 600;
        color: var(--dark-gray) !important;
    }
    
    .impact {
        font-weight: 700;
        font-size: 1.1rem;
        color: var(--dark-gray) !important;
    }
    
    .probability {
        font-size: 0.8rem;
        color: var(--medium-gray) !important;
        font-weight: 500;
    }
    
    /* Report Rows */
    .report-row {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 0.75rem 1rem;
        background: var(--white);
        border-radius: 6px;
        margin-bottom: 0.5rem;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
        color: var(--dark-gray) !important;
    }
    
    .report-row * {
        color: var(--dark-gray) !important;
    }
    
    .report-date {
        font-size: 0.9rem;
        color: var(--medium-gray) !important;
        font-weight: 500;
    }
    
    .report-type {
        font-weight: 600;
        color: var(--dark-gray) !important;
    }
    
    .report-status {
        font-size: 0.8rem;
        color: var(--success-green) !important;
        font-weight: 600;
    }
    
    .download-btn {
        background: var(--accent-blue);
        color: var(--white) !important;
        border: none;
        padding: 0.5rem 1rem;
        border-radius: 4px;
        font-size: 0.8rem;
        font-weight: 600;
        cursor: pointer;
        transition: background-color 0.2s ease;
    }
    
    .download-btn:hover {
        background: var(--secondary-blue);
    }
    
    /* Breach Alerts */
    .breach-alert {
        border-left: 4px solid;
        padding: 1rem;
        margin: 0.5rem 0;
        background: var(--light-gray);
        border-radius: 6px;
        color: var(--dark-gray) !important;
    }
    
    .breach-alert * {
        color: var(--dark-gray) !important;
    }
    
    /* Responsive Design */
    @media (max-width: 768px) {
        .header-main {
            flex-direction: column;
            align-items: flex-start;
        }
        
        .market-data {
            gap: 1rem;
        }
        
        .system-status {
            gap: 1rem;
        }
        
        .market-data-row {
            grid-template-columns: 1fr;
            gap: 0.5rem;
        }
        
        .depth-row {
            grid-template-columns: 1fr;
            gap: 0.5rem;
        }
        
        .activity-row {
            flex-direction: column;
            align-items: flex-start;
            gap: 0.5rem;
        }
        
        .stress-test-row {
            flex-direction: column;
            align-items: flex-start;
            gap: 0.5rem;
        }
        
        .report-row {
            flex-direction: column;
            align-items: flex-start;
            gap: 0.5rem;
        }
    }
    
    /* Custom Scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: var(--light-gray);
    }
    
    ::-webkit-scrollbar-thumb {
        background: var(--accent-blue);
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: var(--secondary-blue);
    }
    
    /* Focus States */
    button:focus,
    input:focus,
    select:focus,
    textarea:focus {
        outline: 2px solid var(--accent-blue);
        outline-offset: 2px;
    }
    
    /* Loading States */
    .loading {
        opacity: 0.6;
        pointer-events: none;
    }
    
    /* Success/Error States */
    .success {
        color: var(--success-green) !important;
    }
    
    .error {
        color: var(--danger-red) !important;
    }
    
    .warning {
        color: var(--warning-orange) !important;
    }
    
    /* Data Tables */
    .dataframe {
        border-radius: 8px;
        overflow: hidden;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
    }
    
    .dataframe th {
        background: linear-gradient(135deg, var(--primary-blue) 0%, var(--secondary-blue) 100%);
        color: var(--white) !important;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    .dataframe td {
        border-bottom: 1px solid rgba(0, 0, 0, 0.05);
        color: var(--dark-gray) !important;
    }
    
    .dataframe tr:hover {
        background: rgba(31, 119, 180, 0.05);
    }
    
    /* Charts */
    .js-plotly-plot {
        border-radius: 8px;
        overflow: hidden;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
    }
    
    /* Sidebar Styling */
    .css-1d391kg {
        background: linear-gradient(135deg, var(--primary-blue) 0%, var(--secondary-blue) 100%);
    }
    
    .css-1d391kg .sidebar-content {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
    }
    
    /* Button Styling */
    .stButton > button {
        background: linear-gradient(135deg, var(--accent-blue) 0%, var(--secondary-blue) 100%);
        color: var(--white) !important;
        border: none;
        border-radius: 6px;
        padding: 0.75rem 1.5rem;
        font-weight: 600;
        transition: all 0.2s ease;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
    }
    
    .stButton > button:hover {
        transform: translateY(-1px);
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.15);
    }
    
    /* Input Styling */
    .stTextInput > div > div > input,
    .stNumberInput > div > div > input,
    .stSelectbox > div > div > div {
        border: 2px solid rgba(0, 0, 0, 0.1);
        border-radius: 6px;
        padding: 0.75rem;
        font-size: 1rem;
        transition: border-color 0.2s ease;
        background: var(--white);
        color: var(--dark-gray) !important;
        font-weight: 500;
    }
    
    .stTextInput > div > div > input:focus,
    .stNumberInput > div > div > input:focus,
    .stSelectbox > div > div > div:focus {
        border-color: var(--accent-blue);
        box-shadow: 0 0 0 3px rgba(31, 119, 180, 0.1);
    }
    
    /* Enhanced Dropdown Styling - MUCH LONGER and More Readable */
    .stSelectbox > div > div > div {
        background: var(--white) !important;
        color: var(--dark-gray) !important;
        font-weight: 600 !important;
        font-size: 1.1rem !important;
        padding: 1rem 1.5rem !important;
        border: 2px solid rgba(0, 0, 0, 0.15) !important;
        border-radius: 8px !important;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1) !important;
        transition: all 0.2s ease !important;
        min-width: 400px !important;
        width: auto !important;
        max-width: 600px !important;
        height: auto !important;
        min-height: 50px !important;
        overflow: visible !important;
        text-overflow: unset !important;
        white-space: normal !important;
        word-wrap: break-word !important;
        line-height: 1.4 !important;
    }
    
    .stSelectbox > div > div > div:hover {
        border-color: var(--accent-blue) !important;
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.15) !important;
        transform: translateY(-1px) !important;
    }
    
    .stSelectbox > div > div > div:focus {
        border-color: var(--accent-blue) !important;
        box-shadow: 0 0 0 3px rgba(31, 119, 180, 0.2) !important;
        background: var(--white) !important;
    }
    
    /* Dropdown Options Styling - MUCH LONGER and More Readable */
    .stSelectbox > div > div > div > div {
        background: var(--white) !important;
        color: var(--dark-gray) !important;
        font-weight: 500 !important;
        font-size: 1rem !important;
        padding: 0.75rem 1.5rem !important;
        border-bottom: 1px solid rgba(0, 0, 0, 0.05) !important;
        min-width: 400px !important;
        width: auto !important;
        max-width: 600px !important;
        white-space: normal !important;
        word-wrap: break-word !important;
        line-height: 1.4 !important;
        overflow: visible !important;
        text-overflow: unset !important;
        height: auto !important;
        min-height: 40px !important;
    }
    
    .stSelectbox > div > div > div > div:hover {
        background: rgba(31, 119, 180, 0.1) !important;
        color: var(--accent-blue) !important;
        font-weight: 600 !important;
    }
    
    /* Dropdown Container - Ensure MUCH LONGER Width */
    .stSelectbox > div {
        min-width: 400px !important;
        width: auto !important;
        max-width: 600px !important;
    }
    
    /* Dropdown Menu Container */
    .stSelectbox > div > div {
        min-width: 400px !important;
        width: auto !important;
        max-width: 600px !important;
    }
    
    /* Multiselect Styling - MUCH LONGER and More Readable */
    .stMultiSelect > div > div > div {
        background: var(--white) !important;
        color: var(--dark-gray) !important;
        font-weight: 600 !important;
        font-size: 1.1rem !important;
        padding: 1rem 1.5rem !important;
        border: 2px solid rgba(0, 0, 0, 0.15) !important;
        border-radius: 8px !important;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1) !important;
        transition: all 0.2s ease !important;
        min-width: 400px !important;
        width: auto !important;
        max-width: 600px !important;
        height: auto !important;
        min-height: 50px !important;
        overflow: visible !important;
        text-overflow: unset !important;
        white-space: normal !important;
        word-wrap: break-word !important;
        line-height: 1.4 !important;
    }
    
    /* Additional Dropdown Fixes - Ensure Text is Never Cut Off */
    .stSelectbox, .stMultiSelect {
        min-width: 400px !important;
        width: auto !important;
        max-width: 600px !important;
    }
    
    /* Force dropdown text to be fully visible */
    .stSelectbox * {
        overflow: visible !important;
        text-overflow: unset !important;
        white-space: normal !important;
        word-wrap: break-word !important;
    }
    
    .stMultiSelect * {
        overflow: visible !important;
        text-overflow: unset !important;
        white-space: normal !important;
        word-wrap: break-word !important;
    }
    
    .stMultiSelect > div > div > div:hover {
        border-color: var(--accent-blue) !important;
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.15) !important;
        transform: translateY(-1px) !important;
    }
    
    .stMultiSelect > div > div > div:focus {
        border-color: var(--accent-blue) !important;
        box-shadow: 0 0 0 3px rgba(31, 119, 180, 0.2) !important;
        background: var(--white) !important;
    }
    
    /* Multiselect Container - Ensure Proper Width */
    .stMultiSelect > div {
        min-width: 300px !important;
        width: auto !important;
        max-width: 500px !important;
    }
    
    /* Multiselect Menu Container */
    .stMultiSelect > div > div {
        min-width: 300px !important;
        width: auto !important;
        max-width: 500px !important;
    }
    
    /* Metric Styling */
    .metric-container {
        background: var(--white);
        padding: 1rem;
        border-radius: 8px;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
        text-align: center;
        color: var(--dark-gray) !important;
    }
    
    .metric-container * {
        color: var(--dark-gray) !important;
    }
    
    .metric-container .metric {
        font-size: 2rem;
        font-weight: 700;
        color: var(--dark-gray) !important;
    }
    
    .metric-container .metric-label {
        font-size: 0.9rem;
        color: var(--medium-gray) !important;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-top: 0.5rem;
    }
    
    /* Portfolio Metrics in Sidebar */
    .portfolio-metric {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 0.5rem 0;
        border-bottom: 1px solid rgba(0, 0, 0, 0.05);
        color: var(--dark-gray) !important;
    }
    
    .portfolio-metric * {
        color: var(--dark-gray) !important;
    }
    
    .metric-label {
        font-size: 0.8rem;
        font-weight: 500;
        color: var(--medium-gray) !important;
    }
    
    .metric-value {
        font-size: 0.9rem;
        font-weight: 600;
        color: var(--dark-gray) !important;
    }
    
    .metric-value.green {
        color: var(--success-green) !important;
    }
    
    .metric-value.red {
        color: var(--danger-red) !important;
    }
    </style>
    """
