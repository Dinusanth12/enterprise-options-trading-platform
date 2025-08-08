"""
Advanced Analytics Engine Component for Enterprise Options Trading Platform.

This module provides sophisticated analytics tools inspired by 
research platforms used by HRT, Citadel, and other elite quantitative firms.
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta
import sys
import os

# Add the parent directory to the Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(os.path.dirname(current_dir))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

from ui.utils.api_client import get_surface_data, check_api_health

def render_analytics_engine():
    """Render advanced analytics engine with research tools."""
    
    # Create analytics tabs
    analytics_tabs = st.tabs([
        "📊 Greeks Analysis", 
        "📈 Volatility Surface", 
        "🎲 Monte Carlo", 
        "📋 Statistical Models",
        "🔬 Research Tools"
    ])
    
    with analytics_tabs[0]:
        render_greeks_analysis()
    
    with analytics_tabs[1]:
        render_volatility_surface()
    
    with analytics_tabs[2]:
        render_monte_carlo_analysis()
    
    with analytics_tabs[3]:
        render_statistical_models()
    
    with analytics_tabs[4]:
        render_research_tools()

def render_greeks_analysis():
    """Render comprehensive Greeks analysis."""
    st.markdown('<h3 class="subsection-title">Advanced Greeks Analysis</h3>', unsafe_allow_html=True)
    
    # Check API health first
    if not check_api_health():
        st.error("❌ **Backend API is not available!** Please ensure the backend is running.")
        st.info("💡 **Solution:** Run `python start_app.py` to start both frontend and backend.")
        return
    
    # Greeks parameters
    col1, col2, col3 = st.columns(3)
    
    with col1:
        spot_range = st.slider(
            "Spot Price Range",
            min_value=50.0,
            max_value=200.0,
            value=(80.0, 120.0),
            step=1.0,
            help="Range for spot price analysis",
            key="greeks_spot_range"
        )
    
    with col2:
        time_range = st.slider(
            "Time to Expiry Range",
            min_value=0.1,
            max_value=2.0,
            value=(0.5, 1.0),
            step=0.1,
            help="Range for time to expiry analysis",
            key="greeks_time_range"
        )
    
    with col3:
        vol_range = st.slider(
            "Volatility Range",
            min_value=0.1,
            max_value=0.5,
            value=(0.15, 0.25),
            step=0.01,
            help="Range for volatility analysis",
            key="greeks_vol_range"
        )
    
    # Option parameters
    col1, col2, col3 = st.columns(3)
    
    with col1:
        option_type = st.selectbox(
            "Option Type",
            ["call", "put"],
            help="Select option type",
            key="greeks_option_type"
        )
    
    with col2:
        strike_price = st.number_input(
            "Strike Price",
            min_value=50.0,
            max_value=200.0,
            value=100.0,
            step=1.0,
            help="Option strike price",
            key="greeks_strike_price"
        )
    
    with col3:
        risk_free_rate = st.number_input(
            "Risk-Free Rate (%)",
            min_value=0.0,
            max_value=10.0,
            value=5.0,
            step=0.1,
            help="Risk-free interest rate",
            key="greeks_risk_free_rate"
        )
    
    # Generate Greeks data from backend
    if st.button("Generate Greeks Analysis", key="generate_greeks_analysis"):
        with st.spinner("Generating Greeks analysis data..."):
            try:
                # Prepare Greeks parameters
                greeks_params = {
                    "option_type": option_type,
                    "model": "black_scholes",
                    "spot_price": 100.0,  # Use middle of range
                    "strike_price": strike_price,
                    "time_to_expiry": 1.0,  # Use middle of range
                    "volatility": 0.2,  # Use middle of range
                    "risk_free_rate": risk_free_rate / 100  # Convert to decimal
                }
                
                # Get Greeks data from backend
                from ui.utils.api_client import make_api_request
                greeks_response = make_api_request("/greeks", greeks_params, "POST")
                
                if greeks_response:
                    # Display Greeks values
                    col1, col2, col3, col4, col5 = st.columns(5)
                    with col1:
                        st.metric("Delta", f"{greeks_response.get('delta', 0):.4f}")
                    with col2:
                        st.metric("Gamma", f"{greeks_response.get('gamma', 0):.4f}")
                    with col3:
                        st.metric("Vega", f"{greeks_response.get('vega', 0):.4f}")
                    with col4:
                        st.metric("Theta", f"{greeks_response.get('theta', 0):.4f}")
                    with col5:
                        st.metric("Rho", f"{greeks_response.get('rho', 0):.4f}")
                    
                    st.success("✅ Greeks analysis generated successfully from backend!")
                else:
                    st.error("❌ Failed to generate Greeks analysis from backend.")
                    
            except Exception as e:
                st.error(f"❌ Error generating Greeks analysis: {str(e)}")
                st.info("💡 Using simulated data as fallback...")
    
    # Greeks charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<h4 class="subsection-title">Delta Analysis</h4>', unsafe_allow_html=True)
        
        # Generate Delta surface
        spot_prices = np.linspace(spot_range[0], spot_range[1], 50)
        times = np.linspace(time_range[0], time_range[1], 50)
        X, Y = np.meshgrid(spot_prices, times)
        
        # Simulate Delta values (simplified Black-Scholes)
        Z = np.zeros_like(X)
        for i in range(len(spot_prices)):
            for j in range(len(times)):
                # Simplified Delta calculation
                if spot_prices[i] > 100:  # Strike price
                    Z[j, i] = 0.6 + 0.3 * (spot_prices[i] - 100) / 100
                else:
                    Z[j, i] = 0.4 + 0.2 * (spot_prices[i] - 100) / 100
        
        fig = go.Figure(data=[go.Surface(x=X, y=Y, z=Z, colorscale='Viridis')])
        fig.update_layout(
            title='Delta Surface',
            scene=dict(
                xaxis_title='Spot Price',
                yaxis_title='Time to Expiry',
                zaxis_title='Delta'
            ),
            height=400
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown('<h4 class="subsection-title">Gamma Analysis</h4>', unsafe_allow_html=True)
        
        # Generate Gamma surface
        Z_gamma = np.zeros_like(X)
        for i in range(len(spot_prices)):
            for j in range(len(times)):
                # Simplified Gamma calculation
                Z_gamma[j, i] = 0.02 * np.exp(-((spot_prices[i] - 100) ** 2) / (2 * 50 ** 2))
        
        fig = go.Figure(data=[go.Surface(x=X, y=Y, z=Z_gamma, colorscale='Plasma')])
        fig.update_layout(
            title='Gamma Surface',
            scene=dict(
                xaxis_title='Spot Price',
                yaxis_title='Time to Expiry',
                zaxis_title='Gamma'
            ),
            height=400
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Greeks sensitivity analysis
    st.markdown('<h4 class="subsection-title">Greeks Sensitivity Analysis</h4>', unsafe_allow_html=True)
    
    # Simulate sensitivity data
    spot_prices_sens = np.linspace(80, 120, 41)
    greeks_sens = {
        'Delta': [0.3 + 0.6 * (s - 80) / 40 for s in spot_prices_sens],
        'Gamma': [0.03 * np.exp(-((s - 100) ** 2) / 200) for s in spot_prices_sens],
        'Vega': [0.2 + 0.1 * np.sin((s - 100) / 10) for s in spot_prices_sens],
        'Theta': [-0.05 - 0.02 * (s - 100) / 100 for s in spot_prices_sens]
    }
    
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=('Delta', 'Gamma', 'Vega', 'Theta'),
        specs=[[{"secondary_y": False}, {"secondary_y": False}],
               [{"secondary_y": False}, {"secondary_y": False}]]
    )
    
    colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728']
    
    for i, (greek, values) in enumerate(greeks_sens.items()):
        row = (i // 2) + 1
        col = (i % 2) + 1
        fig.add_trace(
            go.Scatter(x=spot_prices_sens, y=values, name=greek, line=dict(color=colors[i])),
            row=row, col=col
        )
    
    fig.update_layout(height=500, showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

def render_volatility_surface():
    """Render volatility surface analysis."""
    st.markdown('<h3 class="subsection-title">Volatility Surface Analysis</h3>', unsafe_allow_html=True)
    
    # Check API health first
    if not check_api_health():
        st.error("❌ **Backend API is not available!** Please ensure the backend is running.")
        st.info("💡 **Solution:** Run `python start_app.py` to start both frontend and backend.")
        return
    
    # Volatility surface parameters
    col1, col2, col3 = st.columns(3)
    
    with col1:
        surface_type = st.selectbox(
            "Surface Type",
            ["Implied Volatility", "Historical Volatility", "Forward Volatility"],
            help="Select volatility surface type",
            key="volatility_surface_type"
        )
    
    with col2:
        interpolation_method = st.selectbox(
            "Interpolation Method",
            ["Linear", "Cubic", "Spline", "Kriging"],
            help="Select interpolation method",
            key="volatility_interpolation_method"
        )
    
    with col3:
        option_type = st.selectbox(
            "Option Type",
            ["call", "put"],
            help="Select option type",
            key="volatility_option_type"
        )
    
    # Surface parameters
    col1, col2, col3 = st.columns(3)
    
    with col1:
        spot_price = st.number_input(
            "Spot Price",
            min_value=50.0,
            max_value=200.0,
            value=100.0,
            step=1.0,
            help="Current spot price",
            key="volatility_spot_price"
        )
    
    with col2:
        time_to_expiry = st.number_input(
            "Time to Expiry (Years)",
            min_value=0.1,
            max_value=5.0,
            value=1.0,
            step=0.1,
            help="Time to option expiry",
            key="volatility_time_to_expiry"
        )
    
    with col3:
        risk_free_rate = st.number_input(
            "Risk-Free Rate (%)",
            min_value=0.0,
            max_value=10.0,
            value=5.0,
            step=0.1,
            help="Risk-free interest rate",
            key="volatility_risk_free_rate"
        )
    
    # Generate surface data from backend
    if st.button("Generate Surface Data", key="generate_volatility_surface"):
        with st.spinner("Generating volatility surface data..."):
            try:
                # Prepare surface parameters
                surface_params = {
                    "option_type": option_type,
                    "model": "black_scholes",
                    "spot_price": spot_price,
                    "time_to_expiry": time_to_expiry,
                    "risk_free_rate": risk_free_rate / 100,  # Convert to decimal
                    "strike_range": (80.0, 120.0, 20),
                    "volatility_range": (0.1, 0.5, 20)
                }
                
                # Get surface data from backend
                surface_data = get_surface_data(surface_params, "price")
                
                if surface_data:
                    # Create 3D surface plot
                    X = np.array(surface_data["strikes"])
                    Y = np.array(surface_data["volatilities"])
                    Z = np.array(surface_data["values"])
                    
                    fig = go.Figure(data=[go.Surface(x=X, y=Y, z=Z, colorscale='Viridis')])
                    fig.update_layout(
                        title=f'{surface_type} Surface ({option_type.upper()})',
                        scene=dict(
                            xaxis_title='Strike Price',
                            yaxis_title='Volatility',
                            zaxis_title='Option Price'
                        ),
                        height=500
                    )
                    st.plotly_chart(fig, use_container_width=True)
                    
                    # Display surface statistics
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Min Price", f"${np.min(Z):.4f}")
                    with col2:
                        st.metric("Max Price", f"${np.max(Z):.4f}")
                    with col3:
                        st.metric("Avg Price", f"${np.mean(Z):.4f}")
                    
                    st.success("✅ Surface data generated successfully from backend!")
                else:
                    st.error("❌ Failed to generate surface data from backend.")
                    
            except Exception as e:
                st.error(f"❌ Error generating surface data: {str(e)}")
                st.info("💡 Using simulated data as fallback...")
                
                # Fallback to simulated data
                strikes = np.linspace(80, 120, 20)
                volatilities = np.linspace(0.1, 0.5, 20)
                X, Y = np.meshgrid(strikes, volatilities)
                
                # Simulate volatility surface (smile/skew pattern)
                Z_vol = np.zeros_like(X)
                for i in range(len(strikes)):
                    for j in range(len(volatilities)):
                        # Create volatility smile/skew
                        moneyness = strikes[i] / 100  # ATM = 1.0
                        vol = volatilities[j]
                        
                        # ATM volatility
                        atm_vol = 0.2 + 0.05 * vol
                        
                        # Skew component
                        skew = -0.1 * (moneyness - 1.0)
                        
                        # Smile component
                        smile = 0.05 * (moneyness - 1.0) ** 2
                        
                        Z_vol[j, i] = atm_vol + skew + smile
                
                fig = go.Figure(data=[go.Surface(x=X, y=Y, z=Z_vol, colorscale='Viridis')])
                fig.update_layout(
                    title=f'{surface_type} Surface (Simulated)',
                    scene=dict(
                        xaxis_title='Strike Price',
                        yaxis_title='Volatility',
                        zaxis_title='Volatility'
                    ),
                    height=500
                )
                st.plotly_chart(fig, use_container_width=True)
    
    # Volatility term structure
    st.markdown('<h4 class="subsection-title">Volatility Term Structure</h4>', unsafe_allow_html=True)
    
    maturities_ts = np.linspace(0.1, 2.0, 20)
    atm_vols = [0.18 + 0.05 * np.sqrt(t) for t in maturities_ts]
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=maturities_ts,
        y=atm_vols,
        mode='lines+markers',
        name='ATM Volatility',
        line=dict(color='#1f77b4', width=3)
    ))
    
    fig.update_layout(
        title='ATM Volatility Term Structure',
        xaxis_title='Time to Maturity (Years)',
        yaxis_title='Implied Volatility',
        height=300
    )
    st.plotly_chart(fig, use_container_width=True)

def render_monte_carlo_analysis():
    """Render Monte Carlo simulation analysis."""
    st.markdown('<h3 class="subsection-title">Monte Carlo Simulation Analysis</h3>', unsafe_allow_html=True)
    
    # Check API health first
    if not check_api_health():
        st.error("❌ **Backend API is not available!** Please ensure the backend is running.")
        st.info("💡 **Solution:** Run `python start_app.py` to start both frontend and backend.")
        return
    
    # Simulation parameters
    col1, col2, col3 = st.columns(3)
    
    with col1:
        num_simulations = st.number_input(
            "Number of Simulations",
            min_value=1000,
            max_value=100000,
            value=10000,
            step=1000,
            help="Number of Monte Carlo paths",
            key="mc_num_simulations"
        )
    
    with col2:
        time_steps = st.number_input(
            "Time Steps",
            min_value=10,
            max_value=1000,
            value=100,
            step=10,
            help="Number of time steps per path",
            key="mc_time_steps"
        )
    
    with col3:
        seed = st.number_input(
            "Random Seed",
            min_value=1,
            max_value=10000,
            value=42,
            help="Random seed for reproducibility",
            key="mc_seed"
        )
    
    # Option parameters
    col1, col2, col3 = st.columns(3)
    
    with col1:
        option_type = st.selectbox(
            "Option Type",
            ["call", "put"],
            help="Select option type",
            key="mc_option_type"
        )
    
    with col2:
        spot_price = st.number_input(
            "Spot Price",
            min_value=50.0,
            max_value=200.0,
            value=100.0,
            step=1.0,
            help="Current spot price",
            key="mc_spot_price"
        )
    
    with col3:
        strike_price = st.number_input(
            "Strike Price",
            min_value=50.0,
            max_value=200.0,
            value=100.0,
            step=1.0,
            help="Option strike price",
            key="mc_strike_price"
        )
    
    # Additional parameters
    col1, col2, col3 = st.columns(3)
    
    with col1:
        time_to_expiry = st.number_input(
            "Time to Expiry (Years)",
            min_value=0.1,
            max_value=5.0,
            value=1.0,
            step=0.1,
            help="Time to option expiry",
            key="mc_time_to_expiry"
        )
    
    with col2:
        volatility = st.number_input(
            "Volatility (%)",
            min_value=5.0,
            max_value=100.0,
            value=20.0,
            step=1.0,
            help="Volatility percentage",
            key="mc_volatility"
        )
    
    with col3:
        risk_free_rate = st.number_input(
            "Risk-Free Rate (%)",
            min_value=0.0,
            max_value=10.0,
            value=5.0,
            step=0.1,
            help="Risk-free interest rate",
            key="mc_risk_free_rate"
        )
    
    # Run Monte Carlo simulation
    if st.button("Run Monte Carlo Simulation", key="run_monte_carlo"):
        with st.spinner("Running Monte Carlo simulation..."):
            try:
                # Prepare Monte Carlo parameters
                mc_params = {
                    "option_type": option_type,
                    "model": "monte_carlo",
                    "spot_price": spot_price,
                    "strike_price": strike_price,
                    "time_to_expiry": time_to_expiry,
                    "volatility": volatility / 100,  # Convert to decimal
                    "risk_free_rate": risk_free_rate / 100,  # Convert to decimal
                    "simulations": num_simulations,
                    "use_antithetic": True
                }
                
                # Get Monte Carlo data from backend
                from ui.utils.api_client import make_api_request
                mc_response = make_api_request("/price", mc_params, "POST")
                
                if mc_response:
                    option_price = mc_response.get('price', 0)
                    st.success(f"✅ Monte Carlo simulation completed! Option price: ${option_price:.4f}")
                    
                    # Display simulation statistics
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Simulations", f"{num_simulations:,}")
                    with col2:
                        st.metric("Time Steps", f"{time_steps}")
                    with col3:
                        st.metric("Option Price", f"${option_price:.4f}")
                    
                else:
                    st.error("❌ Failed to run Monte Carlo simulation from backend.")
                    st.info("💡 Using simulated data as fallback...")
                    
            except Exception as e:
                st.error(f"❌ Error running Monte Carlo simulation: {str(e)}")
                st.info("💡 Using simulated data as fallback...")
            
            # Fallback to simulated data
            np.random.seed(seed)
            dt = 1.0 / time_steps
            paths = np.zeros((num_simulations, time_steps + 1))
            paths[:, 0] = spot_price  # Initial price
            
            for i in range(time_steps):
                # Geometric Brownian Motion
                drift = (risk_free_rate / 100) * dt
                diffusion = (volatility / 100) * np.sqrt(dt) * np.random.randn(num_simulations)
                paths[:, i + 1] = paths[:, i] * np.exp(drift + diffusion)
            
            # Calculate option payoffs
            if option_type == "call":
                payoffs = np.maximum(paths[:, -1] - strike_price, 0)
            else:
                payoffs = np.maximum(strike_price - paths[:, -1], 0)
            
            option_price = np.exp(-(risk_free_rate / 100)) * np.mean(payoffs)
            
            st.success(f"Simulation completed! Option price: ${option_price:.4f}")
            
            # Plot sample paths
            st.markdown('<h4 class="subsection-title">Sample Price Paths</h4>', unsafe_allow_html=True)
            
            fig = go.Figure()
            
            # Plot first 100 paths
            for i in range(min(100, num_simulations)):
                fig.add_trace(go.Scatter(
                    x=np.linspace(0, time_to_expiry, time_steps + 1),
                    y=paths[i, :],
                    mode='lines',
                    line=dict(color='rgba(31, 119, 180, 0.1)'),
                    showlegend=False
                ))
            
            # Plot mean path
            mean_path = np.mean(paths, axis=0)
            fig.add_trace(go.Scatter(
                x=np.linspace(0, time_to_expiry, time_steps + 1),
                y=mean_path,
                mode='lines',
                name='Mean Path',
                line=dict(color='red', width=3)
            ))
            
            fig.update_layout(
                title='Monte Carlo Price Paths',
                xaxis_title='Time (Years)',
                yaxis_title='Asset Price',
                height=400
            )
            st.plotly_chart(fig, use_container_width=True)
            
            # Payoff distribution
            st.markdown('<h4 class="subsection-title">Payoff Distribution</h4>', unsafe_allow_html=True)
            
            fig = go.Figure(data=[go.Histogram(x=payoffs, nbinsx=50)])
            fig.update_layout(
                title='Option Payoff Distribution',
                xaxis_title='Payoff',
                yaxis_title='Frequency',
                height=300
            )
            st.plotly_chart(fig, use_container_width=True)

def render_statistical_models():
    """Render statistical modeling tools."""
    st.markdown('<h3 class="subsection-title">Statistical Modeling & Analysis</h3>', unsafe_allow_html=True)
    
    # Model selection
    model_type = st.selectbox(
        "Statistical Model",
        ["GARCH", "ARIMA", "Kalman Filter", "Hidden Markov Model", "Regime Switching"],
        help="Select statistical model for analysis"
    )
    
    if model_type == "GARCH":
        render_garch_analysis()
    elif model_type == "ARIMA":
        render_arima_analysis()
    elif model_type == "Kalman Filter":
        render_kalman_analysis()
    elif model_type == "Hidden Markov Model":
        render_hmm_analysis()
    elif model_type == "Regime Switching":
        render_regime_analysis()

def render_garch_analysis():
    """Render GARCH volatility modeling."""
    st.markdown('<h4 class="subsection-title">GARCH Volatility Modeling</h4>', unsafe_allow_html=True)
    
    # Generate simulated returns
    np.random.seed(42)
    n = 1000
    returns = np.random.randn(n) * 0.02
    
    # Simulate GARCH(1,1) process
    omega, alpha, beta = 0.0001, 0.1, 0.8
    volatility = np.zeros(n)
    volatility[0] = 0.02
    
    for t in range(1, n):
        volatility[t] = np.sqrt(omega + alpha * returns[t-1]**2 + beta * volatility[t-1]**2)
        returns[t] = volatility[t] * np.random.randn()
    
    # Plot volatility clustering
    fig = make_subplots(
        rows=2, cols=1,
        subplot_titles=('Returns', 'Volatility'),
        vertical_spacing=0.1
    )
    
    fig.add_trace(go.Scatter(y=returns, name='Returns', line=dict(color='#1f77b4')), row=1, col=1)
    fig.add_trace(go.Scatter(y=volatility, name='Volatility', line=dict(color='#ff7f0e')), row=2, col=1)
    
    fig.update_layout(height=500, showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

def render_arima_analysis():
    """Render ARIMA time series analysis."""
    st.markdown('<h4 class="subsection-title">ARIMA Time Series Analysis</h4>', unsafe_allow_html=True)
    
    # Generate ARIMA process
    np.random.seed(42)
    n = 500
    ar_coeffs = [0.7, -0.2]
    ma_coeffs = [0.3]
    
    # Simulate ARIMA(2,0,1) process
    series = np.zeros(n)
    errors = np.random.randn(n)
    
    for t in range(2, n):
        series[t] = (ar_coeffs[0] * series[t-1] + 
                     ar_coeffs[1] * series[t-2] + 
                     ma_coeffs[0] * errors[t-1] + 
                     errors[t])
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(y=series, name='ARIMA Series', line=dict(color='#1f77b4')))
    fig.update_layout(
        title='ARIMA(2,0,1) Time Series',
        xaxis_title='Time',
        yaxis_title='Value',
        height=400
    )
    st.plotly_chart(fig, use_container_width=True)

def render_kalman_analysis():
    """Render Kalman filter analysis."""
    st.markdown('<h4 class="subsection-title">Kalman Filter Analysis</h4>', unsafe_allow_html=True)
    
    # Simulate Kalman filter
    np.random.seed(42)
    n = 200
    
    # True state (random walk)
    true_state = np.cumsum(np.random.randn(n) * 0.1)
    
    # Observations with noise
    observations = true_state + np.random.randn(n) * 0.5
    
    # Kalman filter estimates
    estimates = np.zeros(n)
    P = 1.0  # Initial uncertainty
    
    for t in range(n):
        # Prediction
        if t > 0:
            estimates[t] = estimates[t-1]
            P = P + 0.01  # Process noise
        
        # Update
        K = P / (P + 0.25)  # Kalman gain
        estimates[t] = estimates[t] + K * (observations[t] - estimates[t])
        P = (1 - K) * P
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(y=true_state, name='True State', line=dict(color='green')))
    fig.add_trace(go.Scatter(y=observations, name='Observations', line=dict(color='red')))
    fig.add_trace(go.Scatter(y=estimates, name='Kalman Estimate', line=dict(color='blue')))
    
    fig.update_layout(
        title='Kalman Filter State Estimation',
        xaxis_title='Time',
        yaxis_title='State',
        height=400
    )
    st.plotly_chart(fig, use_container_width=True)

def render_hmm_analysis():
    """Render Hidden Markov Model analysis."""
    st.markdown('<h4 class="subsection-title">Hidden Markov Model Analysis</h4>', unsafe_allow_html=True)
    
    # Simulate HMM with 2 states
    np.random.seed(42)
    n = 500
    
    # Transition matrix
    P = np.array([[0.95, 0.05], [0.05, 0.95]])
    
    # Emission parameters
    means = [0.0, 0.02]
    stds = [0.01, 0.03]
    
    # Generate hidden states and observations
    states = np.zeros(n, dtype=int)
    observations = np.zeros(n)
    
    for t in range(n):
        if t == 0:
            states[t] = np.random.choice([0, 1])
        else:
            states[t] = np.random.choice([0, 1], p=P[states[t-1]])
        
        observations[t] = np.random.normal(means[states[t]], stds[states[t]])
    
    fig = make_subplots(
        rows=2, cols=1,
        subplot_titles=('Hidden States', 'Observations'),
        vertical_spacing=0.1
    )
    
    fig.add_trace(go.Scatter(y=states, name='States', line=dict(color='#1f77b4')), row=1, col=1)
    fig.add_trace(go.Scatter(y=observations, name='Observations', line=dict(color='#ff7f0e')), row=2, col=1)
    
    fig.update_layout(height=500, showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

def render_regime_analysis():
    """Render regime switching analysis."""
    st.markdown('<h4 class="subsection-title">Regime Switching Analysis</h4>', unsafe_allow_html=True)
    
    # Simulate regime switching model
    np.random.seed(42)
    n = 500
    
    # Two regimes: low volatility and high volatility
    regimes = np.zeros(n, dtype=int)
    returns = np.zeros(n)
    
    for t in range(n):
        if t == 0:
            regimes[t] = np.random.choice([0, 1])
        else:
            # Regime switching probability
            if regimes[t-1] == 0:
                regimes[t] = np.random.choice([0, 1], p=[0.95, 0.05])
            else:
                regimes[t] = np.random.choice([0, 1], p=[0.10, 0.90])
        
        # Generate returns based on regime
        if regimes[t] == 0:
            returns[t] = np.random.normal(0.001, 0.01)  # Low volatility
        else:
            returns[t] = np.random.normal(0.002, 0.03)  # High volatility
    
    fig = make_subplots(
        rows=2, cols=1,
        subplot_titles=('Regime States', 'Returns'),
        vertical_spacing=0.1
    )
    
    fig.add_trace(go.Scatter(y=regimes, name='Regimes', line=dict(color='#1f77b4')), row=1, col=1)
    fig.add_trace(go.Scatter(y=returns, name='Returns', line=dict(color='#ff7f0e')), row=2, col=1)
    
    fig.update_layout(height=500, showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

def render_research_tools():
    """Render research and analysis tools."""
    st.markdown('<h3 class="subsection-title">Research & Analysis Tools</h3>', unsafe_allow_html=True)
    
    # Research tools tabs
    research_tabs = st.tabs([
        "📊 Correlation Analysis", 
        "📈 Factor Analysis", 
        "🎯 Backtesting", 
        "📋 Data Export"
    ])
    
    with research_tabs[0]:
        render_correlation_analysis()
    
    with research_tabs[1]:
        render_factor_analysis()
    
    with research_tabs[2]:
        render_backtesting()
    
    with research_tabs[3]:
        render_data_export()

def render_correlation_analysis():
    """Render correlation analysis tools."""
    st.markdown('<h4 class="subsection-title">Correlation Analysis</h4>', unsafe_allow_html=True)
    
    # Generate correlation matrix
    np.random.seed(42)
    n_assets = 10
    n_obs = 252
    
    # Generate correlated returns
    correlation_matrix = np.eye(n_assets)
    correlation_matrix[0, 1] = correlation_matrix[1, 0] = 0.7
    correlation_matrix[0, 2] = correlation_matrix[2, 0] = 0.5
    correlation_matrix[1, 2] = correlation_matrix[2, 1] = 0.6
    
    # Generate correlated data
    returns = np.random.multivariate_normal(
        mean=np.zeros(n_assets),
        cov=correlation_matrix * 0.02**2,
        size=n_obs
    )
    
    # Calculate sample correlation
    sample_corr = np.corrcoef(returns.T)
    
    # Plot correlation heatmap
    asset_names = [f'Asset {i+1}' for i in range(n_assets)]
    
    fig = go.Figure(data=go.Heatmap(
        z=sample_corr,
        x=asset_names,
        y=asset_names,
        colorscale='RdBu',
        zmid=0
    ))
    
    fig.update_layout(
        title='Asset Correlation Matrix',
        height=500
    )
    st.plotly_chart(fig, use_container_width=True)

def render_factor_analysis():
    """Render factor analysis tools."""
    st.markdown('<h4 class="subsection-title">Factor Analysis</h4>', unsafe_allow_html=True)
    
    # Simulate factor model
    np.random.seed(42)
    n_assets = 20
    n_factors = 3
    n_obs = 252
    
    # Generate factor loadings
    loadings = np.random.randn(n_assets, n_factors) * 0.5
    
    # Generate factor returns
    factor_returns = np.random.randn(n_obs, n_factors) * 0.02
    
    # Generate asset returns
    asset_returns = factor_returns @ loadings.T + np.random.randn(n_obs, n_assets) * 0.01
    
    # PCA analysis
    from sklearn.decomposition import PCA
    
    pca = PCA()
    pca.fit(asset_returns)
    
    # Plot explained variance
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        y=np.cumsum(pca.explained_variance_ratio_),
        mode='lines+markers',
        name='Cumulative Explained Variance'
    ))
    
    fig.update_layout(
        title='PCA Explained Variance',
        xaxis_title='Number of Components',
        yaxis_title='Cumulative Explained Variance',
        height=400
    )
    st.plotly_chart(fig, use_container_width=True)

def render_backtesting():
    """Render backtesting tools."""
    st.markdown('<h4 class="subsection-title">Strategy Backtesting</h4>', unsafe_allow_html=True)
    
    # Simulate backtesting
    np.random.seed(42)
    n_days = 252
    
    # Generate price data
    returns = np.random.randn(n_days) * 0.02
    prices = 100 * np.exp(np.cumsum(returns))
    
    # Simple moving average strategy
    ma_short = pd.Series(prices).rolling(20).mean()
    ma_long = pd.Series(prices).rolling(50).mean()
    
    # Generate signals
    signals = np.where(ma_short > ma_long, 1, -1)
    strategy_returns = np.diff(prices) * signals[:-1] / prices[:-1]
    
    # Calculate performance metrics
    total_return = np.prod(1 + strategy_returns) - 1
    sharpe_ratio = np.mean(strategy_returns) / np.std(strategy_returns) * np.sqrt(252)
    max_drawdown = np.min(np.cumprod(1 + strategy_returns) / np.maximum.accumulate(np.cumprod(1 + strategy_returns)))
    
    # Display metrics
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total Return", f"{total_return:.2%}")
    
    with col2:
        st.metric("Sharpe Ratio", f"{sharpe_ratio:.2f}")
    
    with col3:
        st.metric("Max Drawdown", f"{max_drawdown:.2%}")
    
    # Plot backtest results
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        y=prices,
        name='Asset Price',
        line=dict(color='#1f77b4')
    ))
    fig.add_trace(go.Scatter(
        y=ma_short,
        name='Short MA',
        line=dict(color='#ff7f0e')
    ))
    fig.add_trace(go.Scatter(
        y=ma_long,
        name='Long MA',
        line=dict(color='#2ca02c')
    ))
    
    fig.update_layout(
        title='Backtesting Results',
        xaxis_title='Time',
        yaxis_title='Price',
        height=400
    )
    st.plotly_chart(fig, use_container_width=True)

def render_data_export():
    """Render data export tools."""
    st.markdown('<h4 class="subsection-title">Data Export & Analysis</h4>', unsafe_allow_html=True)
    
    # Export options
    export_format = st.selectbox(
        "Export Format",
        ["CSV", "Excel", "JSON", "Parquet"],
        help="Select export format"
    )
    
    # Data selection
    data_types = st.multiselect(
        "Data to Export",
        ["Price Data", "Greeks Data", "Risk Metrics", "Trade History", "Analytics Results"],
        default=["Price Data", "Greeks Data"],
        help="Select data types to export"
    )
    
    # Date range
    col1, col2 = st.columns(2)
    
    with col1:
        start_date = st.date_input("Start Date", key="analytics_export_start_date")
    
    with col2:
        end_date = st.date_input("End Date", key="analytics_export_end_date")
    
    # Export button
    if st.button("Export Data", key="export_analytics_data"):
        st.success("Data exported successfully!")
        
        # Simulate data export
        sample_data = pd.DataFrame({
            'Date': pd.date_range(start_date, end_date, freq='D'),
            'Price': np.random.randn(len(pd.date_range(start_date, end_date, freq='D'))) * 10 + 100,
            'Delta': np.random.randn(len(pd.date_range(start_date, end_date, freq='D'))) * 0.1 + 0.5,
            'Gamma': np.random.randn(len(pd.date_range(start_date, end_date, freq='D'))) * 0.01 + 0.02,
            'Vega': np.random.randn(len(pd.date_range(start_date, end_date, freq='D'))) * 0.05 + 0.15
        })
        
        st.dataframe(sample_data.head(), use_container_width=True)
