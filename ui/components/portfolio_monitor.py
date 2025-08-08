"""
Portfolio Monitor Component for Enterprise Options Trading Platform.

This module provides comprehensive portfolio management tools inspired by 
trading platforms used by HRT, Citadel, and other elite quantitative firms.
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta

def render_portfolio_monitor():
    """Render comprehensive portfolio monitoring interface."""
    
    # Create portfolio tabs
    portfolio_tabs = st.tabs([
        "📊 Portfolio Overview", 
        "📈 Performance Analysis", 
        "🎯 Risk Analysis", 
        "💼 Position Management",
        "📋 Reports & Analytics"
    ])
    
    with portfolio_tabs[0]:
        render_portfolio_overview()
    
    with portfolio_tabs[1]:
        render_performance_analysis()
    
    with portfolio_tabs[2]:
        render_risk_analysis()
    
    with portfolio_tabs[3]:
        render_position_management()
    
    with portfolio_tabs[4]:
        render_reports_analytics()

def render_portfolio_overview():
    """Render portfolio overview dashboard."""
    st.markdown('<h3 class="subsection-title">Portfolio Overview</h3>', unsafe_allow_html=True)
    
    # Portfolio summary metrics
    col1, col2, col3, col4 = st.columns(4)
    
    portfolio_metrics = {
        'Total Value': {'value': 1250000, 'currency': '$', 'change': 12500, 'pct': 1.01},
        'Daily P&L': {'value': 12500, 'currency': '$', 'change': 2500, 'pct': 25.0},
        'Total Positions': {'value': 15, 'currency': '', 'change': 2, 'pct': 15.4},
        'Sharpe Ratio': {'value': 1.67, 'currency': '', 'change': 0.12, 'pct': 7.7}
    }
    
    for i, (metric, data) in enumerate(portfolio_metrics.items()):
        with [col1, col2, col3, col4][i]:
            color = "green" if data['change'] >= 0 else "red"
            st.markdown(f"""
            <div class="portfolio-metric-card">
                <div class="metric-title">{metric}</div>
                <div class="metric-value">{data['currency']}{data['value']:,.0f}</div>
                <div class="metric-change {color}">{data['change']:+.0f} ({data['pct']:+.1f}%)</div>
            </div>
            """, unsafe_allow_html=True)
    
    # Portfolio allocation chart
    st.markdown('<h4 class="subsection-title">Portfolio Allocation</h4>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Asset allocation pie chart
        asset_allocation = {
            'Equity Options': 45.2,
            'Index Options': 28.7,
            'Currency Options': 15.3,
            'Commodity Options': 8.8,
            'Cash': 2.0
        }
        
        fig = go.Figure(data=[go.Pie(
            labels=list(asset_allocation.keys()),
            values=list(asset_allocation.values()),
            hole=0.4,
            marker_colors=['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']
        )])
        
        fig.update_layout(
            title='Asset Allocation',
            height=400,
            showlegend=True
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Sector allocation
        sector_allocation = {
            'Technology': 35.2,
            'Financials': 25.8,
            'Healthcare': 18.4,
            'Energy': 12.6,
            'Consumer': 8.0
        }
        
        fig = go.Figure(data=[go.Bar(
            x=list(sector_allocation.keys()),
            y=list(sector_allocation.values()),
            marker_color=['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']
        )])
        
        fig.update_layout(
            title='Sector Allocation (%)',
            xaxis_title='Sector',
            yaxis_title='Allocation %',
            height=400,
            showlegend=False
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    # Recent activity
    st.markdown('<h4 class="subsection-title">Recent Activity</h4>', unsafe_allow_html=True)
    
    # Simulate recent activity
    recent_activity = [
        {'time': '14:35:22', 'action': 'Bought AAPL Call', 'quantity': 100, 'price': 5.25, 'p&l': 150.00},
        {'time': '14:30:15', 'action': 'Sold TSLA Put', 'quantity': 50, 'price': 8.50, 'p&l': -62.50},
        {'time': '14:25:30', 'action': 'Bought SPY Call', 'quantity': 200, 'price': 3.75, 'p&l': 125.00},
        {'time': '14:20:45', 'action': 'Sold QQQ Put', 'quantity': 75, 'price': 6.80, 'p&l': -45.00}
    ]
    
    for activity in recent_activity:
        color = "green" if activity['p&l'] >= 0 else "red"
        st.markdown(f"""
        <div class="activity-row">
            <span class="activity-time">{activity['time']}</span>
            <span class="activity-action">{activity['action']}</span>
            <span class="activity-quantity">{activity['quantity']}</span>
            <span class="activity-price">${activity['price']:.2f}</span>
            <span class="activity-pnl {color}">${activity['p&l']:+.2f}</span>
        </div>
        """, unsafe_allow_html=True)

def render_performance_analysis():
    """Render performance analysis dashboard."""
    st.markdown('<h3 class="subsection-title">Performance Analysis</h3>', unsafe_allow_html=True)
    
    # Performance metrics
    col1, col2, col3, col4 = st.columns(4)
    
    performance_metrics = {
        'Total Return': {'value': 12.5, 'currency': '%'},
        'Annualized Return': {'value': 18.7, 'currency': '%'},
        'Volatility': {'value': 15.2, 'currency': '%'},
        'Max Drawdown': {'value': -8.5, 'currency': '%'}
    }
    
    for i, (metric, data) in enumerate(performance_metrics.items()):
        with [col1, col2, col3, col4][i]:
            color = "green" if data['value'] >= 0 else "red"
            st.markdown(f"""
            <div class="performance-metric-card">
                <div class="metric-title">{metric}</div>
                <div class="metric-value {color}">{data['value']:+.1f}{data['currency']}</div>
            </div>
            """, unsafe_allow_html=True)
    
    # Performance chart
    st.markdown('<h4 class="subsection-title">Portfolio Performance</h4>', unsafe_allow_html=True)
    
    # Simulate performance data
    dates = pd.date_range(start='2024-01-01', end='2024-12-31', freq='D')
    portfolio_values = 1000000 * (1 + np.cumsum(np.random.randn(len(dates)) * 0.02))
    benchmark_values = 1000000 * (1 + np.cumsum(np.random.randn(len(dates)) * 0.015))
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=dates,
        y=portfolio_values,
        mode='lines',
        name='Portfolio',
        line=dict(color='#1f77b4', width=2)
    ))
    
    fig.add_trace(go.Scatter(
        x=dates,
        y=benchmark_values,
        mode='lines',
        name='Benchmark (S&P 500)',
        line=dict(color='#ff7f0e', width=2, dash='dash')
    ))
    
    fig.update_layout(
        title='Portfolio vs Benchmark Performance',
        xaxis_title='Date',
        yaxis_title='Portfolio Value ($)',
        height=400,
        showlegend=True
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Rolling performance
    st.markdown('<h4 class="subsection-title">Rolling Performance Metrics</h4>', unsafe_allow_html=True)
    
    # Calculate rolling metrics
    returns = np.diff(portfolio_values) / portfolio_values[:-1]
    rolling_sharpe = pd.Series(returns).rolling(30).mean() / pd.Series(returns).rolling(30).std() * np.sqrt(252)
    rolling_vol = pd.Series(returns).rolling(30).std() * np.sqrt(252)
    
    fig = make_subplots(
        rows=2, cols=1,
        subplot_titles=('Rolling Sharpe Ratio', 'Rolling Volatility'),
        vertical_spacing=0.1
    )
    
    fig.add_trace(go.Scatter(x=dates[30:], y=rolling_sharpe, name='Sharpe Ratio'), row=1, col=1)
    fig.add_trace(go.Scatter(x=dates[30:], y=rolling_vol, name='Volatility'), row=2, col=1)
    
    fig.update_layout(height=500, showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

def render_risk_analysis():
    """Render risk analysis dashboard."""
    st.markdown('<h3 class="subsection-title">Risk Analysis</h3>', unsafe_allow_html=True)
    
    # Risk metrics
    col1, col2, col3, col4 = st.columns(4)
    
    risk_metrics = {
        'VaR (95%)': {'value': 125000, 'currency': '$'},
        'Expected Shortfall': {'value': 185000, 'currency': '$'},
        'Beta': {'value': 0.85, 'currency': ''},
        'Correlation': {'value': 0.72, 'currency': ''}
    }
    
    for i, (metric, data) in enumerate(risk_metrics.items()):
        with [col1, col2, col3, col4][i]:
            st.markdown(f"""
            <div class="risk-metric-card">
                <div class="metric-title">{metric}</div>
                <div class="metric-value">{data['currency']}{data['value']:,.0f}</div>
            </div>
            """, unsafe_allow_html=True)
    
    # Risk decomposition
    st.markdown('<h4 class="subsection-title">Risk Decomposition</h4>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Risk factor contributions
        risk_factors = {
            'Equity Risk': 45.2,
            'Interest Rate Risk': 23.1,
            'Volatility Risk': 18.7,
            'Currency Risk': 8.9,
            'Credit Risk': 4.1
        }
        
        fig = go.Figure(data=[go.Bar(
            x=list(risk_factors.keys()),
            y=list(risk_factors.values()),
            marker_color=['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']
        )])
        
        fig.update_layout(
            title='Risk Factor Contributions (%)',
            xaxis_title='Risk Factor',
            yaxis_title='Contribution %',
            height=400,
            showlegend=False
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Greeks exposure
        greeks_exposure = {
            'Delta': 0.65,
            'Gamma': 0.023,
            'Vega': 0.187,
            'Theta': -0.034,
            'Rho': 0.089
        }
        
        fig = go.Figure(data=[go.Bar(
            x=list(greeks_exposure.keys()),
            y=list(greeks_exposure.values()),
            marker_color=['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']
        )])
        
        fig.update_layout(
            title='Greeks Exposure',
            xaxis_title='Greek',
            yaxis_title='Exposure',
            height=400,
            showlegend=False
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    # Stress testing results
    st.markdown('<h4 class="subsection-title">Stress Testing Results</h4>', unsafe_allow_html=True)
    
    stress_scenarios = [
        {'scenario': 'Market Crash (-20%)', 'impact': -250000, 'probability': 'Low'},
        {'scenario': 'Volatility Spike (+50%)', 'impact': -180000, 'probability': 'Medium'},
        {'scenario': 'Interest Rate Shock (+2%)', 'impact': -95000, 'probability': 'Medium'},
        {'scenario': 'Correlation Breakdown', 'impact': -120000, 'probability': 'Low'}
    ]
    
    for scenario in stress_scenarios:
        color = "red" if scenario['impact'] < 0 else "green"
        st.markdown(f"""
        <div class="stress-test-row">
            <span class="scenario">{scenario['scenario']}</span>
            <span class="impact {color}">${scenario['impact']:,.0f}</span>
            <span class="probability">{scenario['probability']}</span>
        </div>
        """, unsafe_allow_html=True)

def render_position_management():
    """Render position management interface."""
    st.markdown('<h3 class="subsection-title">Position Management</h3>', unsafe_allow_html=True)
    
    # Position filters
    col1, col2, col3 = st.columns(3)
    
    with col1:
        filter_symbol = st.selectbox("Filter by Symbol", ["All", "AAPL", "TSLA", "SPY", "QQQ"])
    
    with col2:
        filter_type = st.selectbox("Filter by Type", ["All", "Call", "Put"])
    
    with col3:
        filter_status = st.selectbox("Filter by Status", ["All", "Profitable", "Losing"])
    
    # Position table
    st.markdown('<h4 class="subsection-title">Current Positions</h4>', unsafe_allow_html=True)
    
    # Simulate position data
    positions = [
        {
            'Symbol': 'AAPL',
            'Type': 'Call',
            'Strike': 150,
            'Expiry': '2024-12-20',
            'Quantity': 100,
            'Avg Price': 5.25,
            'Market Price': 6.75,
            'Unrealized P&L': 150.00,
            'Realized P&L': 0.00,
            'Delta': 0.65,
            'Gamma': 0.023,
            'Vega': 0.187,
            'Theta': -0.034
        },
        {
            'Symbol': 'TSLA',
            'Type': 'Put',
            'Strike': 200,
            'Expiry': '2024-12-20',
            'Quantity': 50,
            'Avg Price': 8.50,
            'Market Price': 7.25,
            'Unrealized P&L': -62.50,
            'Realized P&L': 0.00,
            'Delta': -0.45,
            'Gamma': 0.018,
            'Vega': 0.142,
            'Theta': -0.028
        },
        {
            'Symbol': 'SPY',
            'Type': 'Call',
            'Strike': 450,
            'Expiry': '2024-12-20',
            'Quantity': 200,
            'Avg Price': 3.75,
            'Market Price': 4.25,
            'Unrealized P&L': 100.00,
            'Realized P&L': 0.00,
            'Delta': 0.72,
            'Gamma': 0.031,
            'Vega': 0.203,
            'Theta': -0.041
        }
    ]
    
    df_positions = pd.DataFrame(positions)
    st.dataframe(df_positions, use_container_width=True)
    
    # Position actions
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.button("Close Selected", use_container_width=True, key="close_selected_positions"):
            st.info("Close selected positions?")
    
    with col2:
        if st.button("Hedge Positions", use_container_width=True, key="hedge_portfolio_positions"):
            st.info("Hedging positions...")
    
    with col3:
        if st.button("Roll Positions", use_container_width=True, key="roll_positions"):
            st.info("Rolling positions...")
    
    with col4:
        if st.button("Export Positions", use_container_width=True, key="export_portfolio_positions"):
            st.success("Positions exported!")
    
    # Position analytics
    st.markdown('<h4 class="subsection-title">Position Analytics</h4>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # P&L distribution
        pnl_values = [pos['Unrealized P&L'] for pos in positions]
        
        fig = go.Figure(data=[go.Histogram(x=pnl_values, nbinsx=10)])
        fig.update_layout(
            title='P&L Distribution',
            xaxis_title='P&L ($)',
            yaxis_title='Frequency',
            height=300
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Greeks heatmap
        symbols = [pos['Symbol'] for pos in positions]
        greeks = ['Delta', 'Gamma', 'Vega', 'Theta']
        greeks_values = [
            [pos['Delta'], pos['Gamma'], pos['Vega'], pos['Theta']] 
            for pos in positions
        ]
        
        fig = go.Figure(data=go.Heatmap(
            z=greeks_values,
            x=greeks,
            y=symbols,
            colorscale='RdBu',
            zmid=0
        ))
        
        fig.update_layout(
            title='Greeks Heatmap',
            height=300
        )
        st.plotly_chart(fig, use_container_width=True)

def render_reports_analytics():
    """Render reports and analytics interface."""
    st.markdown('<h3 class="subsection-title">Reports & Analytics</h3>', unsafe_allow_html=True)
    
    # Report generation
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<h4 class="subsection-title">Generate Reports</h4>', unsafe_allow_html=True)
        
        report_type = st.selectbox(
            "Report Type",
            ["Daily P&L Report", "Risk Exposure Summary", "Greeks Analysis", "Portfolio Performance", "Trade Reconciliation"]
        )
        
        start_date = st.date_input("Start Date", key="portfolio_report_start_date")
        end_date = st.date_input("End Date", key="portfolio_report_end_date")
        
        report_format = st.selectbox("Format", ["PDF", "Excel", "CSV", "JSON"])
        
        if st.button("Generate Report", type="primary", use_container_width=True, key="generate_portfolio_report"):
            st.success("Report generated successfully!")
    
    with col2:
        st.markdown('<h4 class="subsection-title">Analytics Tools</h4>', unsafe_allow_html=True)
        
        analysis_type = st.selectbox(
            "Analysis Type",
            ["Performance Attribution", "Risk Attribution", "Factor Analysis", "Scenario Analysis"]
        )
        
        if st.button("Run Analysis", use_container_width=True, key="run_portfolio_analysis"):
            st.info("Analysis completed!")
    
    # Historical reports
    st.markdown('<h4 class="subsection-title">Historical Reports</h4>', unsafe_allow_html=True)
    
    # Simulate historical reports
    historical_reports = [
        {'date': '2024-12-07', 'type': 'Daily P&L Report', 'status': 'Completed'},
        {'date': '2024-12-06', 'type': 'Risk Exposure Summary', 'status': 'Completed'},
        {'date': '2024-12-05', 'type': 'Greeks Analysis', 'status': 'Completed'},
        {'date': '2024-12-04', 'type': 'Portfolio Performance', 'status': 'Completed'}
    ]
    
    for report in historical_reports:
        st.markdown(f"""
        <div class="report-row">
            <span class="report-date">{report['date']}</span>
            <span class="report-type">{report['type']}</span>
            <span class="report-status">{report['status']}</span>
            <button class="download-btn">Download</button>
        </div>
        """, unsafe_allow_html=True)
    
    # Analytics dashboard
    st.markdown('<h4 class="subsection-title">Analytics Dashboard</h4>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total Trades", 1,247)
        st.metric("Win Rate", "68.5%")
        st.metric("Avg Trade P&L", "$125.50")
    
    with col2:
        st.metric("Sharpe Ratio", 1.67)
        st.metric("Max Drawdown", "-8.5%")
        st.metric("Calmar Ratio", 2.20)
    
    with col3:
        st.metric("VaR (95%)", "$125,000")
        st.metric("Expected Shortfall", "$185,000")
        st.metric("Beta", 0.85)
