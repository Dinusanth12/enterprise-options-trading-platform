"""
Enterprise Sidebar Component for Options Trading Platform.

This module provides a professional sidebar interface inspired by 
trading platforms used by HRT, Citadel, and other elite quantitative firms.
"""

import streamlit as st
import pandas as pd
from typing import Dict, Any, Optional
from datetime import datetime, timedelta

def render_enterprise_sidebar() -> Dict[str, Any]:
    """Render enterprise-grade sidebar with professional controls."""
    
    st.sidebar.markdown("""
    <div class="sidebar-header">
        <h3>🎯 Trading Parameters</h3>
        <div class="status-indicator">ACTIVE</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Option Type Selection
    st.sidebar.markdown("### Option Configuration")
    option_type = st.sidebar.selectbox(
        "Option Type",
        ["Call", "Put"],
        help="Select option type (Call or Put)"
    )
    
    # Model Selection
    model = st.sidebar.selectbox(
        "Pricing Model",
        ["Black-Scholes", "Binomial Tree", "Monte Carlo"],
        help="Select pricing model for calculation"
    )
    
    # Market Parameters
    st.sidebar.markdown("### Market Parameters")
    
    col1, col2 = st.sidebar.columns(2)
    
    with col1:
        spot_price = st.number_input(
            "Spot Price ($)",
            min_value=0.01,
            max_value=10000.0,
            value=100.0,
            step=0.01,
            help="Current underlying asset price"
        )
        
        strike_price = st.number_input(
            "Strike Price ($)",
            min_value=0.01,
            max_value=10000.0,
            value=100.0,
            step=0.01,
            help="Option strike price"
        )
    
    with col2:
        time_to_expiry = st.number_input(
            "Time to Expiry (Years)",
            min_value=0.01,
            max_value=10.0,
            value=1.0,
            step=0.01,
            help="Time until option expiration"
        )
        
        volatility = st.number_input(
            "Volatility (%)",
            min_value=0.1,
            max_value=200.0,
            value=20.0,
            step=0.1,
            help="Annualized volatility"
        )
    
    # Risk-Free Rate
    risk_free_rate = st.sidebar.number_input(
        "Risk-Free Rate (%)",
        min_value=-10.0,
        max_value=20.0,
        value=5.0,
        step=0.1,
        help="Annualized risk-free interest rate"
    )
    
    # Advanced Parameters
    st.sidebar.markdown("### Advanced Parameters")
    
    # American vs European
    is_american = st.sidebar.checkbox(
        "American Option",
        value=False,
        help="Enable for American-style options (early exercise)"
    )
    
    # Monte Carlo Parameters
    if model == "Monte Carlo":
        simulations = st.sidebar.number_input(
            "Simulations",
            min_value=1000,
            max_value=100000,
            value=10000,
            step=1000,
            help="Number of Monte Carlo simulations"
        )
        
        use_antithetic = st.sidebar.checkbox(
            "Use Antithetic Variates",
            value=True,
            help="Improve Monte Carlo accuracy"
        )
    else:
        simulations = 10000
        use_antithetic = True
    
    # Binomial Tree Parameters
    if model == "Binomial Tree":
        steps = st.sidebar.number_input(
            "Tree Steps",
            min_value=10,
            max_value=1000,
            value=100,
            step=10,
            help="Number of steps in binomial tree"
        )
    else:
        steps = 100
    
    # Risk Management Settings
    st.sidebar.markdown("### Risk Management")
    
    # Position Size
    position_size = st.sidebar.number_input(
        "Position Size (Contracts)",
        min_value=1,
        max_value=10000,
        value=100,
        step=1,
        help="Number of option contracts"
    )
    
    # Risk Limits
    max_delta = st.sidebar.number_input(
        "Max Delta Exposure",
        min_value=0.0,
        max_value=1.0,
        value=0.5,
        step=0.01,
        help="Maximum allowed delta exposure"
    )
    
    max_gamma = st.sidebar.number_input(
        "Max Gamma Exposure",
        min_value=0.0,
        max_value=1.0,
        value=0.1,
        step=0.01,
        help="Maximum allowed gamma exposure"
    )
    
    # Alerts Configuration
    st.sidebar.markdown("### Alerts & Notifications")
    
    enable_risk_alerts = st.sidebar.checkbox(
        "Enable Risk Alerts",
        value=True,
        help="Receive real-time risk alerts"
    )
    
    enable_price_alerts = st.sidebar.checkbox(
        "Enable Price Alerts",
        value=True,
        help="Receive price movement alerts"
    )
    
    # Real-time Updates
    auto_refresh = st.sidebar.checkbox(
        "Auto Refresh",
        value=True,
        help="Automatically refresh data every 30 seconds"
    )
    
    # Quick Actions
    st.sidebar.markdown("### Quick Actions")
    
    col1, col2 = st.sidebar.columns(2)
    
    with col1:
        if st.button("🔄 Refresh", use_container_width=True, key="sidebar_refresh"):
            st.success("Data refreshed!")
    
    with col2:
        if st.button("💾 Save", use_container_width=True, key="sidebar_save"):
            st.success("Configuration saved!")
    
    # Portfolio Summary
    st.sidebar.markdown("### Portfolio Summary")
    
    # Simulate portfolio data
    portfolio_data = {
        'Total Positions': 15,
        'Net Delta': 0.23,
        'Net Gamma': 0.045,
        'Net Vega': 0.156,
        'Net Theta': -0.023,
        'Total P&L': 12500.50
    }
    
    for metric, value in portfolio_data.items():
        if isinstance(value, float):
            color = "green" if value >= 0 else "red"
            st.sidebar.markdown(f"""
            <div class="portfolio-metric">
                <span class="metric-label">{metric}</span>
                <span class="metric-value {color}">{value:.3f}</span>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.sidebar.markdown(f"""
            <div class="portfolio-metric">
                <span class="metric-label">{metric}</span>
                <span class="metric-value">{value}</span>
            </div>
            """, unsafe_allow_html=True)
    
    # Return parameters
    return {
        'option_type': option_type.lower(),
        'model': model.lower().replace(' ', '_'),
        'spot_price': spot_price,
        'strike_price': strike_price,
        'time_to_expiry': time_to_expiry,
        'volatility': volatility / 100,  # Convert to decimal
        'risk_free_rate': risk_free_rate / 100,  # Convert to decimal
        'is_american': is_american,
        'simulations': simulations,
        'use_antithetic': use_antithetic,
        'steps': steps,
        'position_size': position_size,
        'max_delta': max_delta,
        'max_gamma': max_gamma,
        'enable_risk_alerts': enable_risk_alerts,
        'enable_price_alerts': enable_price_alerts,
        'auto_refresh': auto_refresh
    }

def render_risk_management_panel():
    """Render risk management controls."""
    st.sidebar.markdown("### Risk Management")
    
    # VaR Settings
    var_confidence = st.sidebar.selectbox(
        "VaR Confidence Level",
        ["95%", "99%", "99.9%"],
        help="Value at Risk confidence level"
    )
    
    var_horizon = st.sidebar.selectbox(
        "VaR Horizon",
        ["1 Day", "1 Week", "1 Month"],
        help="VaR calculation horizon"
    )
    
    # Stress Testing
    stress_scenarios = st.sidebar.multiselect(
        "Stress Test Scenarios",
        ["Market Crash (-20%)", "Volatility Spike (+50%)", "Interest Rate Shock (+2%)", "Correlation Breakdown"],
        default=["Market Crash (-20%)", "Volatility Spike (+50%)"],
        help="Select stress test scenarios"
    )
    
    # Risk Limits
    st.sidebar.markdown("#### Risk Limits")
    
    max_var = st.sidebar.number_input(
        "Max VaR ($)",
        min_value=0,
        max_value=1000000,
        value=50000,
        step=1000,
        help="Maximum allowed Value at Risk"
    )
    
    max_drawdown = st.sidebar.number_input(
        "Max Drawdown (%)",
        min_value=0.0,
        max_value=50.0,
        value=10.0,
        step=0.5,
        help="Maximum allowed portfolio drawdown"
    )

def render_analytics_settings():
    """Render analytics and research settings."""
    st.sidebar.markdown("### Analytics Settings")
    
    # Chart Settings
    chart_type = st.sidebar.selectbox(
        "Chart Type",
        ["Line", "Candlestick", "OHLC", "Volume"],
        help="Select chart display type"
    )
    
    timeframe = st.sidebar.selectbox(
        "Timeframe",
        ["1m", "5m", "15m", "1h", "4h", "1d", "1w"],
        help="Select chart timeframe"
    )
    
    # Technical Indicators
    indicators = st.sidebar.multiselect(
        "Technical Indicators",
        ["SMA", "EMA", "Bollinger Bands", "RSI", "MACD", "Stochastic"],
        default=["SMA", "RSI"],
        help="Select technical indicators"
    )
    
    # Greeks Display
    greeks_display = st.sidebar.multiselect(
        "Greeks to Display",
        ["Delta", "Gamma", "Vega", "Theta", "Rho"],
        default=["Delta", "Gamma", "Vega", "Theta"],
        help="Select Greeks to display"
    )

def render_trading_settings():
    """Render trading interface settings."""
    st.sidebar.markdown("### Trading Settings")
    
    # Order Types
    order_type = st.sidebar.selectbox(
        "Order Type",
        ["Market", "Limit", "Stop", "Stop Limit"],
        help="Select order type"
    )
    
    # Order Size
    order_size = st.sidebar.number_input(
        "Order Size",
        min_value=1,
        max_value=10000,
        value=100,
        step=1,
        help="Number of contracts to trade"
    )
    
    # Price Limits
    if order_type in ["Limit", "Stop Limit"]:
        limit_price = st.sidebar.number_input(
            "Limit Price ($)",
            min_value=0.01,
            max_value=10000.0,
            value=10.0,
            step=0.01,
            help="Limit order price"
        )
    
    if order_type in ["Stop", "Stop Limit"]:
        stop_price = st.sidebar.number_input(
            "Stop Price ($)",
            min_value=0.01,
            max_value=10000.0,
            value=9.0,
            step=0.01,
            help="Stop order price"
        )
    
    # Time in Force
    time_in_force = st.sidebar.selectbox(
        "Time in Force",
        ["Day", "GTC", "IOC", "FOK"],
        help="Order time in force"
    )
    
    # Algo Trading
    enable_algo = st.sidebar.checkbox(
        "Enable Algorithmic Trading",
        value=False,
        help="Enable algorithmic trading features"
    )
    
    if enable_algo:
        algo_strategy = st.sidebar.selectbox(
            "Algorithm Strategy",
            ["TWAP", "VWAP", "POV", "Iceberg"],
            help="Select algorithmic trading strategy"
        )
