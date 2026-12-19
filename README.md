# 🏦 Enterprise Options Trading Platform

[![ci](https://github.com/Dinusanth12/enterprise-options-trading-platform/actions/workflows/ci.yml/badge.svg)](https://github.com/Dinusanth12/enterprise-options-trading-platform/actions/workflows/ci.yml)

A professional-grade options pricing and trading simulator with real-time market data, advanced analytics, and institutional trading tools.

## 🚀 Quick Start

### Option 1: Simple Launcher (Recommended)
```bash
python start_app.py
```

This will:
- ✅ Check all dependencies
- 🚀 Start both backend and frontend servers
- 🌐 Open the application in your browser
- 📊 Provide real-time market data

### Option 2: Manual Start
```bash
# Terminal 1 - Start Backend
python run_backend.py

# Terminal 2 - Start Frontend  
python run_enterprise_frontend.py
```

## 📊 Features

### 🎯 **Dashboard**
- Real-time market overview with live data
- Portfolio summary and performance metrics
- Quick action buttons for common tasks

### 🛡️ **Risk Management**
- Value at Risk (VaR) analysis
- Stress testing with multiple scenarios
- Risk limits monitoring
- Compliance reporting

### 📈 **Analytics Engine**
- Greeks analysis (Delta, Gamma, Vega, Theta, Rho)
- 3D volatility surfaces
- Monte Carlo simulations
- Advanced statistical models

### 💼 **Portfolio Management**
- Position tracking and P&L analysis
- Performance metrics (Sharpe ratio, drawdown)
- Asset allocation visualization
- Risk decomposition

### 🎯 **Trading Interface**
- Order management (market, limit, stop)
- Real-time market data
- Position tracking
- Algorithmic trading strategies

### 📋 **Reports**
- Comprehensive reporting system
- Multiple export formats (PDF, Excel, CSV)
- Custom date ranges
- Automated report generation

## 🔧 Requirements

- **Python**: 3.8 or higher
- **Dependencies**: All automatically checked and installed

## 📦 Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd "Options Pricing Engine w Greeks"
   ```

2. **Install dependencies** (if needed)
   ```bash
   pip install streamlit plotly pandas numpy yfinance scikit-learn requests
   ```

3. **Start the application**
   ```bash
   python start_app.py
   ```

## 🌐 Access Points

- **Frontend**: http://localhost:8501
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

## 📊 Real Market Data

The application uses real market data from:
- **SPY** (S&P 500 ETF)
- **QQQ** (NASDAQ-100 ETF)
- **IWM** (Russell 2000 ETF)
- **GLD** (Gold ETF)
- **TLT** (Treasury Bond ETF)

## 🎯 How to Use

### 1. **Dashboard Tab**
- View real-time market data
- Check portfolio performance
- Access quick actions

### 2. **Risk Management Tab**
- Monitor VaR metrics
- Run stress tests
- Set risk limits

### 3. **Analytics Tab**
- Calculate option prices and Greeks
- Generate volatility surfaces
- Run Monte Carlo simulations

### 4. **Portfolio Tab**
- Track positions and P&L
- Analyze performance
- Generate reports

### 5. **Trading Tab**
- Place orders
- Monitor positions
- Access real-time data

### 6. **Reports Tab**
- Generate custom reports
- Export data in various formats
- Schedule automated reports

## 🔧 Configuration

### Sidebar Controls
- **Option Parameters**: Set strike, expiry, volatility
- **Risk Settings**: Configure VaR and limits
- **Trading Settings**: Position sizes and alerts
- **Analytics Settings**: Model parameters

### Real-time Features
- Live market data updates
- Automatic portfolio rebalancing
- Risk alert notifications
- Performance tracking

## 🛠️ Troubleshooting

### Common Issues

1. **Port already in use**
   - The launcher automatically kills conflicting processes
   - If issues persist, restart your computer

2. **Missing dependencies**
   - Run: `pip install streamlit plotly pandas numpy yfinance scikit-learn requests`

3. **Python version issues**
   - Ensure Python 3.8+ is installed
   - Check with: `python --version`

4. **Browser not opening**
   - Manually navigate to: http://localhost:8501

### Getting Help

- Check the console output for error messages
- Verify both backend and frontend are running
- Ensure no firewall is blocking the ports

## 🎯 Professional Features

### Institutional-Grade Tools
- Advanced risk management
- Real-time market data
- Professional analytics
- Comprehensive reporting

### Enterprise Security
- Secure API endpoints
- Input validation
- Error handling
- Logging and monitoring

### Scalable Architecture
- Modular component design
- RESTful API
- Real-time updates
- Performance optimization

## 📈 Use Cases

### For Traders
- Option pricing and analysis
- Risk assessment
- Portfolio management
- Strategy testing

### For Analysts
- Market research
- Volatility analysis
- Performance evaluation
- Report generation

### For Institutions
- Risk management
- Compliance monitoring
- Portfolio optimization
- Trading automation

## 🚀 Advanced Features

### Real-time Data
- Live market prices
- Option chain data
- Volatility surfaces
- Market depth

### Analytics
- Greeks calculations
- Monte Carlo simulations
- Statistical models
- Machine learning integration

### Risk Management
- VaR calculations
- Stress testing
- Scenario analysis
- Risk decomposition

### Trading Tools
- Order management
- Position tracking
- Algorithmic strategies
- Performance analytics

---

**🎉 Ready to trade like a professional!**

Start the application with `python start_app.py` and experience institutional-grade options trading tools with real market data.
